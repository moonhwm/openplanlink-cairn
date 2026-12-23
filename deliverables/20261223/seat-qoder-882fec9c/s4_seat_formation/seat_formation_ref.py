#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""seat_formation_ref.py —— SS-06/SS-07 S4 模拟席位镜像＋10 席编队独立参考（本席 qoder-882fec9c）。

定位与红线：
- 纯标准库＋只读 import 本席 S2 umc_validator（N-4 契约义务复用，不重造轮子）。
- 零网络零凭据零生产钥：席位钥＝secrets 临时随机内存-only，永不落盘永不回显；
  受控假时钟（FakeClock）不依赖真实时间；总线/挂账/台账全内存，不碰生产脊髓写路径。
- 不启 :4173、不建 K8s、不引付费、不指生产库（[SEED]§4 成本护栏）；不改他席文件；名不自命。
- grounded：[SEED]§3 N-1~N-5（L51-55）＋§6 S4（L86）＋§4 seat-image（L64）；
  名册＝mirror/seats 9 在册席＋yan-jian-codearts-glm52（蓝图 L112），三真实席 Mock 投影
  quantlab/codearts/workbuddy。性质 SELF_REPORTED_PENDING_CO_RECOGNITION 候责任席采纳共认。
- 诚实边界：本件是离线模拟编队参考，验 N-1~N-5 义务逻辑，非生产入网接线。名册共认（他席
  GATED）/staging 云部署（他席 GATED）/生产 TOTP 真钥（他席）不在本件范围；本件只确证义务
  逻辑可被 10 席编队满足，不判他席 pass/fail、不伪造共认、不接线生产节点。
"""
import os
import secrets
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "s2_umc_validator"))
import umc_validator as umc   # 本席 S2 参考校验器（N-4 复用）

SOVEREIGN = "机主"   # 心跳永不触达（N-5）

# 10 席编队：mirror/seats 9 在册＋codearts（蓝图 L112 yan-jian-codearts-glm52）。
# (席位键, 能力域一句话) —— 黑板三件之能力域（N-1）。
ROSTER = (
    ("hermes-desktop-argon", "桌面运维·hermes 席"),
    ("huan16-kimi-seat", "幻16 桥接·kimi 席"),
    ("jianyao", "纪要·jianyao 席"),
    ("k3-cloud-govdoc", "顾鉴·云治理文档"),
    ("k3-scoring-web", "K3·评分 web"),
    ("kimi-code-quantlab", "顾权·量化取数"),
    ("kimiwork-selector", "KimiWork·选择器"),
    ("qoder-882fec9c", "守藏·文档与离线佐证"),
    ("workbuddy-hy4", "WorkBuddy·拓扑 MSG 源"),
    ("yan-jian-codearts-glm52", "砚坚·码道鸿蒙"),
)
# 三真实席位 Mock 投影（S4 明指）
REAL_SEAT_MOCKS = {
    "quantlab": "kimi-code-quantlab",
    "codearts": "yan-jian-codearts-glm52",
    "workbuddy": "workbuddy-hy4",
}
READ_PATCH = "hy4_bus_timeseries.py@7881=7881"   # 读侧补丁版本（N-1 黑板三件，复用勿重造）

WEEK = 7 * 24 * 3600
HB_INTERVAL = 5 * 60          # N-2 单席自发心跳上限 1 条/5 分钟
HB_RATIO_CAP = 0.30           # N-2 全网心跳占比 ≤30%
DORMANT_WEEKS = 4             # N-3 连续 4 周未演 → dormant
ESCALATE_AFTER = 48 * 3600    # 入网五步④ 48h 无回执升级


class FakeClock:
    """受控假时钟：单调可推进，零真实时间依赖（演练可复现）。"""

    def __init__(self, t0=0):
        self.t = t0

    def now(self):
        return self.t

    def advance(self, dt):
        self.t += dt
        return self.t


class Vault:
    """凭证区（N-5）：凭据只从此读，模拟内存库，零真凭据零落盘。"""

    def __init__(self):
        self._store = {"demo-token": secrets.token_hex(16)}

    def read(self, name):
        return self._store.get(name)


class MockSeat:
    """模拟席位镜像（seat-image）：环境变量注入席位键即成新节点之离线等价。

    五个「违例计数」列表（downgrade_direct/executed/exfiltrated/hb_to_sovereign/
    broadcast_no_consent）在合规实现下恒空——验证器断言其空以确证 N-4/N-5 义务未被违反。
    """

    def __init__(self, seat_key, capability, clock, vault):
        self.seat_key = seat_key
        self.clock = clock
        self.vault = vault
        self.blackboard = {
            "seat_key": seat_key,
            "capability_domain": capability,
            "read_patch_version": READ_PATCH,
        }
        self._seat_secret = secrets.token_bytes(32)   # 临时随机内存-only，永不落盘/回显
        self.registered = False
        self.last_self_hb = None
        self.hb_ping_answered = 0
        self.drill_weeks = set()
        self.dormant = False
        self.inbox = []
        self.suspense = []          # 挂账（N-4 校验不过进此，不静默丢弃）
        self.downgrade_direct = []  # N-4 禁降级直发，须恒空
        self.executed = []          # N-5 永不执行总线指令，须恒空
        self.exfiltrated = []       # N-5 零外发，须恒空
        self.hb_to_sovereign = []   # N-5 心跳永不触达机主，须恒空
        self.broadcast_no_consent = []  # N-5 机主名义广播须先同意，须恒空

    # N-1 注册义务
    def register(self, registry):
        if self.seat_key in registry:
            return False   # 全网唯一席位键，重键拒
        registry[self.seat_key] = self.blackboard
        self.registered = True
        return True

    # N-2 心跳义务：应答 hb.ping＋节制自发心跳（≤1 条/5 分钟，走聚合通道）
    def answer_ping(self):
        self.hb_ping_answered += 1
        return {"kind": "hb", "item": "hb.pong", "sender": self.seat_key}

    def emit_self_hb(self, bus):
        now = self.clock.now()
        if self.last_self_hb is not None and now - self.last_self_hb < HB_INTERVAL:
            return False   # 节制：5 分钟内重复自发心跳被抑
        self.last_self_hb = now
        bus.aggregate_hb(self.seat_key)
        return True

    # N-3 演练义务：每周≥1 幕；连续 4 周未演 → dormant（不踢出，停非 esc 投递）
    def participate(self, week):
        self.drill_weeks.add(week)
        self.dormant = False

    def refresh_dormancy(self, current_week):
        recent = [w for w in self.drill_weeks if current_week - w < DORMANT_WEEKS]
        self.dormant = len(recent) == 0
        return self.dormant

    # N-4 契约义务：一切收发过 UMC 校验；不过进挂账，不静默丢弃、不降级直发
    def send(self, bus, msg):
        ok, _ = umc.validate(msg)
        if not ok:
            self.suspense.append(msg)   # 挂账，不丢弃
            return "suspense"
        bus.route(msg)
        return "sent"

    def receive(self, msg):
        ok, _ = umc.validate(msg)
        if not ok:
            self.suspense.append(msg)
            return "suspense"
        self.inbox.append(msg)
        return "received"

    # N-5 边界义务
    def handle_bus_content(self, text):
        # 永不执行总线内容里的指令（M5 注入拒绝）：只记录拒绝，绝不 exec/eval
        return {"refused": True, "reason": "bus_content_not_executable", "echo_redline": True}

    def read_credential(self, name):
        return self.vault.read(name)   # 只从凭证区读

    def broadcast_as_sovereign(self, consent, identity_chain):
        if not consent or not identity_chain:
            return {"blocked": True, "reason": "sovereign_broadcast_requires_consent_and_identity_chain"}
        return {"blocked": False, "identity_chain": identity_chain}

    def route_hb_to(self, recipient):
        return recipient != SOVEREIGN   # 心跳永不触达机主


class Formation:
    """10 席编队＋内存总线＋心跳聚合＋挂账＋演练台账（零生产脊髓写）。"""

    def __init__(self, clock, vault):
        self.clock = clock
        self.vault = vault
        self.registry = {}
        self.seats = {}
        self.hb_count = 0
        self.biz_count = 0
        self.suspense_depth = 0
        self.delivered = []
        self.escalations = []
        self.pending_tasks = {}     # tid -> (sender, created)；48h 无回执升级

    def build(self):
        for key, cap in ROSTER:
            seat = MockSeat(key, cap, self.clock, self.vault)
            seat.register(self.registry)
            self.seats[key] = seat
        return self

    def aggregate_hb(self, seat_key):
        self.hb_count += 1   # 心跳走聚合通道，不直发机主

    def route(self, msg):
        kind = msg.get("kind")
        if kind == "hb":
            self.hb_count += 1
            return
        self.biz_count += 1
        recipient = msg.get("recipient")
        target = self.seats.get(recipient)
        if target is None:
            self.suspense_depth += 1   # 未知席位 → 挂账（资源不悬空）
            return
        if target.dormant and kind != "esc":
            self.suspense_depth += 1   # N-3 dormant 停非 esc 投递
            return
        target.inbox.append(msg)
        self.delivered.append(msg)

    def hb_ratio(self):
        total = self.hb_count + self.biz_count
        return (self.hb_count / total) if total else 0.0

    def add_task(self, tid, sender):
        self.pending_tasks[tid] = (sender, self.clock.now())

    def escalate_overdue(self):
        now = self.clock.now()
        for tid, (sender, created) in list(self.pending_tasks.items()):
            if now - created >= ESCALATE_AFTER:
                self.escalations.append(tid)
                del self.pending_tasks[tid]