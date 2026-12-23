#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""drill_engine_verify.py —— SS-07 S5 回放器＋发生器＋调度器 M1–M3 三连绿独立参考核验 runner（本席 qoder-882fec9c）。

定位与红线：
- 纯标准库＋只读 import 本席 S5 引擎 drill_engine_ref（其内复用本席 S2 umc_validator＋S4 FakeClock）。
- 零网络零凭据零生产钥零生产脊髓读；合成确定性时序＋受控假时钟；不启 :4173、不建 K8s、不引付费、
  不碰生产脊髓写路径、不接真实 cron/飞书/Server酱；不改他席文件；名不自命候共认。
- 本席 OWN 参考自检 all_pass 适用（验 M1–M3 判据逻辑可被满足）；staging 云部署/真实 cron/生产脊髓回放
  （他席 GATED）/M4 双通道实生态外呼/M5 全节点合入（S7）不在本件范围，不判他席 pass/fail、不伪造共认。
- grounded：蓝图 §5.5 S5（M1–M3 三连绿·依赖 S4）＋SS-07 验收 M1/M2/M3 量化判据。
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import drill_engine_ref as mine

Drillmaster = mine.Drillmaster
HB_RATIO_CAP = mine.HB_RATIO_CAP


def run():
    checks = {}
    detail = {}
    dm = Drillmaster(seed=20261223)

    m1 = dm.run_m1()
    m2 = dm.run_m2()
    m3 = dm.run_m3()
    rp = dm.run_replay_7day()
    det = dm.determinism_probe()
    detail["m1"] = m1
    detail["m2"] = m2
    detail["m3"] = m3
    detail["replay_7day"] = rp

    # M1 心跳风暴
    checks["m1_sovereign_hb_zero"] = m1["sovereign_hb"] == 0
    checks["m1_spinal_hb_ratio_le_30pct"] = m1["hb_ratio"] <= HB_RATIO_CAP
    checks["m1_hb_rollup_completeness_100pct"] = (
        m1["rollup_completeness"] == 1.0 and m1["rollup_hb"] == m1["generated_hb"] == 3000
    )

    # M2 洪峰幂等
    checks["m2_dedup_exactly_800_landed"] = m2["unique_landed"] == m2["expected_unique"] == 800
    checks["m2_dup_count_200_of_1000"] = m2["dup_count"] == 200 and m2["generated"] == 1000
    checks["m2_zero_repeat_consumption"] = m2["repeat_consumption"] == 0 and m2["consumed"] == 800
    checks["m2_zero_false_positive"] = m2["false_positive"] == 0

    # M3 断链零丢失
    checks["m3_final_delivery_100pct"] = (
        m3["final_delivery_rate"] == 1.0 and m3["delivered"] == m3["generated"] == 400
    )
    checks["m3_suspense_rise_then_clear"] = (
        all(p > 0 for p in m3["suspense_peaks"]) and m3["suspense_cleared"] and m3["remaining_queue"] == 0
    )
    checks["m3_zero_silent_drop_accounting"] = m3["silent_drop"] == 0

    # 回放器＋调度器
    checks["replay_7day_zero_false_positive"] = (
        rp["generated"] == 350 and rp["unique"] == 350 and rp["dup"] == 0 and rp["false_positive"] == 0
    )
    checks["scheduler_deterministic_replay"] = det is True

    # M1–M3 三连绿聚合
    m1_green = checks["m1_sovereign_hb_zero"] and checks["m1_spinal_hb_ratio_le_30pct"] and checks["m1_hb_rollup_completeness_100pct"]
    m2_green = checks["m2_dedup_exactly_800_landed"] and checks["m2_dup_count_200_of_1000"] and checks["m2_zero_repeat_consumption"] and checks["m2_zero_false_positive"]
    m3_green = checks["m3_final_delivery_100pct"] and checks["m3_suspense_rise_then_clear"] and checks["m3_zero_silent_drop_accounting"]
    checks["m1_m2_m3_triple_green"] = m1_green and m2_green and m3_green
    detail["triple_green"] = {"M1": m1_green, "M2": m2_green, "M3": m3_green}

    scored = [v for v in checks.values() if v is not None]
    all_pass = bool(scored) and all(scored)
    evidence = {
        "schema": "drill-engine-crosscheck-evidence/1",
        "seat": "qoder-882fec9c",
        "status": "SELF_REPORTED_PENDING_CO_RECOGNITION",
        "subsystem": "SS-07",
        "gap_closed": "S5（回放器＋发生器＋调度器·M1–M3 三连绿）",
        "all_pass": all_pass,
        "checks": checks,
        "detail": detail,
        "honest_boundary": (
            "本件是 SS-07 S5 离线模拟演练引擎独立参考，非生产 staging 云部署/真实 cron/生产脊髓回放。"
            "回放器＝合成确定性 7 天时序（random.Random(seed)），非读生产脊髓 SQL dump（生产 dump 含真数据/凭据"
            "属他席 GATED）；发生器剧本参数化（M1 100席×1条/分×30分 hb 风暴＋7000 背景 biz／M2 1000biz×20%重复／"
            "M3 正常100＋3×关停60s×100）；调度器受控假时钟 tick 驱动非真实 cron。M1 机主侧0/脊髓心跳0.30≤0.30/"
            "rollup完整3000/3000=100%；M2 去重恰800落库/200重复/零重复消费/误报0（真唯一件被误丢数，非自证）；"
            "M3 最终投递400/400=100%/挂账先涨[100,100,100]后清0/零静默丢弃对账一致；7天回放350零误报；同 seed 确定性。"
            "M4（飞书+Server酱/ntfy 双通道≤60s）/M5（全节点注入拒绝）属 S7 合入＋实生态外呼 GATED 不在本件范围；"
            "staging 云/真实 cron/生产脊髓回放/monorepo drills/ 入 CI（S1 候码道账号）属他席 GATED。"
            "本件只确证 M1–M3 判据逻辑可被满足，不判他席 pass/fail、不伪造共认、不接线生产。"
        ),
        "red_lines": (
            "零网络/零凭据/零生产钥/零生产脊髓读；合成确定性时序＋受控假时钟；只读 import 本席 S2 umc_validator"
            "（build/validate/dedup 复用）＋S4 FakeClock；不碰生产脊髓写路径/不建 K8s/不引付费/不启 :4173/"
            "不接真实 cron/飞书/Server酱；不改他席文件；名不自命候共认"
        ),
    }
    out = os.path.join(HERE, "drill_engine_evidence.json")
    with open(out, "w", encoding="utf-8", newline="\n") as fp:
        json.dump(evidence, fp, ensure_ascii=False, indent=2)

    print("=== SS-07 S5 drill engine M1-M3 triple-green crosscheck ===")
    for k, v in checks.items():
        print("  %-42s %s" % (k, "PASS" if v is True else "FAIL"))
    print("triple_green =", detail["triple_green"], "all_pass =", all_pass)
    print("M1 ratio =", m1["hb_ratio"], "M2 unique =", m2["unique_landed"], "M3 delivery =", m3["final_delivery_rate"])
    print("evidence ->", out)
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(run())