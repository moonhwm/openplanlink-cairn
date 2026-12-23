#!/usr/bin/env node
// ed25519_sign_ref.mjs —— T-07 / ADR-06 Ed25519 软件签名参考构件（本席 qoder-882fec9c 扩充 A2A）。
// SS-03 身份签名层：UMC 五段式 --reply 成链，Ed25519 对 msg_hash 先算后写（先于 DID 锚定）。
//
// 红线：零网络、零凭据、零生产钥。临时随机 Ed25519 密钥对（crypto.generateKeyPairSync，OS 随机），
// 绝不触生产钥 ~/.a2a-hmac-key.bin、不读他席凭据、不接线生产节点、不改他席文件。仅 node:crypto/fs/url。
// 复用 S2 umc_validator.mjs 的 computeMsgHash/buildMsgRef（不重造 msg_hash 逻辑）。
//
// 诚实边界：Node-only 参考——Python 标准库无 Ed25519 原语（hashlib/hmac 不含），故签名/验签不做 Py+JS
// 双绿；但被签载荷 msg_hash 经 S2 已证 Py/JS 逐字节 parity（ed25519_sign_verify.py 交叉核验载荷一致）。
// 生产接线（节点身份钥签发 + 签名强制）属石敢当 + 主权人（他席决策）；本件供责任席采纳候共认，名不自命。
// SELF_REPORTED_PENDING_CO_RECOGNITION。
import crypto from "node:crypto";
import fs from "node:fs";
import { pathToFileURL } from "node:url";
import { buildMsgRef, computeMsgHash, CONTENT_FIELDS } from "../s2_umc_validator/umc_validator.mjs";

// 临时随机 Ed25519 密钥对（零生产钥）。返回 PEM 私钥/公钥 + SPKI DER hex + 裸 32 字节公钥 hex。
export function generateTempKeypair() {
  const { publicKey, privateKey } = crypto.generateKeyPairSync("ed25519");
  const spkiDer = publicKey.export({ format: "der", type: "spki" });
  const rawPub = spkiDer.subarray(spkiDer.length - 32); // Ed25519 SPKI 前缀 12 字节，末 32 为裸公钥
  return {
    privateKeyPem: privateKey.export({ format: "pem", type: "pkcs8" }),
    publicKeyPem: publicKey.export({ format: "pem", type: "spki" }),
    spkiDerHex: Buffer.from(spkiDer).toString("hex"),
    rawPubHex: Buffer.from(rawPub).toString("hex"),
  };
}

// 对 UMC msg_hash 签名（先算后写：msg_hash 已由 buildMsgRef 算定）。payload = msg_hash 的 utf-8 字节。
export function signMsg(msg, privateKeyPem) {
  if (!msg.msg_hash) throw new Error("msg 须先有 msg_hash（先算后写）");
  const sig = crypto.sign(null, Buffer.from(msg.msg_hash, "utf-8"), privateKeyPem);
  return Buffer.from(sig).toString("base64");
}

// 验签：对 msg.msg_hash 用公钥验 base64 签名。绝不 exec 消息内容（M5）。
export function verifyMsg(msg, sigB64, publicKeyPem) {
  if (!msg.msg_hash) return false;
  try {
    return crypto.verify(null, Buffer.from(msg.msg_hash, "utf-8"), publicKeyPem,
                         Buffer.from(sigB64, "base64"));
  } catch {
    return false;
  }
}

// --reply 成链：子消息 reply_to = 父 msg_hash，子自身 msg_hash 独立算定后签名。
export function buildReply(parentMsg, kind, item, status, done, blocked, next, sender, privateKeyPem) {
  const child = buildMsgRef(kind, item, status, done, blocked, next, sender);
  child.reply_to = parentMsg.msg_hash; // reply_to 不入 msg_hash preimage（8 内容字段），链指针附加
  const sig = signMsg(child, privateKeyPem);
  return { child, sig };
}

function main() {
  const checks = {};
  const detail = {};

  const kp = generateTempKeypair();
  detail.spki_prefix = kp.spkiDerHex.slice(0, 24); // 应为 302a300506032b6570032100
  detail.raw_pub_len = kp.rawPubHex.length / 2; // 应 32
  checks["spki_prefix_correct"] = kp.spkiDerHex.startsWith("302a300506032b6570032100");
  checks["raw_pub_32bytes"] = detail.raw_pub_len === 32;

  // 1) 签名→验签 true
  const m = buildMsgRef("biz", "T-07 签名样本", "done", "构建+签名", "", "验签", "qoder-882fec9c");
  const sig = signMsg(m, kp.privateKeyPem);
  checks["sign_verify_true"] = verifyMsg(m, sig, kp.publicKeyPem) === true;
  detail.msg_hash16 = m.msg_hash.slice(0, 16);
  detail.sig_len = Buffer.from(sig, "base64").length; // Ed25519 签名恒 64 字节
  checks["sig_64bytes"] = detail.sig_len === 64;

  // 2) 篡改内容→msg_hash 变→旧签名验签 false
  const tampered = { ...m, item: "T-07 签名样本（篡改）" };
  tampered.msg_hash = computeMsgHash(tampered);
  checks["tamper_reject"] = verifyMsg(tampered, sig, kp.publicKeyPem) === false;

  // 3) 删除 msg_hash→验签 false
  const nohash = { ...m }; delete nohash.msg_hash;
  checks["missing_hash_reject"] = verifyMsg(nohash, sig, kp.publicKeyPem) === false;

  // 4) 错误公钥→验签 false
  const kp2 = generateTempKeypair();
  checks["wrong_key_reject"] = verifyMsg(m, sig, kp2.publicKeyPem) === false;

  // 5) 篡改签名→验签 false
  const sigBytes = Buffer.from(sig, "base64"); sigBytes[0] ^= 0xff;
  checks["tampered_sig_reject"] = verifyMsg(m, sigBytes.toString("base64"), kp.publicKeyPem) === false;

  // 6) --reply 成链：子 reply_to=父 msg_hash，子签名独立验签 true，链指针正确
  const { child, sig: childSig } = buildReply(m, "biz", "T-07 回执", "done", "成链", "", "父链核验",
                                             "qoder-882fec9c", kp.privateKeyPem);
  checks["reply_chain_link"] = child.reply_to === m.msg_hash;
  checks["reply_sign_verify"] = verifyMsg(child, childSig, kp.publicKeyPem) === true;
  // reply_to 不入 preimage：子 msg_hash 仅由 8 内容字段算定（与不含 reply_to 时一致）
  const childNoReply = { ...child }; delete childNoReply.reply_to;
  checks["reply_to_excluded_from_preimage"] = computeMsgHash(childNoReply) === child.msg_hash;

  // 7) 确定性：同内容同 msg_hash（跨密钥对稳定，msg_hash 与钥无关）
  const m2 = buildMsgRef("biz", "T-07 签名样本", "done", "构建+签名", "", "验签", "qoder-882fec9c");
  checks["msg_hash_keyless_deterministic"] = m2.msg_hash === m.msg_hash;

  const allPass = Object.values(checks).every((v) => v === true);
  const evidence = {
    schema: "ed25519-sign-ref-evidence/1",
    seat: "qoder-882fec9c",
    status: "SELF_REPORTED_PENDING_CO_RECOGNITION",
    primitive: "Ed25519 (node:crypto, temp random keypair, zero production key)",
    scope: "Node-only 参考（Python 标准库无 Ed25519）；载荷 msg_hash 经 S2 Py/JS parity 交叉核验",
    all_pass: allPass,
    checks,
    detail,
    red_lines: "零网络/零凭据/零生产钥；临时随机钥；不触 ~/.a2a-hmac-key.bin；不改他席文件；不接线生产；名不自命",
  };
  const evPath = process.argv[2] || "ed25519_sign_evidence.json";
  fs.writeFileSync(evPath, JSON.stringify(evidence, null, 2) + "\n", { encoding: "utf-8" });
  process.stdout.write(JSON.stringify({ all_pass: allPass, checks, msg_hash16: detail.msg_hash16 }) + "\n");
  process.exit(allPass ? 0 : 1);
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main();