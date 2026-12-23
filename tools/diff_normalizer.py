# -*- coding: utf-8 -*-
"""diff_normalizer.py - normalize volatile signed-URL params before diffing doc snapshots.
Usage: python diff_normalizer.py --old <v_a.md> --new <v_b.md>
Normalizes Expires/Signature/KSSAccessKeyId; verdict SIGNATURE_CHURN if normalized diff empty."""
import argparse, difflib, hashlib, pathlib, re, sys

SIG = [
    (re.compile(r'Expires=\d+'), 'Expires=X'),
    (re.compile(r'Signature=[^)\s]+'), 'Signature=X'),
    (re.compile(r'KSSAccessKeyId=[^&)\s]+'), 'KSSAccessKeyId=X'),
    (re.compile(r'AWSAccessKeyId=[^&)\s]+'), 'AWSAccessKeyId=X'),
    (re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'), 'UUID'),
    # ★第六类（v1.1.0）：KSYUN 临时桶图链日期段（2026-12-22→23 类轮换）
    (re.compile(r'(ks3-[a-z0-9-]+\.ksyun\.com/tmp/layout/tmp/)\d{4}-\d{2}-\d{2}'), r'\1KSYUN_TMP_DATE'),
    # ★第七类（v1.2.0）：KSYUN coop-export 导出哈希轮换（exporter_<40hex> → 每轮换导出批次）
    (re.compile(r'(ksyun\.com/exporter_)[0-9a-f]{40}'), r'\1KSYUN_EXPORTER'),
]

def norm(s):
    for pat, rep in SIG:
        s = pat.sub(rep, s)
    return s

def sha(s):
    return hashlib.sha3_512(s.encode('utf-8')).hexdigest()[:24]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--old', required=True)
    ap.add_argument('--new', required=True)
    a = ap.parse_args()
    o = pathlib.Path(a.old).read_text(encoding='utf-8', errors='replace')
    n = pathlib.Path(a.new).read_text(encoding='utf-8', errors='replace')
    no, nn = norm(o), norm(n)
    ops = [x for x in difflib.SequenceMatcher(None, no, nn).get_opcodes() if x[0] != 'equal']
    print('old_len', len(o), 'new_len', len(n))
    print('norm_len', len(no), len(nn))
    print('norm_sha_old', sha(no), 'norm_sha_new', sha(nn))
    print('norm_diff_ops', len(ops))
    if not ops:
        print('VERDICT=SIGNATURE_CHURN')
    else:
        print('VERDICT=REAL_CHANGE')
        for tag, i1, i2, j1, j2 in ops[:6]:
            print(' ', tag, repr(no[i1:i2])[:110], '=>', repr(nn[j1:j2])[:110])
    return 0

if __name__ == '__main__':
    sys.exit(main())
