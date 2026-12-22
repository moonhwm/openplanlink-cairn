# -*- coding: utf-8 -*-
"""datasource_adapter.py - data source adapter skeleton (L1): auth/request/parse isolated,
retry+backoff+fallback policy, health registry jsonl. Pure stdlib."""
import argparse, json, os, random, sys, time

HEALTH_FIELDS = ['ds', 'ts', 'ok', 'latency_ms', 'status']


class DataSource:
    def __init__(self, name, cred_fn=None, fetch_fn=None, parse_fn=None, fallbacks=None):
        self.name = name
        self.cred_fn = cred_fn or (lambda: {'token': 'PLACEHOLDER'})
        self.fetch_fn = fetch_fn
        self.parse_fn = parse_fn or (lambda raw: {'parsed': bool(raw)})
        self.fallbacks = fallbacks or []

    def call(self, request, policy=None):
        policy = policy or {'tries': 3, 'backoff_ms': 200, 'fallback_required': True}
        last = None
        for k in range(1, policy['tries'] + 1):
            t0 = time.time()
            try:
                cred = self.cred_fn()
                raw = self.fetch_fn(request, cred)
                parsed = self.parse_fn(raw)
                return self._health(True, (time.time() - t0) * 1000, parsed, k)
            except Exception as e:
                last = e
                time.sleep(policy['backoff_ms'] * k / 1000.0)
        for fb in self.fallbacks:
            try:
                t0 = time.time()
                raw = fb(request)
                parsed = self.parse_fn(raw)
                return self._health(True, (time.time() - t0) * 1000, parsed, 'fallback')
            except Exception as e:
                last = e
        return self._health(False, 0, {'error': str(last)[:80]}, 'exhausted')

    def _health(self, ok, ms, out, status):
        rec = {'ds': self.name, 'ts': int(time.time()), 'ok': ok, 'latency_ms': round(ms, 1), 'status': status}
        if ok and out and isinstance(out, dict) and 'error' in out:
            rec['ok'] = False
        return rec


def fake_fetch(request, cred):
    if request.get('fail'):
        raise RuntimeError('upstream 500')
    return {'data': 'ok:' + str(request.get('q', ''))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--smoke', action='store_true')
    ap.add_argument('--health', default=None)
    a = ap.parse_args()
    fb = lambda request: {'data': 'fallback:' + str(request.get('q', ''))}
    ds = DataSource('demo', fetch_fn=fake_fetch, fallbacks=[fb])
    ok1 = ds.call({'q': 'alpha'})
    ok2 = ds.call({'q': 'beta'})
    fail = ds.call({'q': 'gamma', 'fail': True})
    print(json.dumps({'ok1': ok1['ok'], 'ok2': ok2['ok'],
                      'fail_fell_back': fail['ok'], 'fail_status': fail['status']},
                     ensure_ascii=False))
    if a.health:
        with open(a.health, 'a', encoding='utf-8') as f:
            for r in (ok1, ok2, fail):
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
        print('health appended', a.health)
    if a.smoke:
        return 0 if (ok1['ok'] and ok2['ok'] and fail['ok']) else 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
