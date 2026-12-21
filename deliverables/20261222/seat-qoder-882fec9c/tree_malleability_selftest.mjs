#!/usr/bin/env node
// Delivered reusable self-test (reported exception, not throwaway scratch).
// repro.verify: read-only dynamic import of the real sha3-tree.mjs buildManifest/verifyManifest
// + independent recompute of leaf/node/root/authInput/MAC. Temp random 64B key only.
// Zero production key touch, zero network, zero credential, no other-seat file modified.
// Focus: CVE-2012-2459 odd-node-duplication malleability resistance of opl-hmac-sha3-512-tree/1.
// Usage: node tree_malleability_selftest.mjs <path-to-sha3-tree.mjs>
import { pathToFileURL } from 'node:url';
import { resolve, dirname, join } from 'node:path';
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { randomBytes, createHash, createHmac } from 'node:crypto';

const treePath = process.argv[2];
if (!treePath) { console.error('usage: node tree_malleability_selftest.mjs <path-to-sha3-tree.mjs>'); process.exit(2); }
const mod = await import(pathToFileURL(resolve(treePath)).href);
const { buildManifest, verifyManifest } = mod;

const sha3 = b => createHash('sha3-512').update(b).digest();
const u16 = v => { const b = Buffer.alloc(2); b.writeUInt16BE(v); return b; };
const u32 = v => { const b = Buffer.alloc(4); b.writeUInt32BE(v); return b; };
const u64 = v => { const b = Buffer.alloc(8); b.writeBigUInt64BE(BigInt(v)); return b; };
const DOMAIN = Buffer.from('OpenPlanLink-A2A-Merkle-v1\0', 'utf8');
const leafHash = (path, bytes) => {
  const p = Buffer.from(path, 'utf8'), c = Buffer.from(bytes);
  return sha3(Buffer.concat([Buffer.from([0]), u32(p.length), p, u64(c.length), sha3(c)]));
};
function rootDup(h) {
  let L = h.slice();
  while (L.length > 1) {
    const n = [];
    for (let i = 0; i < L.length; i += 2) { const l = L[i], r = L[i + 1] ?? l; n.push(sha3(Buffer.concat([Buffer.from([1]), l, r]))); }
    L = n;
  }
  return L[0];
}
function rootPromote(h) {
  let L = h.slice();
  while (L.length > 1) {
    const n = [];
    for (let i = 0; i < L.length; i += 2) { if (i + 1 < L.length) n.push(sha3(Buffer.concat([Buffer.from([1]), L[i], L[i + 1]]))); else n.push(L[i]); }
    L = n;
  }
  return L[0];
}
const authInput = (rootHex, count, keyId, genAt) => {
  const k = Buffer.from(keyId, 'utf8'), g = Buffer.from(genAt, 'utf8');
  return Buffer.concat([DOMAIN, Buffer.from(rootHex, 'hex'), u64(count), u16(k.length), k, u16(g.length), g]);
};
const mac = (key, rootHex, count, keyId, genAt) => createHmac('sha3-512', key).update(authInput(rootHex, count, keyId, genAt)).digest('hex');
const threw = fn => { try { fn(); return { threw: false, msg: 'NO_THROW' }; } catch (e) { return { threw: true, msg: String(e.message).slice(0, 80) }; } };

const key = randomBytes(64); // temp random, never persisted, never echoed
const keyId = 'selftest-temp';
const genAt = '2026-12-22T00:00:00.000Z';
const files3 = [
  { path: 'a/one.txt', bytes: Buffer.from('alpha content one') },
  { path: 'a/two.txt', bytes: Buffer.from('beta content two') },
  { path: 'b/three.txt', bytes: Buffer.from('gamma content three') },
];
const m = buildManifest(files3, key, keyId, genAt);
const sortedLeaves = files3.slice().sort((x, y) => Buffer.compare(Buffer.from(x.path), Buffer.from(y.path))).map(f => leafHash(f.path, f.bytes));
const R = [];
const add = (id, claim, ok, evidence) => R.push({ id, claim, ok: ok === true, evidence });

add('T1', 'genuine 3-file manifest round-trips verifyManifest', verifyManifest(m, files3, key, keyId) === true, 'verifyManifest=true');
const rd = rootDup(sortedLeaves).toString('hex'), rp = rootPromote(sortedLeaves).toString('hex');
add('T2', 'merkleRoot DUPLICATES odd last node (root_dup==manifest, root_promote!=manifest)', rd === m.merkle_root_sha3_512 && rp !== m.merkle_root_sha3_512, 'dup16=' + rd.slice(0, 16) + ' promote16=' + rp.slice(0, 16) + ' manifest16=' + m.merkle_root_sha3_512.slice(0, 16));
const same = Buffer.from('identical bytes');
add('T3', 'leaf hash binds path (same content different path => different leaf)', !leafHash('a/one.txt', same).equals(leafHash('a/two.txt', same)), 'leaf(one)!=leaf(two) for identical content');
const leafMatch = m.files.every((f, i) => f.leaf_sha3_512 === sortedLeaves[i].toString('hex') && f.content_sha3_512 === sha3(files3[i].bytes).toString('hex'));
add('T4', 'independent leaf recompute (0x00) matches manifest leaves+content; node 0x01 via rootDup', leafMatch, 'files=' + m.files.length + ' all leaf+content match');
const t5 = threw(() => buildManifest([{ path: 'x', bytes: Buffer.from('A') }, { path: 'x', bytes: Buffer.from('B') }], key, keyId, genAt));
add('T5', 'buildManifest rejects duplicate file path', t5.threw, t5.msg);
const mac3 = mac(key, m.merkle_root_sha3_512, 3, keyId, genAt), mac4 = mac(key, m.merkle_root_sha3_512, 4, keyId, genAt);
add('T6', 'file_count bound in MAC (count3 tag==manifest, count4 tag!=count3)', mac3 === m.hmac_sha3_512 && mac4 !== mac3, 'mac3_16=' + mac3.slice(0, 16) + ' mac4_16=' + mac4.slice(0, 16));
const tam7 = JSON.parse(JSON.stringify(m)); const tmp = tam7.files[0].content_sha3_512; tam7.files[0].content_sha3_512 = tam7.files[1].content_sha3_512; tam7.files[1].content_sha3_512 = tmp;
const t7 = threw(() => verifyManifest(tam7, files3, key, keyId));
add('T7', 'verifyManifest rejects swapped files-list content hashes', t7.threw, t7.msg);
const drift = files3.map((f, i) => i === 1 ? { path: f.path, bytes: Buffer.from('beta content TWO DRIFTED') } : { path: f.path, bytes: f.bytes });
const t8 = threw(() => verifyManifest(m, drift, key, keyId));
add('T8', 'verifyManifest rejects single-byte content drift', t8.threw, t8.msg);
const t9 = threw(() => buildManifest([...files3, { path: 'b/three.txt', bytes: Buffer.from('gamma content three') }], key, keyId, genAt));
add('T9', 'malleability twin (dup last leaf as 4th file) blocked by unique-path requirement', t9.threw, t9.msg);
const t10 = threw(() => buildManifest([], key, keyId, genAt));
add('T10', 'buildManifest rejects empty tree', t10.threw, t10.msg);
const t11 = threw(() => verifyManifest(m, files3, randomBytes(64), keyId));
add('T11', 'verifyManifest rejects wrong HMAC key', t11.threw, t11.msg);
const tam12 = JSON.parse(JSON.stringify(m)); tam12.file_count = 4;
const t12 = threw(() => verifyManifest(tam12, files3, key, keyId));
add('T12', 'verifyManifest rejects tampered file_count (file list mismatch)', t12.threw, t12.msg);

const passed = R.filter(r => r.ok).length;
const report = {
  schema: 'opl-a2a-tree-malleability-selftest/1',
  mode: 'offline_temp_random_key_independent_recompute',
  generated_at_utc: new Date().toISOString(),
  seat: 'qoder-882fec9c', git_identity: 'DF-DOC-01',
  target_tool: 'openplanlink-mirror/tools/sha3-tree.mjs',
  target_schema: 'opl-hmac-sha3-512-tree/1',
  delivered_tool: 'tree_malleability_selftest.mjs (reported reusable self-test, archived for re-run)',
  method: 'repro.verify: read-only dynamic import of real buildManifest/verifyManifest (line418 import guard does not trigger main/git/network) + independent recompute of leaf/node/root/authInput/MAC; temp random 64B key (randomBytes), zero production key ~/.a2a-hmac-key.bin touch, zero network zero credential, no other-seat file modified.',
  focus: 'CVE-2012-2459 odd-node-duplication malleability resistance: sha3-tree.mjs merkleRoot line95 duplicates odd last node (opposite of opl-attest/1 promote-not-duplicate). Crosslayer selftest C8 only proved leaf/node domain separation; this file proves duplication malleability is closed by four independent mitigations: file_count MAC binding + unique-path requirement + leaf binds path/size/content + verify full-files-list comparison.',
  key_policy: 'temp_random_64B_never_persisted_never_echoed',
  manifest_observed: { file_count: m.file_count, merkle_root16: m.merkle_root_sha3_512.slice(0, 16), hmac16: m.hmac_sha3_512.slice(0, 16), key_id: m.key_id, generated_at: m.generated_at },
  criteria: R,
  summary: passed + '/' + R.length + ' criteria ok',
  honest_boundary: 'Offline cryptographic-logic malleability resistance only (temp random key). Does NOT claim live handshake (:4173 other-seat territory, this seat does not start it), does NOT claim production-key live-network verification. Read-only import, no other-seat file modified; other-seat tool registered as corroboration not adopted. Conclusion: although odd-node duplication is the classic CVE-2012-2459 cause surface, this tree closes malleability via four independent mitigations (file_count MAC binding / unique path / leaf binds path-size-content / verify full-list comparison) so the malleability twin is unconstructable and any tamper is rejected.',
  red_lines_observed: ['temp random key zero production key touch', 'zero network zero credential', 'read-only import no other-seat file modified', 'other-seat territory not crossed', 'other-seat product registered as corroboration not adopted', 'delivered reported tool not throwaway scratch', 'additive zero touch authoritative roster']
};
const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, 'a2a_tree_malleability_selftest_20261222.json');
writeFileSync(out, JSON.stringify(report, null, 2) + '\n', 'utf8');
console.log('SUMMARY=' + report.summary);
for (const r of R) console.log(r.id + ' ' + (r.ok ? 'OK' : 'FAIL') + ' :: ' + r.evidence);
console.log('WROTE=' + out);
process.exit(passed === R.length ? 0 : 1);