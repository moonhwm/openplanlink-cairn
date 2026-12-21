#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""task_contract_selftest.py — A2A 任务协同消息契约层 + 权限模型 + 节点响应发送半
独立离线复算自测（repro.verify 动态口径 + 静态 wiring 源扫描）。

只读 import 他席纯函数件 umc / proto / perm（磁盘不改，__main__ 守卫故 import 无副作用），
独立参考实现交叉复算 UMC 五段式 msg_hash / kind 分类 / 四元标签 / 字符上限 / 四级权限判级与
端点映射；再静态扫描 a2a_node.py 与全 tools/*.py 源码，确证 perm.check / required_for /
over_limit / is_valid 是否接入运行时（wiring）。零网络零生产钥零凭据（三件纯标准库无钥）。

补 §三十 A9（_rpc_result echo-only  noted 但未审 UMC/quad/plane 构造）与 C 系列（客户端
接收半）之未覆盖面：节点响应发送半（duplex 对称）+ 任务协同消息契约层 + 权限模型 wiring。
可逐字重跑：python task_contract_selftest.py > a2a_task_contract_repro_verify_20261222.json
"""
import os
import re
import sys
import json
import glob
import hashlib
import datetime

# Force UTF-8 + LF stdout regardless of Windows locale (cp936) so redirected receipt
# matches other-seat receipts (UTF-8 LF); avoids em-dash / CJK path mojibake and CRLF.
sys.stdout.reconfigure(encoding="utf-8", newline="\n")

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, "..", "..", "openplanlink-mirror", "tools"))

report = {
    "schema": "opl-a2a-repro-verify/1",
    "mode": "dynamic_offline_independent_recompute_plus_static_wiring_scan",
    "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "verifier_seat": "qoder-882fec9c",
    "verifier_git_identity": "守藏(DF-DOC-01)",
    "target_seat": "cairn-dsh/石敢当 (node SEAT=a2a-node-local)",
    "target_surface": "A2A 任务协同消息契约层(umc/proto quad-plane)+权限模型(perm)+节点响应发送半(duplex)",
    "target_files": [
        "openplanlink-mirror/tools/umc.py",
        "openplanlink-mirror/tools/proto.py",
        "openplanlink-mirror/tools/perm.py",
        "openplanlink-mirror/tools/a2a_node.py",
        "openplanlink-mirror/tools/spinal_bridge.py",
    ],
    "method": "repro.verify hybrid: read-only import real umc/proto/perm pure functions; independent reference recompute cross-checks msg_hash/kind_of/plane_of/quad_of/over_limit/perm.check/required_for; static source scan of a2a_node.py + all tools/*.py locates runtime call sites of enforcement symbols (perm.check/required_for/over_limit/is_valid) to ground wiring conclusions; zero network zero production key zero credential.",
    "key_policy": "no_key_needed_umc_proto_perm_are_pure_stdlib (msg_hash is UNKEYED sha3_512, perm/proto pure logic)",
    "criteria": [],
    "import_ok": False,
}


def add(cid, claim, ok, evidence, kind="dynamic"):
    report["criteria"].append({"id": cid, "claim": claim, "ok": bool(ok), "evidence": evidence, "kind": kind})


try:
    sys.path.insert(0, TOOLS)
    import umc
    import proto
    import perm
    report["import_ok"] = True
    report["tools_dir_resolved"] = TOOLS
    report["observed_constants"] = {
        "umc.KINDS": list(umc.KINDS),
        "proto.QUAD_LABELS": list(proto.QUAD_LABELS),
        "proto.KIND_PLANES": list(proto.KIND_PLANES),
        "proto.MAX_CHARS": proto.MAX_CHARS,
        "proto.RATE_LIMIT": proto.RATE_LIMIT,
        "perm.LEVELS": list(perm.LEVELS),
        "perm.HIGH_RISK": sorted(perm.HIGH_RISK),
        "perm.ENDPOINT_PERMS": {"%s %s" % k: v for k, v in perm.ENDPOINT_PERMS.items()},
    }
except Exception as e:  # honest report if import path resolution fails
    report["import_error"] = repr(e)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(2)


# ---- independent reference implementations (my own recompute, not trusting real) ----
def ref_msg_hash(m):
    """Recompute UMC msg_hash over the 8 content fields (excluding msg_hash itself)."""
    content = {k: m[k] for k in ("umc", "kind", "item", "status", "done", "blocked", "next", "sender")}
    return hashlib.sha3_512(json.dumps(content, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def ref_kind(method):
    if method.startswith("hb."):
        return "hb"
    if method.startswith("esc."):
        return "esc"
    return "biz"


def ref_quad(m):
    return {k: m.get(k) for k in ("priority", "ttl", "delivery", "reply_to")}


def ref_over(text):
    return len(text) > 8000


_REF_ORDER = {"read": 0, "execute": 1, "manage": 2, "audit": 3}


def ref_check(level, required):
    if level not in _REF_ORDER or required not in _REF_ORDER:
        return False
    return _REF_ORDER[level] >= _REF_ORDER[required]


_REF_ENDPOINTS = {
    ("GET", "/"): "read",
    ("GET", "/.well-known/agent-card.json"): "read",
    ("GET", "/heartbeat"): "read",
    ("GET", "/mailbox"): "read",
    ("POST", "/"): "execute",
    ("GET", "/dlq"): "audit",
    ("POST", "/dlq/retry"): "manage",
    ("GET", "/audit"): "audit",
}


def ref_required(method, path):
    for (m, p), lvl in _REF_ENDPOINTS.items():
        if m == method and (path == p or path.startswith(p + "/")):
            return lvl
    return "execute"


# K1: build_msg nine keys + msg_hash == independent recompute over 8 content fields
m = umc.build_msg("biz", "seat/hello", "done", done="已回显", blocked="", next_step="", sender="a2a-node-local")
expect_keys = {"umc", "kind", "item", "status", "done", "blocked", "next", "sender", "msg_hash"}
k1_keys = set(m.keys()) == expect_keys
k1_hash = m["msg_hash"] == ref_msg_hash(m)
add("K1", "umc.build_msg returns 9 keys (umc/kind/item/status/done/blocked/next/sender/msg_hash); msg_hash == independent sha3_512 recompute over the 8 content fields (sort_keys,ensure_ascii=False), msg_hash excluded from its own preimage",
    k1_keys and k1_hash,
    "keys=%s msg_hash_match_independent=%s hash16=%s" % (sorted(m.keys()), k1_hash, m["msg_hash"][:16]))

# K2: invalid kind raises ValueError; hb/biz/esc accepted
k2_bad = False
try:
    umc.build_msg("bogus", "x", "done")
except ValueError:
    k2_bad = True
k2_good = all(umc.build_msg(k, "x", "done")["kind"] == k for k in ("hb", "biz", "esc"))
add("K2", "build_msg rejects kind not in KINDS with ValueError; accepts hb/biz/esc",
    k2_bad and k2_good, "invalid_kind_raises_ValueError=%s hb_biz_esc_accepted=%s" % (k2_bad, k2_good))

# K3: msg_hash content-deterministic (idempotency key); node echo args constant -> constant hash
mA = umc.build_msg("biz", "seat/hello", "done", done="已回显", blocked="", next_step="", sender="a2a-node-local")
mB = umc.build_msg("biz", "seat/hello", "done", done="已回显", blocked="", next_step="", sender="a2a-node-local")
mC = umc.build_msg("biz", "seat/hello", "done", done="已回显", blocked="", next_step="", sender="other-seat")
k3_same = mA["msg_hash"] == mB["msg_hash"]
k3_diff_sender = mA["msg_hash"] != mC["msg_hash"]
add("K3", "msg_hash is content-addressed deterministic: identical args -> identical hash (node echo args constant => constant msg_hash across all hello responses, idempotency key is content-derived NOT per-message unique; per-message uniqueness comes from envelope nonce secrets.token_hex(16)); changing sender changes hash",
    k3_same and k3_diff_sender,
    "identical_args_same_hash=%s different_sender_different_hash=%s echo_hash16=%s" % (k3_same, k3_diff_sender, mA["msg_hash"][:16]))

# K4: msg_hash UNKEYED (forgeable) — independent recompute needs no secret
forged = ref_msg_hash(mA)  # no key, pure hashlib.sha3_512
k4_unkeyed = forged == mA["msg_hash"]
add("K4", "msg_hash is UNKEYED sha3_512 (NOT HMAC): anyone can recompute/forge it with no secret — it is an integrity/idempotency/provenance tag, NOT authentication (contrast envelope tag which requires the 64B HMAC key). Demonstrated by independent no-secret recompute matching.",
    k4_unkeyed, "no_secret_recompute_matches=%s (msg_hash forgeable by design; auth lives in envelope HMAC tag, not UMC msg_hash)" % k4_unkeyed)

# K5: is_valid passes TAMPERED msg_hash (structural-only, does not verify hash) — genuine gap
tampered = dict(mA)
tampered["msg_hash"] = "0" * 128  # forged/wrong hash
k5_tamper_passes = umc.is_valid(tampered) is True
no_hash = {k: v for k, v in mA.items() if k != "msg_hash"}
k5_nohash_passes = umc.is_valid(no_hash) is True
add("K5", "GENUINE GAP: umc.is_valid is STRUCTURAL-ONLY — it passes a message whose msg_hash is tampered to all-zeros, and even a message with msg_hash entirely removed. is_valid does NOT recompute/verify msg_hash; umc.py has NO verify_msg_hash primitive. A consumer trusting is_valid to authenticate msg_hash would be wrong.",
    k5_tamper_passes and k5_nohash_passes,
    "is_valid(tampered_hash_all_zeros)=%s is_valid(msg_hash_removed)=%s (both True => is_valid does not verify integrity)" % (k5_tamper_passes, k5_nohash_passes))

# K6: is_valid rejects missing five-segment field / wrong version / bad kind / non-dict
bad_cases = {}
miss = dict(mA); del miss["next"]; bad_cases["missing_next"] = umc.is_valid(miss)
ver = dict(mA); ver["umc"] = "v9.9"; bad_cases["wrong_version"] = umc.is_valid(ver)
kind = dict(mA); kind["kind"] = "bogus"; bad_cases["bad_kind"] = umc.is_valid(kind)
bad_cases["non_dict"] = umc.is_valid("not a dict")
bad_cases["valid_control"] = umc.is_valid(mA)
k6 = (not bad_cases["missing_next"]) and (not bad_cases["wrong_version"]) and (not bad_cases["bad_kind"]) and (not bad_cases["non_dict"]) and bad_cases["valid_control"]
add("K6", "is_valid rejects missing five-segment field (next), wrong umc version, invalid kind, non-dict; accepts a well-formed message (structural contract enforced)",
    k6, "is_valid_results=%s" % bad_cases)

# K7: umc.kind_of == proto.plane_of == independent reference across prefixes; dot required
methods = ["hb.ping", "hb.", "hb", "biz.seat/send", "biz.", "esc.trace", "esc.", "esc", "seat/hello", "", "heartbeat", "HB.ping", "xhb.ping"]
k7_rows = []
k7_agree = True
for meth in methods:
    a, b, c = umc.kind_of(meth), proto.plane_of(meth), ref_kind(meth)
    k7_rows.append((meth, a, b, c))
    if not (a == b == c):
        k7_agree = False
k7_dot = umc.kind_of("hb") == "biz" and umc.kind_of("hb.") == "hb"  # dot required
add("K7", "umc.kind_of === proto.plane_of === independent reference for all tested methods (DUPLICATE classification logic in two modules; node calls BOTH at :189/:193 => result.umc.kind always == result.plane, redundant two-source-of-truth); prefix requires the DOT ('hb'->biz not hb, 'hb.'->hb); empty/unknown/uppercase->biz catch-all",
    k7_agree and k7_dot,
    "all_agree=%s dot_required(hb->biz,hb.->hb)=%s rows(method,umc.kind_of,proto.plane_of,ref)=%s" % (k7_agree, k7_dot, k7_rows))

# K8: quad_of extracts exactly 4 labels, absent->None, extra dropped
q_in = {"msg": "强制 A2A 使用", "priority": "high", "extra": "drop"}
q_real = proto.quad_of(q_in)
q_ref = ref_quad(q_in)
q_empty = proto.quad_of({})
k8 = q_real == q_ref == {"priority": "high", "ttl": None, "delivery": None, "reply_to": None} and q_empty == {"priority": None, "ttl": None, "delivery": None, "reply_to": None}
add("K8", "proto.quad_of projects exactly QUAD_LABELS (priority/ttl/delivery/reply_to), absent label -> None (docstring says '缺省给出默认值' but default is None, NOT a semantic default), extra keys (msg/extra) dropped; node hello params={msg:...} => all four labels None",
    k8, "quad_of({msg,priority:high,extra})=%s quad_of({})=%s matches_independent=%s" % (q_real, q_empty, q_real == q_ref))

# K9: over_limit boundary exclusive (>8000)
k9_rows = [(n, proto.over_limit("x" * n), ref_over("x" * n)) for n in (7999, 8000, 8001)]
k9 = all(a == b for (_, a, b) in k9_rows) and proto.over_limit("x" * 8000) is False and proto.over_limit("x" * 8001) is True
add("K9", "proto.over_limit boundary EXCLUSIVE (>MAX_CHARS=8000): 8000 chars -> False (not over), 8001 -> True; real == independent reference (contrast RateLimiter purge which is INCLUSIVE >=window)",
    k9, "over_limit(n,real,ref)=%s" % k9_rows)

# K10: perm.check full 4x4 matrix == independent reference; audit>=manage; unknown fail-closed
k10_matrix_ok = True
k10_matrix = []
for lv in perm.LEVELS:
    row = []
    for rq in perm.LEVELS:
        real, ref = perm.check(lv, rq), ref_check(lv, rq)
        row.append(real)
        if real != ref:
            k10_matrix_ok = False
    k10_matrix.append((lv, row))
k10_audit_manage = perm.check("audit", "manage") is True
k10_unknown = perm.check("bogus", "read") is False and perm.check("read", "bogus") is False
add("K10", "perm.check linear order read<execute<manage<audit: full 4x4 matrix == independent reference; audit SATISFIES manage (audit>=manage True => linear order grants auditor manage/write privilege, a separation-of-duties design choice per docstring '审计高于管理'); unknown level/required fail-CLOSED False",
    k10_matrix_ok and k10_audit_manage and k10_unknown,
    "matrix(level->[read,execute,manage,audit])=%s audit>=manage=%s unknown_fail_closed=%s" % (k10_matrix, k10_audit_manage, k10_unknown))

# K11: required_for endpoint mapping == independent reference incl prefix + default execute
ep_cases = [("GET", "/"), ("GET", "/.well-known/agent-card.json"), ("GET", "/heartbeat"),
            ("GET", "/mailbox"), ("GET", "/mailbox/cairn-dsh"), ("POST", "/"),
            ("GET", "/dlq"), ("POST", "/dlq/retry"), ("GET", "/audit"),
            ("GET", "/panel"), ("POST", "/model"), ("GET", "/unknown")]
k11_rows = []
k11_ok = True
for (meth, path) in ep_cases:
    real, ref = perm.required_for(meth, path), ref_required(meth, path)
    k11_rows.append((meth, path, real, ref))
    if real != ref:
        k11_ok = False
k11_default = perm.required_for("GET", "/panel") == "execute" and perm.required_for("POST", "/model") == "execute"
add("K11", "perm.required_for endpoint mapping == independent reference: /mailbox/<seat> prefix-matches read; unmapped REAL node endpoints (/panel do_GET:241, /model do_POST:281) and unknown paths default to 'execute' (fail-OPEN-to-execute, NOT read) — perm map does not even cover /panel,/model",
    k11_ok and k11_default,
    "rows(method,path,real,ref)=%s unmapped_real_endpoints_default_execute=%s" % (k11_rows, k11_default))

# K12: required_for method-sensitive GET vs POST /dlq/retry
k12_get = perm.required_for("GET", "/dlq/retry")
k12_post = perm.required_for("POST", "/dlq/retry")
k12 = k12_get == "audit" and k12_post == "manage"
add("K12", "required_for is method-sensitive: GET /dlq/retry -> audit (prefix-matches GET /dlq earlier in dict), POST /dlq/retry -> manage (exact match). Same path different method different required level.",
    k12, "GET /dlq/retry=%s (audit) POST /dlq/retry=%s (manage)" % (k12_get, k12_post))

# ---- static wiring source scan (reproducible): locate RUNTIME call sites of enforcement symbols ----
def scan_calls(symbol):
    """Return (runtime_sites, selftest_sites, def_sites) across all tools/*.py for a call symbol."""
    call_re = re.compile(r"\b" + re.escape(symbol) + r"\s*\(")
    runtime, selftest, defs = [], [], []
    for fp in sorted(glob.glob(os.path.join(TOOLS, "*.py"))):
        fn = os.path.basename(fp)
        with open(fp, "r", encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        main_idx = len(lines)
        for i, ln in enumerate(lines):
            if "__name__" in ln and "__main__" in ln:
                main_idx = i
                break
        for i, ln in enumerate(lines):
            if ln.strip().startswith("def ") and symbol in ln:
                defs.append("%s:%d" % (fn, i + 1))
                continue
            if call_re.search(ln):
                site = "%s:%d" % (fn, i + 1)
                if i >= main_idx:
                    selftest.append(site)
                else:
                    runtime.append(site)
    return runtime, selftest, defs


node_path = os.path.join(TOOLS, "a2a_node.py")
with open(node_path, "r", encoding="utf-8") as fh:
    node_src = fh.read()

perm_runtime, perm_selftest, perm_defs = scan_calls("required_for")
check_runtime, check_selftest, check_defs = scan_calls("perm.check")
over_runtime, over_selftest, over_defs = scan_calls("over_limit")
valid_runtime, valid_selftest, valid_defs = scan_calls("is_valid")

# K13: perm imported but check/required_for ZERO runtime call sites anywhere
k13_import = "import perm" in node_src
k13_no_runtime = (len(perm_runtime) == 0 and len(check_runtime) == 0)
add("K13", "WIRING GAP (parallel A1 audit-chain): node imports perm (:24) but perm.check / required_for have ZERO runtime call sites in ANY tools/*.py (only perm.py def + __main__ self-test). The four-level permission model (read<execute<manage<audit) is DECLARED but NOT ENFORCED at the node; do_GET/do_POST gate on TOTP(MFA)+HMAC verify_envelope+RateLimiter only, never perm.check. perm.py is import-only dead enforcement.",
    k13_import and k13_no_runtime,
    "node_imports_perm=%s required_for_runtime_sites=%s perm.check_runtime_sites=%s required_for_selftest_sites=%s defs=%s" % (k13_import, perm_runtime, check_runtime, perm_selftest, perm_defs),
    kind="static_wiring")

# K14: over_limit / MAX_CHARS ZERO runtime call sites; node no char-limit check
k14_no_runtime = len(over_runtime) == 0
k14_node_absent = "over_limit" not in node_src and "MAX_CHARS" not in node_src
add("K14", "WIRING GAP: proto.over_limit / MAX_CHARS=8000 declared but ZERO runtime call sites in ANY tools/*.py (only proto.py def + __main__). node do_POST reads Content-Length and json.loads with NO 8000-char cap check (over_limit/MAX_CHARS absent from a2a_node.py). The declared message char limit is NOT enforced at the node request handler.",
    k14_no_runtime and k14_node_absent,
    "over_limit_runtime_sites=%s selftest_sites=%s node_contains_over_limit_or_MAX_CHARS=%s" % (over_runtime, over_selftest, not k14_node_absent),
    kind="static_wiring")

# K15: is_valid ZERO runtime; node emits umc.build_msg but never verifies
k15_no_runtime = len(valid_runtime) == 0
k15_node_emits = "umc.build_msg" in node_src
k15_node_no_valid = "is_valid" not in node_src
add("K15", "WIRING GAP: umc.is_valid has ZERO runtime call sites (only umc.py def + __main__). node EMITS umc.build_msg into the response (_rpc_result :189) but NEVER calls is_valid nor verifies msg_hash on any incoming message. UMC msg_hash is an EMIT-ONLY provenance/idempotency tag with no verification primitive wired anywhere (contrast envelope tag which has verify_envelope).",
    k15_no_runtime and k15_node_emits and k15_node_no_valid,
    "is_valid_runtime_sites=%s node_emits_umc.build_msg=%s node_contains_is_valid=%s" % (valid_runtime, k15_node_emits, not k15_node_no_valid),
    kind="static_wiring")

# K16: node response send-half duplex symmetry (static source confirmation)
k16_build = 'M.build_envelope(SEAT, envelope["sender_id"], resp_bytes, KEY, KEY_ID)' in node_src
k16_id = '"id": rpc.get("id")' in node_src
k16_resp_sign = "resp_bytes = json.dumps(result" in node_src
add("K16", "DUPLEX SEND-HALF CONFIRMED (completes client C2/C3 receive-half): node response build_envelope(SEAT, envelope[sender_id], resp_bytes, KEY, KEY_ID) (:331) sets sender=node SEAT, recipient=original request sender — direction reversal EXACTLY matches client C3 expectation (response sender=NODE_SEAT recipient=SENDER). RPC id echoed (:194) into resp_bytes which is signed (:330-331) => id authenticated; build_envelope default nonce=secrets.token_hex(16) => FRESH response nonce (not request nonce, so client per-sender replay cache C2 won't reject); KEY_ID symmetric. Full duplex handshake closes correctly.",
    k16_build and k16_id and k16_resp_sign,
    "node_build_envelope(SEAT,sender,resp_bytes,KEY,KEY_ID)=%s id_echoed=%s resp_bytes_signed=%s" % (k16_build, k16_id, k16_resp_sign),
    kind="static_duplex")

# K17: cross-module msg_hash algorithm divergence
umc_path = os.path.join(TOOLS, "umc.py")
spinal_path = os.path.join(TOOLS, "spinal_bridge.py")
with open(umc_path, "r", encoding="utf-8") as fh:
    umc_src = fh.read()
spinal_exists = os.path.exists(spinal_path)
spinal_src = ""
if spinal_exists:
    with open(spinal_path, "r", encoding="utf-8") as fh:
        spinal_src = fh.read()
k17_umc_sha3 = "hashlib.sha3_512" in umc_src
k17_spinal_md5 = "hashlib.md5" in spinal_src and "[:16]" in spinal_src
add("K17", "CROSS-MODULE msg_hash DIVERGENCE: umc.py msg_hash = hashlib.sha3_512 full 128-hex (:22) vs spinal_bridge.py msg_hash = hashlib.md5(payload)[:16] 64-bit (:48, docstring :7 explicitly '去重核验，非本席本地 HMAC 信封'). SAME field name 'msg_hash' carries DIFFERENT algorithm/length across layers (UMC message contract vs spinal bus dedup). Both are dedup/provenance NOT MAC, so not an auth hole; but MD5[:16] is a weak 64-bit collision-prone dedup key and the shared field name risks cross-layer confusion.",
    k17_umc_sha3 and k17_spinal_md5,
    "umc_uses_sha3_512=%s spinal_bridge_uses_md5_trunc16=%s spinal_exists=%s" % (k17_umc_sha3, k17_spinal_md5, spinal_exists),
    kind="static_crossmodule")

ok_count = sum(1 for c in report["criteria"] if c["ok"])
total = len(report["criteria"])
report["summary"] = "%d/%d criteria ok" % (ok_count, total)
report["wiring_scan"] = {
    "required_for": {"runtime": perm_runtime, "selftest": perm_selftest, "defs": perm_defs},
    "perm.check": {"runtime": check_runtime, "selftest": check_selftest, "defs": check_defs},
    "over_limit": {"runtime": over_runtime, "selftest": over_selftest, "defs": over_defs},
    "is_valid": {"runtime": valid_runtime, "selftest": valid_selftest, "defs": valid_defs},
}
report["honest_boundary"] = (
    "Offline pure-function self-test (read-only import umc/proto/perm, __main__-guarded so import has no side effect; independent reference recompute cross-checks every pure-function result) PLUS reproducible static source scan of a2a_node.py and all tools/*.py for runtime call sites. "
    "Does NOT start :4173 node (other-seat 石敢当 territory), does NOT run test_a2a_node.py (spawns node + reads production key), does NOT run a2a_client.py main() (reads production key + connects :4173), does NOT touch production key ~/.a2a-hmac-key.bin, zero network zero credential. "
    "umc/proto/perm are pure stdlib (msg_hash UNKEYED sha3_512, perm/proto pure logic), no key needed. "
    "K1-K12 empirically ground the message-contract/permission pure functions via independent recompute. K13-K15/K17 are STATIC source-scan conclusions (call-site absence/presence), NOT live runtime exploit demonstrations: 'not wired' means no runtime call site exists in the scanned source, grounded by reproducible regex scan, not by sending live requests. K16 is STATIC source confirmation of the response build_envelope direction args, NOT a live handshake. "
    "Wiring gaps (K13 perm not enforced / K14 char limit not enforced / K15 msg_hash emit-only) are parallel to A1 (audit-chain primitive exists but node _audit not wired): primitive exists, runtime enforcement absent. Whether to wire them (perm.check gate / over_limit gate / msg_hash verify) belongs to responsible seat 石敢当/cairn-dsh + sovereign; this seat only surfaces, does not modify other-seat files. "
    "msg_hash unkeyed/forgeable (K4) and is_valid structural-only (K5) are BY-DESIGN per docstrings (msg_hash=幂等/溯源 not auth; auth lives in envelope HMAC tag), surfaced as semantic boundaries not as broken authentication. "
    "mirror is blob:none partial clone, stale checkout not excluded, no commit-history intent claimed."
)
report["self_correction"] = (
    "Before asserting import safety, re-read umc.py(48)/proto.py(69)/perm.py(51) full: module level only stdlib imports + constants + defs, __main__ self-test guarded so import triggers no network/key/file side effect. "
    "Before asserting 'not wired' (K13/K14/K15), did NOT infer from reading a2a_node.py alone — ran a reproducible regex call-site scan across ALL tools/*.py separating def / __main__ self-test / RUNTIME sites, so the absence-of-runtime-call claim is grounded by full-directory evidence not single-file inference (B3). "
    "K5 tampered-hash demonstration: confirmed is_valid source (:36-40) checks only structure keys, never recomputes msg_hash, before asserting the gap. "
    "K7 dot-prefix edge ('hb'->biz not hb) derived from startswith('hb.') then empirically confirmed, not assumed. "
    "K10 audit>=manage separation-of-duties observation grounded in full 4x4 matrix vs independent order reference, and labeled a DESIGN CHOICE per docstring not a bug. "
    "K16 duplex direction: confirmed exact build_envelope(SEAT, envelope[sender_id],...) arg order in node source (:331) matches client C3 verify_envelope(...,NODE_SEAT,SENDER,...) expectation before asserting symmetry. "
    "K17 cross-module divergence: read both umc.py:22 (sha3_512) and spinal_bridge.py:48 (md5[:16]) actual source, labeled dedup-not-MAC so not overclaimed as auth hole. "
    "Independent references (ref_msg_hash/ref_kind/ref_quad/ref_over/ref_check/ref_required) are my own recompute, real-code agreement verified not assumed."
)
report["red_lines_observed"] = [
    "read-only import umc/proto/perm no other-seat file modified",
    "static source scan reads a2a_node.py + tools/*.py text only no execution of node",
    ":4173 node not started test_a2a_node.py not run a2a_client.py main() not run",
    "production key ~/.a2a-hmac-key.bin not touched (umc/proto/perm need no key)",
    "zero network zero credential",
    "other-seat territory not crossed no impersonation",
    "delivered reported reusable self-test tool not throwaway scratch",
    "additive zero touch authoritative roster and SEATS",
    "B3 full-directory call-site scan before asserting not-wired; independent reference cross-check before asserting agreement",
    "static wiring/duplex findings labeled CONFIRMED_STATIC source-scan not live exploit; pass=null only report not judge (fix belongs to responsible seat + sovereign)",
]
report["pass"] = None

print(json.dumps(report, ensure_ascii=False, indent=2))