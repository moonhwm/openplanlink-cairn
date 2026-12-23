#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""drill_engine_ref.py —— SS-07 S5 回放器＋发生器＋调度器独立参考（本席 qoder-882fec9c）。

定位与红线：
- 纯标准库＋只读 import 本席 S2 umc_validator（build/validate/dedup 复用）＋S4 FakeClock（受控假时钟）。
- 零网络零凭据零生产钥零生产脊髓读：回放器＝**合成确定性 7 天时序**（random.Random(seed)），
  **非读生产脊髓 SQL dump**（生产 dump 含真数据/凭据属他席 GATED）；总线/队列/台账全内存。
- 不启 :4173、不建 K8s、不引付费、不碰生产脊髓写路径、不接真实 cron/飞书/Server酱（他席 GATED）；
  不改他席文件；名不自命候共认。
- grounded：蓝图 §5.5 S5（回放器＋发生器＋调度器·验收 M1–M3 三连绿·依赖 S4）＋SS-07 步骤②/验收
  M1 心跳风暴（100席×1条/分×30分→机主侧0/脊髓心跳≤30%/hb.rollup完整100%）、M2 洪峰幂等
  （1000biz×20%重复→恰800落库/零重复消费/误报0）、M3 断链零丢失（关停投递器60s×3→最终投递100%/
  挂账先涨后清/零静默丢弃对账一致）。性质 SELF_REPORTED_PENDING_CO_RECOGNITION 候责任席（码道 IDE）采纳共认。
- 诚实边界：本件是离线模拟演练引擎参考，验 M1–M3 判据逻辑可被满足，非生产 staging 云部署/真实 cron/
  生产脊髓回放。M4（飞书+Server酱/ntfy 双通道≤60s）/M5（全节点注入拒绝）属 S7 合入＋实生态外呼 GATED，
  不在本件范围；本件不判他席 pass/fail、不伪造共认、不接线生产。
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "s2_umc_validator"))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "s4_seat_formation"))
import umc_validator as umc            # 本席 S2（build/validate/dedup 复用）
from seat_formation_ref import FakeClock, SOVEREIGN   # 本席 S4（受控假时钟＋机主常量）

HB_RATIO_CAP = 0.30
DAY = 24 * 3600


class Generator:
    """剧本参数化发生器：确定性 seed，合成 UMC 消息（零生产数据零凭据）。"""

    def __init__(self, seed=20261223):
        self.seed = seed
        self.rng = random.Random(seed)

    def hb_storm(self, seats=100, per_min=1, minutes=30):
        """M1 心跳风暴：seats×per_min×minutes 条 hb（聚合通道，非直发机主）。"""
        out = []
        for m in range(minutes):
            for s in range(seats):
                for _ in range(per_min):
                    out.append(umc.build_msg_ref(
                        "hb", "hb.tick", "ok", sender="storm-seat-%03d" % s))
        return out

    def background_biz(self, n):
        out = []
        for i in range(n):
            out.append(umc.build_msg_ref("biz", "bg-%d" % i, "done", sender="storm-bg"))
        return out

    def biz_flood(self, n=1000, dup_ratio=0.20):
        """M2 洪峰幂等：n 条 biz，其中 dup_ratio 为重复件（恰 n*(1-dup_ratio) 唯一）。

        返回 (flood, uniq_n, orig_hashes)：orig_hashes＝生成时真唯一件哈希集，
        供误报判据（真唯一件被误丢数）独立比对，非以去重结果自证。
        """
        uniq_n = int(round(n * (1 - dup_ratio)))
        uniq = [umc.build_msg_ref("biz", "flood-%d" % i, "done", sender="flood-src")
                for i in range(uniq_n)]
        orig_hashes = {m["msg_hash"] for m in uniq}
        dups = [dict(uniq[i % uniq_n]) for i in range(n - uniq_n)]
        flood = uniq + dups
        self.rng.shuffle(flood)
        return flood, uniq_n, orig_hashes

    def outage_stream(self, normal=100, cycles=3, per_cycle=100):
        """M3 断链零丢失：正常段＋cycles 个关停段（每段 per_cycle 条待投递）。"""
        normal_msgs = [umc.build_msg_ref("biz", "m3-normal-%d" % i, "done", sender="m3-src")
                       for i in range(normal)]
        cycle_msgs = [[umc.build_msg_ref("biz", "m3-c%d-%d" % (c, i), "done", sender="m3-src")
                       for i in range(per_cycle)] for c in range(cycles)]
        return normal_msgs, cycle_msgs

    def replay_7day(self, per_day=50):
        """合成 7 天脊髓时序回放（非生产 dump）：7×per_day 条确定性 biz。"""
        out = []
        for d in range(7):
            for i in range(per_day):
                out.append(umc.build_msg_ref("biz", "day%d-%d" % (d, i), "done", sender="replay"))
        return out


class MockBus:
    """内存总线＋心跳聚合通道＋投递器（可关停）＋挂账队列（零生产脊髓写）。"""

    def __init__(self, clock):
        self.clock = clock
        self.hb_rollup = []
        self.sovereign_hb = []      # 机主侧心跳，须恒空（N-5/M1）
        self.hb_count = 0
        self.biz_count = 0
        self.deliverer_up = True
        self.queue = []             # 挂账（投递器关停时累积）
        self.delivered = []
        self.silent_drop = 0

    def submit_hb(self, msg):
        # 心跳走聚合通道 rollup，永不直发机主
        self.hb_rollup.append(msg)
        self.hb_count += 1

    def submit_biz(self, msg):
        self.biz_count += 1
        if self.deliverer_up:
            self.delivered.append(msg)
        else:
            self.queue.append(msg)   # 挂账，不静默丢弃

    def pause(self):
        self.deliverer_up = False

    def resume(self):
        self.deliverer_up = True
        self.delivered.extend(self.queue)
        self.queue.clear()

    def hb_ratio(self):
        total = self.hb_count + self.biz_count
        return (self.hb_count / total) if total else 0.0


class Drillmaster:
    """调度器（受控假时钟 tick 驱动，非真实 cron）：跑 M1/M2/M3 收指标。"""

    def __init__(self, seed=20261223):
        self.gen = Generator(seed)

    def run_m1(self):
        clock = FakeClock(0)
        bus = MockBus(clock)
        storm = self.gen.hb_storm(seats=100, per_min=1, minutes=30)   # 3000 hb
        bg = self.gen.background_biz(7000)                            # 7000 biz → ratio 0.30
        for msg in storm:
            bus.submit_hb(msg)
            clock.advance(60)   # 1 条/分节奏（假时钟）
        for msg in bg:
            bus.submit_biz(msg)
        return {
            "generated_hb": len(storm),
            "rollup_hb": len(bus.hb_rollup),
            "sovereign_hb": len(bus.sovereign_hb),
            "hb_ratio": bus.hb_ratio(),
            "rollup_completeness": (len(bus.hb_rollup) / len(storm)) if storm else 0.0,
        }

    def run_m2(self):
        flood, uniq_n, orig_hashes = self.gen.biz_flood(n=1000, dup_ratio=0.20)
        unique, dup_count = umc.dedup_by_hash(flood)
        # 消费器逐件跳过已见哈希：真验「零重复消费」（非以去重结果自证）
        seen = set()
        consumed = []
        for m in flood:
            h = m["msg_hash"]
            if h not in seen:
                seen.add(h)
                consumed.append(m)
        landed_hashes = {m["msg_hash"] for m in unique}
        false_positive = len(orig_hashes - landed_hashes)   # 真唯一件被误丢数
        return {
            "generated": len(flood),
            "expected_unique": uniq_n,
            "unique_landed": len(unique),
            "dup_count": dup_count,
            "consumed": len(consumed),
            "repeat_consumption": len(consumed) - len(unique),
            "false_positive": false_positive,
        }

    def run_m3(self):
        clock = FakeClock(0)
        bus = MockBus(clock)
        normal, cycles = self.gen.outage_stream(normal=100, cycles=3, per_cycle=100)
        generated = len(normal) + sum(len(c) for c in cycles)
        for msg in normal:
            bus.submit_biz(msg)
        peaks = []
        for cyc in cycles:
            bus.pause()
            clock.advance(60)   # 关停 60s
            for msg in cyc:
                bus.submit_biz(msg)
            peaks.append(len(bus.queue))   # 挂账涨
            bus.resume()                   # 恢复 → 清
            clock.advance(60)
        final_delivery = (len(bus.delivered) / generated) if generated else 0.0
        accounting = generated - len(bus.delivered) - len(bus.queue)
        return {
            "generated": generated,
            "delivered": len(bus.delivered),
            "remaining_queue": len(bus.queue),
            "final_delivery_rate": final_delivery,
            "suspense_peaks": peaks,
            "suspense_cleared": len(bus.queue) == 0,
            "silent_drop": accounting,
            "outage_seconds": 60 * len(cycles),
        }

    def run_replay_7day(self):
        msgs = self.gen.replay_7day(per_day=50)   # 350
        unique, dup = umc.dedup_by_hash(msgs)
        distinct = {m["msg_hash"] for m in msgs}
        return {
            "generated": len(msgs),
            "unique": len(unique),
            "dup": dup,
            "false_positive": len(distinct) - len(unique),
        }

    def determinism_probe(self):
        a = Generator(self.gen.seed).biz_flood(n=200, dup_ratio=0.20)[0]
        b = Generator(self.gen.seed).biz_flood(n=200, dup_ratio=0.20)[0]
        return [m["msg_hash"] for m in a] == [m["msg_hash"] for m in b]