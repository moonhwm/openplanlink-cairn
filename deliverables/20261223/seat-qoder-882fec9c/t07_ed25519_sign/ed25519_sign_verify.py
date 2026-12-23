#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""ed25519_sign_verify.py —— T-07 Ed25519 参考构件交叉核验 runner（本席 qoder-882fec9c）。

诚实边界：Ed25519 签名/验签原语为 Node-only（Python 标准库 hashlib/hmac 无 Ed25519）。
本 runner 不重造 Ed25519，而是交叉核验：
1. 被签载荷 msg_hash 的 Py/JS parity——Py 参考构建器算定的 msg_hash == Node 参考签名所用 msg_hash。
2. Node 自检 all_pass（12 判据：SPKI/裸钥/签名长/验签/四拒/成链/preimage 排除/确定性）。
零网络零凭据零生产钥；只读 import 本席 S2 Py 参考；本地 node 子进程；不改他席文件；不接线生产。
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.abspath(os.path.join(HERE, "..", "s2_umc_validator"))
sys.path.insert(0, S2)
import umc_validator as ref  # 本席 S2 Py 参考校验器

SAMPLE = ("biz", "T-07 签名样本", "done", "构建+签名", "", "验签", "qoder-882fec9c")


def run():
    checks = {}
    detail = {}

    # Py 侧算定被签载荷 msg_hash
    py_m = ref.build_msg_ref(*SAMPLE)
    py_hash = py_m["msg_hash"]
    detail["py_msg_hash16"] = py_hash[:16]

    # Node 参考自检（临时随机钥，零生产钥）
    mjs = os.path.join(HERE, "ed25519_sign_ref.mjs")
    ev_path = os.path.join(HERE, "ed25519_sign_evidence.json")
    proc = subprocess.run(["node", mjs, ev_path], capture_output=True, text=True, encoding="utf-8")
    checks["node_selftest_rc0"] = proc.returncode == 0
    detail["node_returncode"] = proc.returncode
    js = None
    if proc.returncode == 0:
        try:
            js = json.loads(proc.stdout)
        except Exception as e:
            detail["js_parse_error"] = str(e)[:120]
    if js is None:
        detail["node_stderr"] = (proc.stderr or "")[:300]
        checks["node_selftest_rc0"] = False

    # 1) 载荷 parity：Py msg_hash == Node 签名所用 msg_hash
    if js is not None:
        checks["payload_msg_hash_parity"] = (py_hash[:16] == js.get("msg_hash16"))
        detail["js_msg_hash16"] = js.get("msg_hash16")
        checks["node_all_pass"] = js.get("all_pass") is True
        detail["node_checks"] = js.get("checks", {})
    else:
        checks["payload_msg_hash_parity"] = False
        checks["node_all_pass"] = False

    # 2) reply_to 不入 preimage 的 Py 侧独立复核（8 内容字段算定，与附加 reply_to 无关）
    child = ref.build_msg_ref("biz", "T-07 回执", "done", "成链", "", "父链核验", "qoder-882fec9c")
    h_before = child["msg_hash"]
    child["reply_to"] = py_hash  # 附加链指针
    h_after = ref.compute_msg_hash(child)  # 仅取 8 内容字段，reply_to 排除
    checks["reply_to_excluded_py"] = (h_before == h_after)

    # 3) 读 Node evidence 文件核实落盘一致
    if os.path.isfile(ev_path):
        ev = json.load(open(ev_path, encoding="utf-8"))
        checks["evidence_file_all_pass"] = ev.get("all_pass") is True
        detail["evidence_schema"] = ev.get("schema")
        detail["evidence_scope"] = ev.get("scope")
    else:
        checks["evidence_file_all_pass"] = False

    scored = [v for v in checks.values() if v is not None]
    all_pass = bool(scored) and all(scored)
    evidence = {
        "schema": "ed25519-crosscheck-evidence/1",
        "seat": "qoder-882fec9c",
        "status": "SELF_REPORTED_PENDING_CO_RECOGNITION",
        "all_pass": all_pass,
        "checks": checks,
        "detail": detail,
        "honest_boundary": "Ed25519 原语 Node-only（Python 标准库无）；本 runner 交叉核验载荷 msg_hash Py/JS parity + Node 自检 all_pass，不重造 Ed25519",
        "red_lines": "零网络/零凭据/零生产钥；临时随机钥；只读 import 本席 S2 Py 参考；不改他席文件；不接线生产",
    }
    out = os.path.join(HERE, "ed25519_crosscheck_evidence.json")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(evidence, f, ensure_ascii=False, indent=2)

    print("=== T-07 Ed25519 参考交叉核验 ===")
    for k, v in checks.items():
        print("  %-28s %s" % (k, "PASS" if v is True else "FAIL"))
    print("all_pass =", all_pass)
    print("payload parity: Py", detail["py_msg_hash16"], "== JS", detail.get("js_msg_hash16"))
    print("evidence ->", out)
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(run())