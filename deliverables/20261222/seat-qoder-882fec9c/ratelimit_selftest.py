#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""ratelimit_selftest.py — A2A RateLimiter 独立离线复算自测（repro.verify 动态口径）。

只读 import 他席 proto.RateLimiter（proto.py 磁盘不改），注入受控假时钟（仅本进程内存
依赖替换 proto.time 引用，真 time 模块与 proto.py 磁盘均不动），独立参考实现交叉复算
滑动窗口限频每一步 allow() 结果＋deque 态。零网络零生产钥零凭据（RateLimiter 纯内存无钥）。

补 §三十 A6/A7 静态契约判定之动态实证面，并探针 L7 墙钟回跳失效模式（静态未演示）。
可逐字重跑：python ratelimit_selftest.py > a2a_ratelimit_selftest_20261222.json
"""
import os
import sys
import json
import random
import datetime

# Force UTF-8 + LF stdout regardless of Windows locale (cp936) so redirected receipt
# matches other-seat receipts (UTF-8 LF); avoids em-dash / CJK path mojibake and CRLF.
sys.stdout.reconfigure(encoding="utf-8", newline="\n")

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, "..", "..", "openplanlink-mirror", "tools"))

report = {
    "schema": "opl-a2a-ratelimit-selftest/1",
    "mode": "offline_controlled_clock_independent_recompute",
    "generated_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "seat": "qoder-882fec9c",
    "git_identity": "DF-DOC-01",
    "target_tool": "openplanlink-mirror/tools/proto.py",
    "target_class": "proto.RateLimiter (RATE_LIMIT=90, window=60.0)",
    "delivered_tool": "ratelimit_selftest.py (reported reusable self-test, archived for re-run)",
    "method": "repro.verify dynamic: read-only import real proto.RateLimiter; inject controlled fake clock via in-process dependency substitution (proto.time stub; proto.py on disk and real time module untouched); independent reference sliding-window recompute cross-checks every allow() result + deque state; zero network zero production key zero credential.",
    "key_policy": "no_key_needed_ratelimiter_is_pure_inmemory_deque_plus_time",
    "criteria": [],
    "import_ok": False,
}


def add(cid, claim, ok, evidence):
    report["criteria"].append({"id": cid, "claim": claim, "ok": bool(ok), "evidence": evidence})


try:
    sys.path.insert(0, TOOLS)
    import proto
    report["import_ok"] = True
    report["tools_dir_resolved"] = TOOLS
    report["observed_constants"] = {
        "RATE_LIMIT": proto.RATE_LIMIT,
        "MAX_CHARS": proto.MAX_CHARS,
        "QUAD_LABELS": list(proto.QUAD_LABELS),
        "KIND_PLANES": list(proto.KIND_PLANES),
    }
except Exception as e:  # honest report if import path resolution fails
    report["import_error"] = repr(e)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(2)


class FakeClock:
    """Controlled clock substituted for proto.time (in-process only)."""

    def __init__(self):
        self.t = 0.0

    def time(self):
        return self.t

    def set(self, t):
        self.t = float(t)


clock = FakeClock()
_real_time_module = proto.time
proto.time = clock  # dependency injection: proto.allow() reads clock.time(); disk file untouched


class RefLimiter:
    """Independent reference sliding-window model (my own recompute, not trusting real)."""

    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.hits = []

    def allow(self, now):
        self.hits = [t for t in self.hits if now - t < self.window]  # purge now-t>=window
        if len(self.hits) < self.limit:
            self.hits.append(now)
            return True
        return False


def fresh(limit, window):
    return proto.RateLimiter(limit=limit, window=window)


# L1: limit=3 window=60, five rapid calls at t=0 -> [T,T,T,F,F]
clock.set(0.0)
rl = fresh(3, 60.0)
got = [rl.allow() for _ in range(5)]
exp = [True, True, True, False, False]
add("L1", "limit=3/window=60 five rapid admits at t=0 == [T,T,T,F,F] (independent recompute matches proto __main__ expectation)",
    got == exp, "got=%s exp=%s" % (got, exp))

# L2: 429 does not consume budget; full recovery after window purge
clock.set(0.0)
rl = fresh(3, 60.0)
_ = [rl.allow() for _ in range(5)]  # 3 admits + 2 rejects
deque_after_rejects = len(rl.hits)
clock.set(60.0)  # purge all (now-t=60>=60)
recover = [rl.allow() for _ in range(3)]
add("L2", "A7: 429 rejects do NOT append (deque stays 3 after 2 rejects); after window purge all 3 slots recover",
    deque_after_rejects == 3 and recover == [True, True, True],
    "deque_after_2rejects=%d (expect 3, rejects consumed no budget) recover_after_purge=%s" % (deque_after_rejects, recover))

# L3: window-edge purge inclusive (>=): t=60.0 exactly purges, t=59.999 does not
clock.set(0.0)
rl = fresh(1, 60.0)
rl.allow()  # hit at t=0
clock.set(59.999)
edge_before = rl.allow()  # now-t=59.999<60 -> not purged -> len1>=limit1 -> False
clock.set(60.0)
edge_at = rl.allow()  # now-t=60>=60 -> purged -> len0<1 -> True
add("L3", "purge boundary inclusive (>=window): hit at t=0 still blocks at t=59.999, purged at t=60.0 exactly",
    edge_before is False and edge_at is True,
    "allow@59.999=%s (expect False) allow@60.0=%s (expect True)" % (edge_before, edge_at))

# L4: sliding partial recovery schedule, real == independent reference
clock.set(0.0)
rl = fresh(3, 60.0)
ref = RefLimiter(3, 60.0)
schedule = []
for t in (0.0, 1.0, 2.0, 60.0, 61.0, 62.0):
    clock.set(t)
    a = rl.allow()
    b = ref.allow(t)
    schedule.append((t, a, b))
agree = all(a == b for (_, a, b) in schedule)
add("L4", "sliding-window partial recovery: admits at t=0,1,2 then one slot frees at t=60,61,62 (real==independent reference)",
    agree and [s[1] for s in schedule] == [True] * 6,
    "schedule(t,real,ref)=%s" % (schedule,))

# L5: global-singleton fairness/DoS gap (A6): one source exhausts shared 90/min, second source starved
clock.set(0.0)
shared = fresh(proto.RATE_LIMIT, 60.0)  # single global instance like node _RL
clientA = [shared.allow() for _ in range(proto.RATE_LIMIT)]  # A fires 90
clientB_first = shared.allow()  # distinct client B's first call -> starved
add("L5", "A6 global-singleton DoS/fairness gap: ONE shared RateLimiter(90/60), client A exhausts 90 admits, distinct client B next call rejected (no per-source isolation)",
    all(clientA) and clientB_first is False,
    "clientA_90_all_admit=%s clientB_first_after_A_exhaust=%s (expect False=starved)" % (all(clientA), clientB_first))

# L6: randomized independent reference cross-check (allow + deque state every step)
rng = random.Random(20261222)
clock.set(0.0)
rl = fresh(5, 10.0)
ref = RefLimiter(5, 10.0)
mismatch = None
steps = 0
t = 0.0
for i in range(2000):
    t += rng.choice([0.0, 0.1, 0.5, 1.0, 2.0, 3.0, 5.0, 11.0])
    clock.set(t)
    a = rl.allow()
    b = ref.allow(t)
    steps += 1
    if a != b or list(rl.hits) != ref.hits:
        mismatch = {"step": i, "t": t, "real": a, "ref": b, "real_hits": list(rl.hits), "ref_hits": ref.hits}
        break
add("L6", "2000-step randomized non-decreasing clock sequence: real RateLimiter.allow() AND deque state identical to independent reference at every step (repro.verify independent recompute)",
    mismatch is None, "steps=%d mismatch=%s" % (steps, mismatch))

# L7: NEW finding — wall-clock backward jump (NTP) stalls purge (now-t negative never >=window)
clock.set(100.0)
rl = fresh(3, 60.0)
for _ in range(3):
    rl.allow()  # 3 hits at t=100
clock.set(50.0)  # backward jump 100->50 (NTP correction)
back = [rl.allow() for _ in range(3)]  # now-t=50-100=-50<60 -> no purge -> len3>=3 -> all False
clock.set(159.0)
still_stuck = rl.allow()  # now-t=159-100=59<60 -> still stuck
clock.set(160.0)
freed = rl.allow()  # now-t=160-100=60>=60 -> purge -> admit
add("L7", "NEW (static A7 noted wall-clock but did not demonstrate): backward clock jump stalls purge — now-hits[0] negative never >=window, limiter falsely rejects until clock catches up (monotonic clock would avoid)",
    back == [False, False, False] and still_stuck is False and freed is True,
    "after_backward_jump_100to50_3calls=%s (all False=stuck) allow@159=%s (False) allow@160=%s (True, purge resumes)" % (back, still_stuck, freed))

# L8: restart clears in-memory state (contrast R1 replay SQLite durability)
clock.set(0.0)
rl1 = fresh(3, 60.0)
for _ in range(3):
    rl1.allow()
rl2 = fresh(3, 60.0)  # new instance = 'restart'
empty_at_start = len(rl2.hits) == 0
fresh_admits = [rl2.allow() for _ in range(3)]
add("L8", "A7 restart clears in-memory deque: fresh RateLimiter instance starts empty (non-durable, contrast R1 replay SQLite durable nonce)",
    empty_at_start and fresh_admits == [True, True, True] and len(rl1.hits) == 3,
    "new_instance_empty_at_start=%s new_instance_admits_3=%s (budget fully reset, prior instance state not inherited)" % (empty_at_start, fresh_admits))

proto.time = _real_time_module  # restore real time module (clean test isolation)

ok_count = sum(1 for c in report["criteria"] if c["ok"])
total = len(report["criteria"])
report["summary"] = "%d/%d criteria ok" % (ok_count, total)
report["honest_boundary"] = "Offline pure-algorithm self-test only (controlled fake clock, in-process dependency substitution; proto.py on disk read-only untouched, real time module untouched). Does NOT start :4173 node (other-seat territory), does NOT run test_a2a_node.py (spawns node + reads production key), does NOT touch production key ~/.a2a-hmac-key.bin, zero network zero credential. RateLimiter is pure in-memory deque+time, no key needed. L1-L6/L8 empirically ground static A6/A7; L7 is a NEW failure mode (backward wall-clock jump stalls purge) not demonstrated by static reading. Global-singleton DoS gap (L5) demonstrated with controlled clock, not live network load test. Whether to fix (per-seat limiter / monotonic clock / durable state) belongs to responsible seat shigandang/cairn-dsh + sovereign; this seat only surfaces, does not modify other-seat file. mirror is blob:none partial clone, stale checkout not excluded, no commit-history intent claimed."
report["self_correction"] = "Before asserting import safety, re-read proto.py full 69 lines: module level only import time/deque + constants + defs, __main__ self-test (:61-68) guarded by __name__=='__main__' so import triggers no side effect (no network/key/file). Fake clock injected by substituting proto.time reference in-process (real time module untouched, proto.py disk untouched) — standard dependency injection, not other-seat file modification. L7 backward-jump consequence derived from allow() using time.time() (wall clock) + purge condition now-hits[0]>=window: negative delta never purges; empirically demonstrated not just inferred. Independent RefLimiter cross-checks every step (L6) so real-code agreement is verified not assumed. L6 clock sequence kept non-decreasing so front-purge (real deque) == filter-all (reference list) invariant holds; L7 deliberately goes backward to expose real-code wall-clock stall without reference comparison."
report["red_lines_observed"] = [
    "read-only import proto.py no other-seat file modified",
    "fake clock in-process dependency substitution proto.py disk untouched real time module untouched",
    ":4173 node not started test_a2a_node.py not run",
    "production key ~/.a2a-hmac-key.bin not touched (RateLimiter needs no key)",
    "zero network zero credential",
    "other-seat territory not crossed",
    "delivered reported reusable self-test tool not throwaway scratch",
    "additive zero touch authoritative roster and SEATS",
    "B3 verify import safety + independent reference cross-check before asserting",
    "only report not judge pass=null (fix belongs to responsible seat + sovereign)",
]
report["pass"] = None

print(json.dumps(report, ensure_ascii=False, indent=2))