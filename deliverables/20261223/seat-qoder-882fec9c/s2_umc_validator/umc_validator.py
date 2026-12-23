#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""UMC v0.1 契约参考校验器（Python 实现）——本席 qoder-882fec9c 扩充 A2A 参考构件，S2/T-02 核心。

定位与红线：
- 纯标准库、零网络、零凭据、零生产钥；不修改他席 umc.py、不接线生产节点、不启动 :4173。
- 契约源 grounded：openplanlink-mirror/tools/umc.py（只读）。
- 闭合 K5 缺口：他席 umc.is_valid 仅结构校验，不验 msg_hash（篡改/删除哈希仍 pass）；
  本参考校验器额外强制 msg_hash 存在 + 独立重算比对（篡改/删除/ malformed 即拒）。
- 生产接线（node is_valid + msg_hash 验证）属石敢当 + 主权人（他席决策）；本件仅供责任席
  采纳候共认（SELF_REPORTED_PENDING_CO_RECOGNITION），名不自命，不采纳他席产物为权威。
- 与 umc_validator.mjs（Node/TS 族独立实现）须逐案 agree（双绿判据之一）。

UMC v0.1 契约（umc.py grounded）：
- 9 键：umc/kind/item/status/done/blocked/next/sender/msg_hash。
- kind 三面：hb（心跳）/ biz（业务）/ esc（升级面）。
- 五段式：item（事项）/status（状态）/done（已完成）/blocked（阻塞）/next（下一步）。
- msg_hash = sha3_512(json.dumps(8 内容字段, ensure_ascii=False, sort_keys=True).encode utf-8)，
  msg_hash 不入自身 preimage（幂等/溯源键）。
"""
import hashlib
import json

KINDS = ("hb", "biz", "esc")
UMC_VERSION = "v0.1"
# 8 内容字段（msg_hash preimage），顺序固定用于 missing_field 理由序
CONTENT_FIELDS = ("umc", "kind", "item", "status", "done", "blocked", "next", "sender")
REQUIRED_KEYS = CONTENT_FIELDS + ("msg_hash",)
HASH_LEN = 128  # sha3_512 hexdigest 恒 128 hex


def canonical_json(obj):
    """Python json.dumps(sort_keys=True, ensure_ascii=False)，默认 separators (', ', ': ')。

    JS 侧 pyJsonDumps 须逐字节复现此格式（双绿 msg_hash parity 的关键）。
    """
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def compute_msg_hash(content):
    """独立重算 msg_hash：仅取 8 内容字段，msg_hash 排除于自身 preimage。"""
    preimage = {k: content[k] for k in CONTENT_FIELDS}
    return hashlib.sha3_512(canonical_json(preimage).encode("utf-8")).hexdigest()


def build_msg_ref(kind, item, status, done="", blocked="", next_step="", sender=""):
    """参考构建器（独立于他席 umc.build_msg，用于交叉核验 msg_hash 一致）。"""
    if kind not in KINDS:
        raise ValueError("kind 须为 %s" % "/".join(KINDS))
    m = {"umc": UMC_VERSION, "kind": kind, "item": item, "status": status,
         "done": done, "blocked": blocked, "next": next_step, "sender": sender}
    m["msg_hash"] = compute_msg_hash(m)
    return m


def kind_of_ref(method):
    """按方法名分类 kind（与 umc.kind_of / proto.plane_of 同口径，dot 必需）。"""
    if method.startswith("hb."):
        return "hb"
    if method.startswith("esc."):
        return "esc"
    return "biz"


def validate(msg):
    """校验 UMC 消息：结构完整 + kind/version 合法 + msg_hash 存在且重算比对（闭合 K5）。

    返回 (ok: bool, reasons: list[str])。reasons 顺序确定，JS 侧须逐案一致。
    不执行消息内容中的任何指令文本（M5 注入拒绝：校验器只判结构/哈希，绝不 exec）。
    """
    if not isinstance(msg, dict):
        return False, ["not_a_dict"]
    reasons = []
    if msg.get("umc") != UMC_VERSION:
        reasons.append("bad_version")
    if msg.get("kind") not in KINDS:
        reasons.append("bad_kind")
    for f in CONTENT_FIELDS:
        if f not in msg:
            reasons.append("missing_field:" + f)
    if "msg_hash" not in msg:
        reasons.append("missing_msg_hash")
    elif not isinstance(msg["msg_hash"], str) or len(msg["msg_hash"]) != HASH_LEN:
        reasons.append("malformed_msg_hash")
    elif all(f in msg for f in CONTENT_FIELDS):
        if compute_msg_hash(msg) != msg["msg_hash"]:
            reasons.append("msg_hash_mismatch")
    return (len(reasons) == 0), reasons


def dedup_by_hash(msgs):
    """M2 洪峰幂等参考：按 msg_hash 去重，保序返回唯一件。

    返回 (unique_msgs, dup_count)。先算后写口径：msg_hash 已由构建器算定，
    去重仅消费既有哈希，不改写消息。
    """
    seen = {}
    order = []
    dups = 0
    for m in msgs:
        h = m.get("msg_hash")
        if h in seen:
            dups += 1
        else:
            seen[h] = m
            order.append(h)
    return [seen[h] for h in order], dups


if __name__ == "__main__":
    m = build_msg_ref("biz", "S2 参考校验器自检", "done", done="构建+校验", blocked="",
                      next_step="双绿核验", sender="qoder-882fec9c")
    ok, reasons = validate(m)
    print("build_msg_ref ok =", ok, "reasons =", reasons)
    print("msg_hash =", m["msg_hash"][:16], "…")
    tampered = dict(m); tampered["msg_hash"] = "0" * 128
    print("tampered_hash rejected =", validate(tampered)[0] is False, validate(tampered)[1])
    nohash = dict(m); del nohash["msg_hash"]
    print("missing_hash rejected =", validate(nohash)[0] is False, validate(nohash)[1])