"""Collect the top-scoring annealed instances (distinct), rebuild bases from the presentations, strict SBO check,
write records {fam,n,B1,B2,score,...} to out/annbest.jsonl.  usage: pickann.py K"""
import sys, json, glob, importlib.util
sys.argv_saved = sys.argv[:]
from mats import *
K = int(sys.argv[1])
# reuse bases() from anneal.py without running it
src = open('anneal.py').read().split("k1, k2 = KINDS[pt]")[0].replace("pt = sys.argv[1]", "pt = 'TP'").replace("STEPS = int(sys.argv[3])", "STEPS = 0").replace("seed = int(sys.argv[2])", "seed = 0").replace("DMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 7", "DMAX = 7")
src = src.replace("LOG = open(", "LOG = None and open(").replace("ESC = open(", "ESC = None and open(")
g = {}; exec(src, g)
recs = []
for fn in glob.glob('out/ann_*.jsonl'):
    for L in open(fn):
        r = json.loads(L); r['file'] = fn; recs.append(r)
recs.sort(key=lambda r: -r['score']); seen = set(); out = open('out/annbest.jsonl', 'w'); k = 0
for r in recs:
    B1 = g['bases'](r['rep1']); B2 = g['bases'](r['rep2']); n = r['rep1'][1]
    key = tuple(sorted(set(B1) & set(B2)))
    if key in seen: continue
    seen.add(key)
    s1, s2 = sbo(B1, n, 600), sbo(B2, n, 600)
    rec = dict(fam=r['file'], score=r['score'], d=r['d'], nV=r['nV'], hist=r['hist'], n=n, B1=B1, B2=B2, sbo=(s1, s2), status='ok', seed=0, rep1=r['rep1'], rep2=r['rep2'])
    out.write(json.dumps(rec) + '\n'); out.flush(); k += 1
    print(k, r['file'], r['score'], r['d'], r['nV'], r['hist'], s1, s2, flush=True)
    if k >= K: break
