"""Adversarial search inside the families: mutate the presentations of (M1, M2) to maximise how many fractional
coordinates fail simultaneously (Lemma SS), and how often R2s / PY fail.  usage: anneal.py PAIRTYPE SEED STEPS
PAIRTYPE in TP, GP, TT, GT, GG, LT (laminar/colaminar x transversal/gammoid), LP? (excluded: laminar x laminar is proved)."""
import sys, os, json, random, time, traceback
import numpy as np
from mats import *
from famlib import Inst, gen_points, climb, candidate_ineqs
pt = sys.argv[1]; seed = int(sys.argv[2]); STEPS = int(sys.argv[3]); DMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 7
rng = random.Random(seed * 7919 + sum(map(ord, pt)))
os.makedirs('out', exist_ok=True); os.makedirs('esc', exist_ok=True)
LOG = open('out/ann_%s_%d.jsonl' % (pt, seed), 'a'); ESC = open('esc/ann_%s_%d.txt' % (pt, seed), 'a')

def rnd_rep(kind, n, r):
    if kind == 'T':
        return ['T', n, [sum(1 << e for e in range(n) if rng.random() < 0.35) | (1 << rng.randrange(n)) for _ in range(r)]]
    if kind == 'G':
        extra = rng.randint(1, 3); U = n + extra
        return ['G', n, U, [sum(1 << e for e in range(U) if rng.random() < 0.3) | (1 << rng.randrange(U)) for _ in range(U - r)]]
    if kind == 'P':
        perm = list(range(n)); rng.shuffle(perm); blocks = []; i = 0
        while i < n: s = rng.choice([1, 2, 3, 3, 4]); blocks.append(perm[i:i + s]); i += s
        caps = [0] * len(blocks)
        while sum(caps) < r:
            j = rng.randrange(len(blocks))
            if caps[j] < len(blocks[j]): caps[j] += 1
        return ['P', n, blocks, caps]
    if kind in ('L', 'coL'):
        from mats import random_laminar
        return [kind, n, random_laminar(rng, n)]
def bases(rep):
    k = rep[0]
    if k == 'T': return transversal(rep[2], rep[1])
    if k == 'G':
        n, U, sets = rep[1], rep[2], rep[3]; return restrict(dual(transversal(sets, U), U), U, list(range(n)))
    if k == 'P':
        if any(c > len(b) for b, c in zip(rep[2], rep[3])): return None
        return partition(rep[2], rep[3], rep[1])
    if k == 'L': return laminar(rep[2], rep[1])
    if k == 'coL': return dual(laminar(rep[2], rep[1]), rep[1])
def mutate(rep):
    rep = json.loads(json.dumps(rep)); k = rep[0]; n = rep[1]
    if k == 'T':
        i = rng.randrange(len(rep[2])); rep[2][i] ^= 1 << rng.randrange(n)
    elif k == 'G':
        i = rng.randrange(len(rep[3])); rep[3][i] ^= 1 << rng.randrange(rep[2])
    elif k == 'P':
        if rng.random() < 0.5:   # move an element
            a = rng.randrange(len(rep[2]));
            if len(rep[2][a]) > 1:
                e = rep[2][a].pop(rng.randrange(len(rep[2][a]))); b = rng.randrange(len(rep[2])); rep[2][b].append(e)
                if rep[3][a] > len(rep[2][a]): rep[3][a] -= 1; rep[3][b] += 1
        else:                    # move capacity
            a = rng.randrange(len(rep[2])); b = rng.randrange(len(rep[2]))
            if rep[3][a] > 0 and rep[3][b] < len(rep[2][b]): rep[3][a] -= 1; rep[3][b] += 1
        keep = [i for i in range(len(rep[2])) if rep[2][i]]; rep[2] = [rep[2][i] for i in keep]; rep[3] = [rep[3][i] for i in keep]
    elif k in ('L', 'coL'):
        if rep[2] and rng.random() < 0.7:
            i = rng.randrange(len(rep[2])); A, c = rep[2][i]; rep[2][i] = [A, max(0, min(popc(A), c + rng.choice([-1, 1])))]
        else:
            from mats import random_laminar
            rep[2] = random_laminar(rng, n)
    return rep
KINDS = {'TP': ('T', 'P'), 'GP': ('G', 'P'), 'TT': ('T', 'T'), 'GT': ('G', 'T'), 'GG': ('G', 'G'),
         'LT': ('L', 'T'), 'LG': ('L', 'G'), 'cLT': ('coL', 'T'), 'cLG': ('coL', 'G')}
def evaluate(rep1, rep2, npts=160):
    B1 = bases(rep1); B2 = bases(rep2)
    if not B1 or not B2 or popc(B1[0]) != popc(B2[0]): return None
    n = rep1[1]; C = sorted(set(B1) & set(B2))
    if len(C) < 7: return None
    Va = np.array([[(b >> i) & 1 for i in range(n)] for b in C]); d = int(np.linalg.matrix_rank(Va[1:] - Va[0]))
    if not (6 <= d <= DMAX) or len(C) > 60: return None
    V = [tuple(v) for v in Va.tolist()]; I = Inst(V, args=('bad', '3000'), ineqs=candidate_ineqs(B1, B2, n))
    hist = I.hdr['hist']; nb = sum(v for k, v in hist.items() if k > 1); tot = sum(hist.values())
    pe = max((b / t) for t, b in I.hdr['sj'] if t > 0)
    if nb == 0: I.close(); return dict(score=0.0, d=d, nV=len(C), hist=hist, B1=B1, B2=B2, C=C, n=n, fails=[], agg={})
    P = gen_points(I, rng, npts, kinds=('inbad', 'inbad', 'dir', 'nearfac', 'fcen'))
    R = I.test([l for k, l in P]); best = -1; bl = None; br = None; agg = {'n': 0}; fails = []
    for (k, l), r in zip(P, R):
        if r is None or r['nfrac'] == 0: continue
        agg['n'] += 1
        for key in ('SS', 'PY', 'R2any', 'R2all'):
            if not r[key]: agg['fail_' + key] = agg.get('fail_' + key, 0) + 1
        sc = r['nfail'] / r['nfrac']
        if sc > best: best, bl, br = sc, l, r
        if not r['SS'] or not r['R2any'] or not r['R2all']: fails.append((k, l, r))
    if bl is not None and br['nfail'] > 0:
        l2, r2 = climb(I, rng, bl, br, steps=15)
        sc2 = r2['nfail'] / r2['nfrac']
        if sc2 > best: best, br = sc2, r2
        if not r2['SS'] or not r2['R2any']: fails.append(('climb', l2, r2))
    I.close()
    score = best + 0.5 * nb / tot + 0.5 * pe
    return dict(score=score, best=best, d=d, nV=len(C), hist=hist, B1=B1, B2=B2, C=C, n=n, fails=fails, agg=agg, br=br)

k1, k2 = KINDS[pt]
cur = None
while cur is None:
    n = rng.randint(9, 12); r = rng.randint(3, min(6, n - 3))
    rep1 = rnd_rep(k1, n, r); B1 = bases(rep1)
    if not B1: continue
    r = popc(B1[0]); rep2 = rnd_rep(k2, n, r)
    try: ev = evaluate(rep1, rep2)
    except Exception: traceback.print_exc(); ev = None
    if ev and ev['score'] > 0: cur = (rep1, rep2, ev)
    if ev: print('init try', ev['d'], ev['nV'], ev['hist'], flush=True)
T0 = 0.01; t_start = time.time(); nsbo = 0
for step in range(STEPS):
    rep1, rep2, ev = cur
    if rng.random() < 0.5: n1, n2 = mutate(rep1), rep2
    else: n1, n2 = rep1, mutate(rep2)
    if rng.random() < 0.01:  # restart from a fresh random pair with bad joins
        n = rng.randint(9, 12); rr = rng.randint(3, min(6, n - 3)); n1 = rnd_rep(k1, n, rr); b = bases(n1)
        if not b: continue
        n2 = rnd_rep(k2, n, popc(b[0]))
        try: e3 = evaluate(n1, n2)
        except Exception: continue
        if not e3 or e3['score'] == 0: continue
        cur = (n1, n2, e3); continue
    try: ev2 = evaluate(n1, n2)
    except Exception: traceback.print_exc(); continue
    if ev2 is None or ev2['score'] == 0: continue
    for k, l, r in ev2['fails']:
        s1 = sbo(ev2['B1'], ev2['n'], 300); s2 = sbo(ev2['B2'], ev2['n'], 300)
        ESC.write(json.dumps(dict(where='P', fam='ann_' + pt, seed=seed, n=ev2['n'], B1=ev2['B1'], B2=ev2['B2'], verts=ev2['C'], lam=list(map(float, l)), res=r, kind=k, sbo=(s1, s2))) + '\n'); ESC.flush()
    if ev2['score'] >= ev['score'] or rng.random() < np.exp((ev2['score'] - ev['score']) / T0):
        cur = (n1, n2, ev2)
    if step % 10 == 0 or ev2['score'] > ev['score'] + 1e-9:
        rec = dict(step=step, score=round(ev2['score'], 4), best=ev2.get('best'), d=ev2['d'], nV=ev2['nV'], hist=ev2['hist'], agg=ev2['agg'], cur=round(cur[2]['score'], 4), rep1=n1, rep2=n2)
        LOG.write(json.dumps(rec) + '\n'); LOG.flush()
        print(pt, seed, step, 'score %.3f cur %.3f' % (ev2['score'], cur[2]['score']), 'd', ev2['d'], 'nV', ev2['nV'], 'hist', ev2['hist'], ev2['agg'], round(time.time() - t_start), flush=True)
# SBO check of the final current pair
rep1, rep2, ev = cur
print('FINAL', pt, seed, 'score', ev['score'], 'sbo', sbo(ev['B1'], ev['n'], 600), sbo(ev['B2'], ev['n'], 600), flush=True)
