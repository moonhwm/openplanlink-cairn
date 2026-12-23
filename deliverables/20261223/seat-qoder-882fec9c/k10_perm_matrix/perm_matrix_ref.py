#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""perm_matrix_ref.py —— SS-08/K10 权限四级 4×4 矩阵独立参考（本席 qoder-882fec9c）。

定位与红线：
- 纯标准库。独立从「read < execute < manage < audit」序数定义推导 4×4=16 格矩阵
  ＋端点契约＋偏序性质，**非抄他席 perm.py**（交叉核验 runner 只读 import 他席纯函数比对）。
- 零网络零凭据零生产钥；不接线 node（属石敢当＋主权人 GATED）；不改他席文件；名不自命。
- 诚实边界：本件是独立参考构件非生产接线。required_for 未映射端点默认 execute
  （fail-OPEN-to-execute，K11）；/model 无 auth（ABSENT）——此乃他席 node 接线缺口
  （CONFIRMED_STATIC），属石敢当＋主权人 GATED，本参考只确证行为不伪造修复不接线。
- grounded：《认证流程专章》第三章（一）四级权限＋蓝图 SS-08 documented 端点映射。
  性质 SELF_REPORTED_PENDING_CO_RECOGNITION 候责任席采纳共认。
"""

LEVELS = ("read", "execute", "manage", "audit")   # 递进：read < execute < manage < audit
ORD = {l: i for i, l in enumerate(LEVELS)}

# 独立端点契约（四级 + 端点→所需级，依蓝图 SS-08 documented 映射独立编码）
ENDPOINT_CONTRACT = {
    ("GET", "/"): "read",
    ("GET", "/.well-known/agent-card.json"): "read",
    ("GET", "/heartbeat"): "read",
    ("GET", "/mailbox"): "read",          # 信箱读取：只读（需 TOTP 即时因子）
    ("POST", "/"): "execute",             # 消息发送：执行
    ("GET", "/dlq"): "audit",             # 死信查看：审计
    ("POST", "/dlq/retry"): "manage",     # 死信重试：管理（高危）
    ("GET", "/audit"): "audit",           # 审计日志：审计
}

HIGH_RISK = frozenset({"manage", "audit"})   # 高危要求即时因子
DEFAULT_LEVEL = "execute"                    # K11：未映射端点默认执行级（fail-OPEN-to-execute）


def matrix_cell(level, required):
    """独立判级：未知 level/required fail-CLOSED（False）；否则序数 >=。"""
    if level not in ORD or required not in ORD:
        return False
    return ORD[level] >= ORD[required]


def build_matrix():
    """4×4=16 格独立矩阵：(level, required) -> bool。"""
    return {(l, r): matrix_cell(l, r) for l in LEVELS for r in LEVELS}


def required_ref(method, path):
    """独立端点判级：精确或前缀（path==p 或 startswith(p+'/')）匹配；未映射默认 execute。"""
    for (m, p), lvl in ENDPOINT_CONTRACT.items():
        if m == method and (path == p or path.startswith(p + "/")):
            return lvl
    return DEFAULT_LEVEL


def is_high_risk(level):
    return level in HIGH_RISK