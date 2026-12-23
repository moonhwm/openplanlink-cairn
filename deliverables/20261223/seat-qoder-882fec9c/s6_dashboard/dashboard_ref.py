#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""dashboard_ref.py —— SS-07 S6（亦 T-06）看板四指标＋每周一页纸生成器独立参考（本席 qoder-882fec9c）。

定位与红线：
- 纯标准库＋只读 import 本席 S5 drill_engine_ref（M1–M3 指标）＋S4 seat_formation_ref（编队/参演率）。
- 零网络零凭据零生产钥零生产脊髓读：四指标全从离线模拟产出（S5 演练＋S4 编队＋受控假时钟计时投递）算得；
  一页纸＝本地 Markdown 产物，非在线看板/真实 cron/飞书触发（他席 GATED）。
- 不启 :4173、不建 K8s、不引付费、不碰生产脊髓写路径、不接真实 cron/飞书/Server酱；不改他席文件；名不自命候共认。
- grounded：蓝图 §5.5 S6（看板四指标＋每周一页纸生成器·验收「一页纸自动产出含四指标」·依赖 S5）＋
  SS-07 步骤④（心跳占比/投递时延/挂账深度/参演率）＋十卡 T-06 每周一页纸生成器。
- 诚实边界：本件验「一页纸自动产出含四指标」判据逻辑可被满足，非生产看板部署/真实 cron 周报/飞书「演练一遍 M3」
  触发（出门演示 L248 属他席 GATED 实生态）。四指标值来自合成确定性演练，非生产脊髓遥测；不判他席 pass/fail、
  不伪造共认、不接线生产。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
for _sib in ("s2_umc_validator", "s4_seat_formation", "s5_drill_engine"):
    sys.path.insert(0, os.path.join(BASE, _sib))
import drill_engine_ref as drill   # 本席 S5（M1–M3 指标＋Generator）
from seat_formation_ref import Formation, FakeClock, Vault, ROSTER, WEEK   # 本席 S4（编队/参演）

HB_RATIO_CAP = drill.HB_RATIO_CAP
METRIC_LABELS = ("心跳占比", "投递时延", "挂账深度", "参演率")


class TimedBus:
    """受控假时钟投递器：记录 submit→deliver 时延（S6 投递时延指标，零生产脊髓写）。

    正常段即时投递（时延 0）；关停段挂账，恢复时按 now-submit_time 计真实等待时延。
    """

    def __init__(self, clock):
        self.clock = clock
        self.up = True
        self.pending = []      # (msg, submit_time)
        self.latencies = []
        self.delivered = 0

    def submit(self, msg):
        t = self.clock.now()
        if self.up:
            self.latencies.append(self.clock.now() - t)
            self.delivered += 1
        else:
            self.pending.append((msg, t))

    def pause(self):
        self.up = False

    def resume(self):
        self.up = True
        now = self.clock.now()
        for _msg, t in self.pending:
            self.latencies.append(now - t)
            self.delivered += 1
        self.pending.clear()

    def max_latency(self):
        return max(self.latencies) if self.latencies else 0.0

    def mean_latency(self):
        return (sum(self.latencies) / len(self.latencies)) if self.latencies else 0.0


class Dashboard:
    """看板四指标采集器：从 S5 演练＋S4 编队＋计时投递算四指标（全离线模拟）。"""

    def __init__(self, seed=20261223):
        self.seed = seed

    def collect(self):
        dm = drill.Drillmaster(seed=self.seed)
        m1 = dm.run_m1()
        m2 = dm.run_m2()
        m3 = dm.run_m3()

        # 参演率（S4 编队 10 席本周参演，N-3）
        clock = FakeClock(0)
        fr = Formation(clock, Vault()).build()
        week = WEEK
        for seat in fr.seats.values():
            seat.participate(week)
        active = [k for k, s in fr.seats.items() if week in s.drill_weeks and not s.dormant]
        participation_rate = len(active) / len(fr.seats) if fr.seats else 0.0
        roster = [
            {"seat": k, "capability": cap, "participated": week in fr.seats[k].drill_weeks}
            for k, cap in ROSTER
        ]

        # 投递时延（受控假时钟计时投递：正常100＋3×关停60s×100，复用 S5 Generator）
        tclock = FakeClock(0)
        tbus = TimedBus(tclock)
        gen = drill.Generator(self.seed)
        normal, cycles = gen.outage_stream(normal=100, cycles=3, per_cycle=100)
        for msg in normal:
            tbus.submit(msg)
        for cyc in cycles:
            tbus.pause()
            for msg in cyc:
                tbus.submit(msg)
            tclock.advance(60)   # 关停 60s
            tbus.resume()
            tclock.advance(60)

        metrics = {
            "hb_ratio": m1["hb_ratio"],
            "hb_ratio_cap": HB_RATIO_CAP,
            "delivery_latency_max_s": tbus.max_latency(),
            "delivery_latency_mean_s": tbus.mean_latency(),
            "suspense_depth_peak": max(m3["suspense_peaks"]) if m3["suspense_peaks"] else 0,
            "suspense_depth_final": m3["remaining_queue"],
            "participation_rate": participation_rate,
            "participating_seats": len(active),
            "roster_size": len(fr.seats),
        }
        triple_green = (
            m1["sovereign_hb"] == 0 and m1["hb_ratio"] <= HB_RATIO_CAP and m1["rollup_completeness"] == 1.0
            and m2["unique_landed"] == m2["expected_unique"] == 800 and m2["repeat_consumption"] == 0 and m2["false_positive"] == 0
            and m3["final_delivery_rate"] == 1.0 and m3["suspense_cleared"] and m3["silent_drop"] == 0
        )
        drill_summary = {"M1": m1, "M2": m2, "M3": m3, "triple_green": triple_green}
        return metrics, roster, drill_summary


def render_one_pager(metrics, roster, drill_summary, week_label="2026-W52"):
    """每周一页纸生成器（T-06）：自动产出含四指标＋参演清单＋三连绿摘要的 Markdown。"""
    g = "绿" if drill_summary["triple_green"] else "红"
    lines = [
        "# A2A 每周一页纸 · %s" % week_label,
        "",
        "## 看板四指标",
        "",
        "| 指标 | 值 | 判据 |",
        "|---|---|---|",
        "| 心跳占比 | %.0f%% | ≤%.0f%%（N-2） |" % (metrics["hb_ratio"] * 100, metrics["hb_ratio_cap"] * 100),
        "| 投递时延 | max %.0fs / mean %.1fs | 关停 60s 内挂账恢复投递 |" % (metrics["delivery_latency_max_s"], metrics["delivery_latency_mean_s"]),
        "| 挂账深度 | peak %d → final %d | 先涨后清·零静默丢弃（M3） |" % (metrics["suspense_depth_peak"], metrics["suspense_depth_final"]),
        "| 参演率 | %.0f%%（%d/%d 席） | 每周≥1 幕（N-3） |" % (metrics["participation_rate"] * 100, metrics["participating_seats"], metrics["roster_size"]),
        "",
        "## 参演清单",
        "",
    ]
    for r in roster:
        lines.append("- %s · %s · %s" % (r["seat"], r["capability"], "参演" if r["participated"] else "未演"))
    lines += [
        "",
        "## 五幕演练摘要",
        "",
        "- M1–M3 三连绿：%s（M1 心跳风暴／M2 洪峰幂等／M3 断链零丢失）" % g,
        "- M2 去重恰 %d 落库／%d 重复／误报 %d" % (drill_summary["M2"]["unique_landed"], drill_summary["M2"]["dup_count"], drill_summary["M2"]["false_positive"]),
        "- M3 最终投递 %.0f%%／挂账先涨后清／零静默丢弃" % (drill_summary["M3"]["final_delivery_rate"] * 100),
        "",
        "## 诚实边界",
        "",
        "离线模拟产出（S5 合成确定性演练＋S4 编队＋受控假时钟），非生产看板/真实 cron 周报/飞书触发。",
        "四指标值来自合成演练非生产脊髓遥测；M4/M5＋飞书「演练一遍 M3」出门演示属 S7 合入＋实生态 GATED。",
        "本件只确证「一页纸自动产出含四指标」判据逻辑可被满足，不判他席 pass/fail、不伪造共认、不接线生产。",
        "",
    ]
    return "\n".join(lines)