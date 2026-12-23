"""Adversarial search with an EXACT objective: maximise the number of elements e that fail somewhere (z3 per-element
coverage by good split joins, zfast), on small instances (dim 6-7, <= 26 vertices) of a family pair type.
If every non-constant e fails somewhere, run the full SS query (all e) and record.  usage: anneal2.py PT SEED STEPS"""
import sys, json, random, time, traceback
import numpy as np
pt = sys.argv[1]; seed = int(sys.argv[2]); STEPS = int(sys.argv[3])
src = open('anneal.py').read().split("k1, k2 = KINDS[pt]")[0]
src = src.replace("pt = sys.argv[1]; seed = int(sys.argv[2]); STEPS = int(sys.argv[3]); DMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 7", "pt = %r; seed = %d; STEPS = 0; DMAX = 7" % (pt, seed))
src = src.replace("LOG = open(", "LOG = None and open(").replace("ESC = open(", "ESC = None and open(")
g = {}; exec(src, g)
rnd_rep, bases, mutate, KINDS = g['rnd_rep'], g['bases'], g['mutate'], g['KINDS']
from mats import popc, sbo
from famlib import candidate_ineqs, Inst
from zfast import zdump, query
rng = random.Random(seed * 31 + 7); g['rng'] = rng
LOG = open('out/ann2_%s_%d.jsonl' % (pt, seed), 'a')
def evaluate(rep1, rep2, tmo=40):
    B1 = bases(rep1); B2 = bases(rep2)
    if not B1 or not B2 or popc(B1[0]) != popc(B2[0]): return None
    n = rep1[1]; C = sorted(set(B1) & set(B2))
    if len(C) < 7 or len(C) > 26: return None
    Va = np.array([[(b >> i) & 1 for i in range(n)] for b in C]); d = int(np.linalg.matrix_rank(Va[1:] - Va[0]))
    if not (6 <= d <= 7): return None
    V = [tuple(v) for v in Va.tolist()]; ine = candidate_ineqs(B1, B2, n)
    Q, fac, E, PYJ, stats = zdump(V, ine)
    act = [e for e in E if stats[e][0] + stats[e][1] > 0]
    nb = sum(stats[e][1] for e in act); tot = sum(stats[e][0] + stats[e][1] for e in act)
    if nb == 0: return dict(score=0.0, nfail=0, nact=len(act), d=d, nV=len(C), B1=B1, B2=B2, n=n)
    nfail = 0; unk = 0; wit = {}
    for e in act:
        if stats[e][1] == 0: continue
        r, y = query(Q, fac, [H for H, ph in E[e]], tmo=tmo)
        if r == 'sat': nfail += 1; wit[e] = [str(c) for c in Q.ch.from_chart(y)]
        elif r != 'unsat': unk += 1
    out = dict(score=nfail / len(act) + 0.1 * nb / tot, nfail=nfail, unk=unk, nact=len(act), d=d, nV=len(C), B1=B1, B2=B2, n=n, wit=wit)
    if nfail == len(act):
        r, y = query(Q, fac, [H for e in E for H, ph in E[e]], tmo=600); out['SS_all'] = r
        if y: out['SS_witness'] = [str(c) for c in Q.ch.from_chart(y)]
    return out
k1, k2 = KINDS[pt]; cur = None; t0 = time.time()
if len(sys.argv) > 4 and sys.argv[4] == 'best':
    cands = [json.loads(L) for L in open('out/annbest.jsonl')]
    cands = [c for c in cands if c['fam'].startswith('out/ann_%s_' % pt)]
    rng.shuffle(cands)
    for c in cands:
        ev = evaluate(c['rep1'], c['rep2'])
        if ev and ev['score'] > 0: cur = (c['rep1'], c['rep2'], ev); print('init from annbest', c['fam'], ev['score'], flush=True); break
while cur is None:
    n = rng.randint(8, 11); r = rng.randint(3, min(5, n - 3))
    rep1 = rnd_rep(k1, n, r); B1 = bases(rep1)
    if not B1: continue
    rep2 = rnd_rep(k2, n, popc(B1[0]))
    try: ev = evaluate(rep1, rep2)
    except Exception: traceback.print_exc(); ev = None
    if ev and ev['score'] > 0: cur = (rep1, rep2, ev)
T0 = 0.03
for step in range(STEPS):
    rep1, rep2, ev = cur
    n1, n2 = (mutate(rep1), rep2) if rng.random() < 0.5 else (rep1, mutate(rep2))
    try: ev2 = evaluate(n1, n2)
    except Exception: traceback.print_exc(); continue
    if ev2 is None or ev2['score'] == 0: continue
    if ev2['score'] >= ev['score'] or rng.random() < np.exp((ev2['score'] - ev['score']) / T0): cur = (n1, n2, ev2)
    rec = dict(step=step, score=round(ev2['score'], 4), nfail=ev2['nfail'], nact=ev2['nact'], unk=ev2.get('unk'), d=ev2['d'], nV=ev2['nV'],
               SS_all=ev2.get('SS_all'), wit=ev2.get('wit'), n=ev2['n'], B1=ev2['B1'], B2=ev2['B2'], t=round(time.time() - t0))
    LOG.write(json.dumps(rec) + '\n'); LOG.flush()
    print(pt, seed, step, 'score %.3f' % ev2['score'], 'fail_e %d/%d' % (ev2['nfail'], ev2['nact']), 'unk', ev2.get('unk'), 'd', ev2['d'], 'nV', ev2['nV'], 'cur %.3f' % cur[2]['score'], ev2.get('SS_all', ''), round(time.time() - t0), flush=True)
rep1, rep2, ev = cur
print('FINAL', pt, seed, ev['score'], ev['nfail'], ev['nact'], 'sbo', sbo(ev['B1'], ev['n'], 600), sbo(ev['B2'], ev['n'], 600), flush=True)
