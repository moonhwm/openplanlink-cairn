# -*- coding: utf-8 -*-
"""slime_retrieval.py - slime-mold hybrid retrieval prototype (aggregate-diverge, L1).
BM25-lite term scoring (aggregate) + shared-token graph walk (diverge). Pure stdlib."""
import argparse, glob, math, os, re, sys

def tokens(s):
    return re.findall(r'[0-9A-Za-z_\u4e00-\u9fff]+', s)

def read_file(p, maxlen=200000):
    try:
        with open(p, encoding='utf-8', errors='ignore') as f:
            return f.read(maxlen)
    except Exception:
        return ''

def bm25_lite(corpus, qterms, k1=1.2, b=0.75):
    N = len(corpus)
    dl = [len(t) for t in corpus]
    avg = sum(dl) / max(1, N)
    df = {}
    for t in corpus:
        for w in set(t):
            df[w] = df.get(w, 0) + 1
    def idf(w):
        n = df.get(w, 0)
        return math.log(1 + (N - n + 0.5) / (n + 0.5))
    scores = []
    for i, toks in enumerate(corpus):
        s = 0.0
        tf = {}
        for w in toks:
            tf[w] = tf.get(w, 0) + 1
        for w in qterms:
            f = tf.get(w, 0)
            s += idf(w) * f * (k1 + 1) / (f + k1 * (1 - b + b * dl[i] / max(1, avg)))
        scores.append(s)
    return scores

def graph_walk(corpus, qterms, rounds=2):
    # shared-token adjacency among docs (diverge)
    N = len(corpus)
    sets = [set(t) for t in corpus]
    hits = set(i for i in range(N) if any(w in sets[i] for w in qterms))
    frontier = set(hits)
    for _ in range(rounds):
        nxt = set()
        for i in frontier:
            for j in range(N):
                if j != i and sets[i] & sets[j]:
                    nxt.add(j)
        frontier |= nxt
    return sorted(frontier)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default='.')
    ap.add_argument('--query', default='A2A')
    ap.add_argument('--top', type=int, default=5)
    ap.add_argument('--smoke', action='store_true')
    a = ap.parse_args()
    paths = sorted(glob.glob(os.path.join(a.dir, '**', '*'), recursive=True))
    paths = [p for p in paths if os.path.isfile(p) and os.path.getsize(p) < 200000][:200]
    corpus = [tokens(read_file(p)) for p in paths]
    qterms = tokens(a.query)
    agg = bm25_lite(corpus, qterms)
    div = graph_walk(corpus, qterms)
    ranked = sorted(range(len(paths)), key=lambda i: -agg[i])
    merged = []
    for i in ranked:
        merged.append({'rank': len(merged) + 1, 'path': os.path.basename(paths[i]), 'score': round(agg[i], 3), 'via_graph': i in div})
    merged = merged[:a.top]
    print('query', a.query, '| corpus', len(paths), '| graph_hits', len(div), '| top', a.top)
    for m in merged:
        print(' ', m['rank'], m['path'][:70], m['score'], 'G' if m['via_graph'] else '-')
    if a.smoke:
        return 0 if merged else 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
