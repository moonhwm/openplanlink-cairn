#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""perm_matrix_verify.py —— SS-08/K10 权限矩阵独立参考交叉核验 runner（本席 qoder-882fec9c）。

定位与红线：
- 纯标准库＋只读 import 他席 perm.py 纯函数（__main__ 守卫无副作用，向上定位 mirror/tools）。
- 零网络零凭据零生产钥；不接线 node（属石敢当＋主权人 GATED）；不改他席文件；名不自命候共认。
- 本席 OWN 参考自检（parity 判据）all_pass 适用；K11/ABSENT 属他席 node 接线缺口之
  CONFIRMED_STATIC finding（只确证行为不判他席 pass/fail 不伪造修复，接线 GATED 他席）。
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def locate_tools():
    """向上逐级定位含 perm.py 的 tools 目录（staging 与 cairn 归档位置不同）。"""
    d = HERE
    for _ in range(12):
        for cand in (os.path.join(d, "openplanlink-mirror", "tools"), os.path.join(d, "tools")):
            if os.path.isfile(os.path.join(cand, "perm.py")):
                return cand
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    raise RuntimeError("perm.py not found upward from " + HERE)


sys.path.insert(0, locate_tools())
import perm as ref          # 他席纯函数（只读 import，__main__ 守卫无副作用）
sys.path.insert(0, HERE)
import perm_matrix_ref as mine   # 本席独立参考


def impl(p, q):
    return (not p) or q


def run():
    checks = {}
    detail = {}
    L = mine.LEVELS

    # 1) 4×4=16 格矩阵 parity：本席独立矩阵 == 他席 check 逐格
    m = mine.build_matrix()
    mism = [(l, r) for (l, r), v in m.items() if ref.check(l, r) != v]
    checks["matrix_4x4_parity_16cells"] = (len(m) == 16 and not mism)
    detail["matrix"] = {"%s>=%s" % (l, r): v for (l, r), v in m.items()}
    detail["matrix_mismatches"] = ["%s>=%s" % (l, r) for (l, r) in mism]

    # 2) 未知 level/required fail-CLOSED（他席与本席均 False）
    unk = [("bogus", "read"), ("read", "bogus"), ("bogus", "bogus"), ("", "read"), ("read", ""), ("READ", "read")]
    checks["unknown_fail_closed"] = all(
        ref.check(l, r) is False and mine.matrix_cell(l, r) is False for l, r in unk
    )
    detail["unknown_cases"] = ["%s>=%s" % (l, r) for l, r in unk]

    # 3) required_for 端点 parity（8 契约端点＋前缀匹配）
    ep_ok = all(
        ref.required_for(meth, path) == mine.required_ref(meth, path) == lvl
        for (meth, path), lvl in mine.ENDPOINT_CONTRACT.items()
    )
    prefix_ok = (
        ref.required_for("GET", "/mailbox/250") == mine.required_ref("GET", "/mailbox/250") == "read"
        and ref.required_for("POST", "/dlq/retry/x") == mine.required_ref("POST", "/dlq/retry/x") == "manage"
        and ref.required_for("GET", "/audit/861") == mine.required_ref("GET", "/audit/861") == "audit"
    )
    checks["required_for_endpoint_parity"] = ep_ok and prefix_ok
    detail["endpoint_count"] = len(mine.ENDPOINT_CONTRACT)

    # 4) HIGH_RISK parity（manage/audit 高危即时因子）
    checks["high_risk_parity"] = set(ref.HIGH_RISK) == set(mine.HIGH_RISK) == {"manage", "audit"}

    # 5) audit⊇manage（分离职责设计选择，docstring「审计高于管理」）
    checks["audit_ge_manage"] = ref.check("audit", "manage") is True and mine.matrix_cell("audit", "manage") is True

    # 6) 偏序·自反：check(l,l) 全 True
    checks["partial_order_reflexive"] = all(ref.check(l, l) is True for l in L)

    # 7) 偏序·反对称：check(a,b)∧check(b,a) → a==b
    checks["partial_order_antisymmetric"] = all(
        impl(ref.check(a, b) and ref.check(b, a), a == b) for a in L for b in L
    )

    # 8) 偏序·传递：check(a,b)∧check(b,c) → check(a,c)
    checks["partial_order_transitive"] = all(
        impl(ref.check(a, b) and ref.check(b, c), ref.check(a, c)) for a in L for b in L for c in L
    )

    # 9) K11 finding：未映射端点默认 execute（fail-OPEN-to-execute）——确证行为非修复
    k11 = {}
    for meth, path in [("POST", "/model"), ("GET", "/panel"), ("POST", "/unknown")]:
        k11["%s %s" % (meth, path)] = {
            "ref_required": ref.required_for(meth, path),
            "mine_required": mine.required_ref(meth, path),
            "in_contract": (meth, path) in mine.ENDPOINT_CONTRACT,
        }
    checks["k11_default_execute_confirmed"] = all(
        v["ref_required"] == v["mine_required"] == "execute" and not v["in_contract"]
        for v in k11.values()
    )
    detail["k11_finding"] = k11
    detail["k11_boundary"] = (
        "未映射端点（/model,/panel）required_for 默认 execute（fail-OPEN-to-execute，K11）；"
        "/model 无 auth（ABSENT）。此乃他席 node 接线缺口 CONFIRMED_STATIC，属石敢当＋主权人 GATED，"
        "本参考只确证他席行为与本席独立参考一致，不判他席 pass/fail、不伪造修复、不接线 node。"
    )

    # 10) LEVELS 序 parity
    checks["levels_order_parity"] = tuple(ref.LEVELS) == mine.LEVELS == ("read", "execute", "manage", "audit")

    scored = [v for v in checks.values() if v is not None]
    all_pass = bool(scored) and all(scored)
    evidence = {
        "schema": "perm-matrix-crosscheck-evidence/1",
        "seat": "qoder-882fec9c",
        "status": "SELF_REPORTED_PENDING_CO_RECOGNITION",
        "subsystem": "SS-08",
        "gap_closed": "K10（4×4 权限矩阵==独立参考）",
        "all_pass": all_pass,
        "checks": checks,
        "detail": detail,
        "honest_boundary": (
            "本件是 SS-08/K10 独立参考构件非生产接线。4×4 矩阵从 read<execute<manage<audit 序数独立推导，"
            "交叉核验他席 perm.py 纯函数（只读 import）逐格 parity；未知 level/required fail-CLOSED；"
            "偏序自反/反对称/传递全过。K11（未映射端点默认 execute，fail-OPEN-to-execute）＋/model 无 auth（ABSENT）"
            "属他席 node 接线缺口 CONFIRMED_STATIC，接线属石敢当＋主权人 GATED，本参考只确证行为不伪造修复。"
            "零网络/零凭据/零生产钥；不改他席文件；不启动 :4173；名不自命候共认。"
        ),
        "red_lines": "零网络/零凭据/零生产钥；只读 import 他席 perm.py 纯函数（__main__ 守卫）；不接线 node；不改他席文件；不启动 :4173；名不自命",
    }
    out = os.path.join(HERE, "perm_matrix_evidence.json")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(evidence, f, ensure_ascii=False, indent=2)

    print("=== SS-08/K10 权限四级 4×4 矩阵独立参考交叉核验 ===")
    for k, v in checks.items():
        print("  %-34s %s" % (k, "PASS" if v is True else "FAIL"))
    print("all_pass =", all_pass)
    print("K11 finding: /model,/panel 未映射→默认 execute（fail-OPEN-to-execute）；/model 无 auth ABSENT（他席接线 GATED）")
    print("evidence ->", out)
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(run())