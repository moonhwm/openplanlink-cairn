#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""dashboard_verify.py —— SS-07 S6（亦 T-06）看板四指标＋每周一页纸生成器独立参考核验 runner（本席 qoder-882fec9c）。

定位与红线：
- 纯标准库＋只读 import 本席 S6 dashboard_ref（其内复用本席 S5 drill_engine_ref＋S4 seat_formation_ref）。
- 零网络零凭据零生产钥零生产脊髓读；四指标全从离线模拟产出算得；一页纸＝本地 Markdown 产物。
- 本席 OWN 参考自检 all_pass 适用（验「一页纸自动产出含四指标」判据逻辑可被满足）；在线看板部署/真实 cron
  周报/飞书触发（他席 GATED）不在本件范围，不判他席 pass/fail、不伪造共认。
- grounded：蓝图 §5.5 S6（验收「一页纸自动产出含四指标」·依赖 S5）＋SS-07 步骤④四指标＋T-06。
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dashboard_ref as mine

Dashboard = mine.Dashboard
render_one_pager = mine.render_one_pager
METRIC_LABELS = mine.METRIC_LABELS
HB_RATIO_CAP = mine.HB_RATIO_CAP
ROSTER = mine.ROSTER


def run():
    checks = {}
    detail = {}
    dash = Dashboard(seed=20261223)
    metrics, roster, drill_summary = dash.collect()
    detail["metrics"] = metrics
    detail["roster"] = roster
    detail["drill_summary"] = drill_summary

    # 自动产出一页纸（本地 Markdown 产物）→ 读回核验
    pager = render_one_pager(metrics, roster, drill_summary)
    pager_path = os.path.join(HERE, "dashboard_one_pager.md")
    with open(pager_path, "w", encoding="utf-8", newline="\n") as fp:
        fp.write(pager)
    with open(pager_path, "r", encoding="utf-8") as fp:
        readback = fp.read()
    detail["one_pager_path"] = os.path.basename(pager_path)
    detail["one_pager_bytes"] = len(readback.encode("utf-8"))

    checks["one_pager_auto_produced"] = len(readback) > 0 and readback == pager
    checks["one_pager_contains_four_metrics"] = all(lbl in readback for lbl in METRIC_LABELS)
    checks["hb_ratio_le_30pct"] = metrics["hb_ratio"] <= HB_RATIO_CAP
    checks["delivery_latency_measured"] = (
        metrics["delivery_latency_max_s"] == 60 and metrics["delivery_latency_mean_s"] > 0
    )
    checks["suspense_depth_rise_then_clear"] = (
        metrics["suspense_depth_peak"] > 0 and metrics["suspense_depth_final"] == 0
    )
    checks["participation_rate_100pct"] = (
        metrics["participation_rate"] == 1.0
        and metrics["participating_seats"] == metrics["roster_size"] == 10
    )
    checks["roster_complete_10_all_participated"] = (
        len(roster) == 10 and all(r["participated"] for r in roster)
    )
    checks["one_pager_contains_participation_roster"] = (
        "参演清单" in readback and all(r["seat"] in readback for r in roster)
    )
    checks["drill_m1_m2_m3_triple_green"] = drill_summary["triple_green"] is True
    checks["one_pager_honest_boundary_present"] = (
        "诚实边界" in readback and "离线模拟" in readback and "GATED" in readback
    )

    scored = [v for v in checks.values() if v is not None]
    all_pass = bool(scored) and all(scored)
    evidence = {
        "schema": "dashboard-onepager-crosscheck-evidence/1",
        "seat": "qoder-882fec9c",
        "status": "SELF_REPORTED_PENDING_CO_RECOGNITION",
        "subsystem": "SS-07（S6 亦 T-06）",
        "gap_closed": "S6（看板四指标＋每周一页纸生成器）",
        "all_pass": all_pass,
        "checks": checks,
        "detail": detail,
        "honest_boundary": (
            "本件是 SS-07 S6（亦十卡 T-06）离线看板四指标＋每周一页纸生成器独立参考，非生产在线看板部署/"
            "真实 cron 周报/飞书触发。四指标全从离线模拟产出算得：心跳占比＝S5 M1 hb_ratio 0.30≤0.30；"
            "投递时延＝受控假时钟 TimedBus 量 normal100＋3×关停60s×100 之 submit→deliver（max 60s/mean 45s）；"
            "挂账深度＝S5 M3 峰值100→终0（先涨后清）；参演率＝S4 编队10席本周参演10/10=100%。"
            "一页纸自动产出本地 Markdown（含四指标表＋参演清单10席＋M1–M3三连绿摘要＋诚实边界），读回核验一致。"
            "四指标值来自合成确定性演练非生产脊髓遥测；出门演示「机主飞书演练一遍 M3→2分钟内一页纸四指标＋参演清单」"
            "（蓝图 L248）属飞书实生态＋S7 合入 GATED 不在本件范围；在线看板/真实 cron 周报/生产脊髓遥测属他席 GATED。"
            "本件只确证「一页纸自动产出含四指标」判据逻辑可被满足，不判他席 pass/fail、不伪造共认、不接线生产。"
        ),
        "red_lines": (
            "零网络/零凭据/零生产钥/零生产脊髓读；四指标全离线模拟产出＋受控假时钟；只读 import 本席 S5 "
            "drill_engine_ref（M1–M3＋Generator）＋S4 seat_formation_ref（编队/参演）；不碰生产脊髓写路径/"
            "不建 K8s/不引付费/不启 :4173/不接真实 cron/飞书/Server酱；不改他席文件；名不自命候共认"
        ),
    }
    out = os.path.join(HERE, "dashboard_evidence.json")
    with open(out, "w", encoding="utf-8", newline="\n") as fp:
        json.dump(evidence, fp, ensure_ascii=False, indent=2)

    print("=== SS-07 S6 dashboard four-metric + weekly one-pager crosscheck ===")
    for k, v in checks.items():
        print("  %-42s %s" % (k, "PASS" if v is True else "FAIL"))
    print("all_pass =", all_pass)
    print("four metrics =", {k: metrics[k] for k in ("hb_ratio", "delivery_latency_max_s", "suspense_depth_peak", "suspense_depth_final", "participation_rate")})
    print("one_pager ->", pager_path, "(%d bytes)" % detail["one_pager_bytes"])
    print("evidence ->", out)
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(run())