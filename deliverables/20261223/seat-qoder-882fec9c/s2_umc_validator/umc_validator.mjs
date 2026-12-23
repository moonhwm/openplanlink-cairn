#!/usr/bin/env node
// umc_validator.mjs —— UMC v0.1 契约参考校验器（Node/TS 族独立实现）。
// 本席 qoder-882fec9c 扩充 A2A 参考构件，S2/T-02 核心。与 umc_validator.py 须逐案 agree（双绿）。
//
// 红线：零网络、零凭据、零生产钥；不修改他席 umc.py、不接线生产节点。仅 Node 标准库 crypto/fs。
// 闭合 K5：强制 msg_hash 存在 + 独立重算比对（他席 umc.is_valid 仅结构校验不验哈希）。
// 生产接线属石敢当 + 主权人（他席）；本件供责任席采纳候共认，名不自命。
//
// 命门 parity：pyJsonDumps 逐字节复现 Python json.dumps(sort_keys=True, ensure_ascii=False)，
// 默认 separators (', ', ': ')。JS JSON.stringify 默认无空格，故不可直接用，须自实现。
// 契约源 grounded：openplanlink-mirror/tools/umc.py（只读）。
import crypto from "node:crypto";
import fs from "node:fs";
import { pathToFileURL } from "node:url";

export const KINDS = ["hb", "biz", "esc"];
export const UMC_VERSION = "v0.1";
export const CONTENT_FIELDS = ["umc", "kind", "item", "status", "done", "blocked", "next", "sender"];
export const HASH_LEN = 128;

// Python json 字符串转义（ensure_ascii=False）：短转义 + 其余 <0x20 控制符 \u00xx，非 ASCII 原样。
function pyStr(s) {
  let out = '"';
  for (const ch of s) {
    const c = ch.codePointAt(0);
    if (ch === '"') out += '\\"';
    else if (ch === "\\") out += "\\\\";
    else if (ch === "\n") out += "\\n";
    else if (ch === "\r") out += "\\r";
    else if (ch === "\t") out += "\\t";
    else if (ch === "\b") out += "\\b";
    else if (ch === "\f") out += "\\f";
    else if (c < 0x20) out += "\\u" + c.toString(16).padStart(4, "0");
    else out += ch;
  }
  return out + '"';
}

// 复现 Python json.dumps(sort_keys=True, ensure_ascii=False)，separators (', ', ': ')。
// 仅用于 UMC 内容字段（全字符串）；不含 float（Python repr 与 JS String 可能异，夹具避免）。
export function pyJsonDumps(obj) {
  if (obj === null || obj === undefined) return "null";
  if (typeof obj === "boolean") return obj ? "true" : "false";
  if (typeof obj === "number") return String(obj);
  if (typeof obj === "string") return pyStr(obj);
  if (Array.isArray(obj)) return "[" + obj.map(pyJsonDumps).join(", ") + "]";
  if (typeof obj === "object") {
    const keys = Object.keys(obj).sort();
    return "{" + keys.map((k) => pyStr(k) + ": " + pyJsonDumps(obj[k])).join(", ") + "}";
  }
  return "null";
}

function sha3_512(buf) {
  return crypto.createHash("sha3-512").update(buf).digest("hex");
}

export function computeMsgHash(content) {
  const preimage = {};
  for (const f of CONTENT_FIELDS) preimage[f] = content[f];
  return sha3_512(Buffer.from(pyJsonDumps(preimage), "utf-8"));
}

export function buildMsgRef(kind, item, status, done = "", blocked = "", nextStep = "", sender = "") {
  if (!KINDS.includes(kind)) throw new Error("kind 须为 " + KINDS.join("/"));
  const m = { umc: UMC_VERSION, kind, item, status, done, blocked, next: nextStep, sender };
  m.msg_hash = computeMsgHash(m);
  return m;
}

export function kindOfRef(method) {
  if (method.startsWith("hb.")) return "hb";
  if (method.startsWith("esc.")) return "esc";
  return "biz";
}

const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);

// 返回 {ok, reasons}，reasons 顺序与 Python validate 逐案一致。绝不 exec 消息内容指令（M5）。
export function validate(msg) {
  if (msg === null || typeof msg !== "object" || Array.isArray(msg)) {
    return { ok: false, reasons: ["not_a_dict"] };
  }
  const reasons = [];
  if (msg.umc !== UMC_VERSION) reasons.push("bad_version");
  if (!KINDS.includes(msg.kind)) reasons.push("bad_kind");
  for (const f of CONTENT_FIELDS) if (!has(msg, f)) reasons.push("missing_field:" + f);
  if (!has(msg, "msg_hash")) reasons.push("missing_msg_hash");
  else if (typeof msg.msg_hash !== "string" || msg.msg_hash.length !== HASH_LEN) reasons.push("malformed_msg_hash");
  else if (CONTENT_FIELDS.every((f) => has(msg, f))) {
    if (computeMsgHash(msg) !== msg.msg_hash) reasons.push("msg_hash_mismatch");
  }
  return { ok: reasons.length === 0, reasons };
}

// M2 洪峰幂等参考：按 msg_hash 去重保序。
export function dedupByHash(msgs) {
  const seen = new Map();
  const order = [];
  let dups = 0;
  for (const m of msgs) {
    const h = m.msg_hash;
    if (seen.has(h)) dups += 1;
    else { seen.set(h, m); order.push(h); }
  }
  return { unique: order.map((h) => seen.get(h)), dups };
}

// CLI：node umc_validator.mjs <fixtures.json> → stdout 输出 verdicts JSON（供 Python runner 比对）。
function main() {
  const fxPath = process.argv[2];
  if (!fxPath) {
    const m = buildMsgRef("biz", "S2 参考校验器自检", "done", "构建+校验", "", "双绿核验", "qoder-882fec9c");
    const v = validate(m);
    process.stdout.write(JSON.stringify({ selftest: v, msg_hash: m.msg_hash.slice(0, 16) }) + "\n");
    return;
  }
  const fx = JSON.parse(fs.readFileSync(fxPath, "utf-8"));
  const cases = (fx.cases || []).map((c) => {
    const v = validate(c.msg);
    let recomputed = null;
    if (c.msg && typeof c.msg === "object" && !Array.isArray(c.msg) && CONTENT_FIELDS.every((f) => has(c.msg, f))) {
      recomputed = computeMsgHash(c.msg);
    }
    return { id: c.id, ok: v.ok, reasons: v.reasons, recomputed_hash: recomputed };
  });
  const flood = fx.m2_flood || [];
  const floodValid = flood.every((m) => validate(m).ok);
  const dd = dedupByHash(flood);
  const replay = fx.replay || [];
  const replayFP = replay.filter((m) => !validate(m).ok).length;
  const out = {
    schema: "umc-validator-verdicts/1",
    cases,
    m2_flood: { total: flood.length, unique: dd.unique.length, dups: dd.dups, all_valid: floodValid, false_positives: flood.filter((m) => !validate(m).ok).length },
    replay: { total: replay.length, false_positives: replayFP },
  };
  process.stdout.write(JSON.stringify(out) + "\n");
}

// __main__ 守卫：仅直接运行时执行 CLI，被 import 时无副作用（pathToFileURL 正确处理 Windows 中文路径）。
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main();