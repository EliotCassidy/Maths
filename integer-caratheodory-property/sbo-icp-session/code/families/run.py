"""Families stress test driver.  usage: run.py FAMILY SEED COUNT [npts]
Per instance: generate (M1,M2), require 6 <= dim P <= 9, strict SBO check of both, then point tests (fam) on P and on
up to 5 random faces of dim >= 5.  One JSON line per instance in out/FAMILY_SEED.jsonl; suspicious points in esc/."""
import sys, os, json, time, random, traceback
import numpy as np
from gen import *
from famlib import Inst, gen_points, climb, candidate_ineqs
fam = sys.argv[1]; seed = int(sys.argv[2]); COUNT = int(sys.argv[3]); NPTS = int(sys.argv[4]) if len(sys.argv) > 4 else 300
rng = random.Random(seed * 1000 + hash(fam) % 1000)
os.makedirs('out', exist_ok=True); os.makedirs('esc', exist_ok=True)
OUT = open('out/%s_%d.jsonl' % (fam, seed), 'a'); ESC = open('esc/%s_%d.txt' % (fam, seed), 'a')

def make(fam):
    n = rng.randint(9, 13); r = rng.randint(3, min(6, n - 3))
    if fam == 'TP': (B1, i1), (B2, i2) = rand_transversal(rng, n, r), rand_partition(rng, n, r)
    elif fam == 'GP': (B1, i1), (B2, i2) = rand_gammoid(rng, n, r), rand_partition(rng, n, r)
    elif fam == 'TT': (B1, i1), (B2, i2) = rand_transversal(rng, n, r), rand_transversal(rng, n, r)
    elif fam == 'GT': (B1, i1), (B2, i2) = rand_gammoid(rng, n, r), rand_transversal(rng, n, r)
    elif fam == 'GG': (B1, i1), (B2, i2) = rand_gammoid(rng, n, r), rand_gammoid(rng, n, r)
    elif fam == 'LS':
        B1, i1 = rand_laminar_m(rng, n)
        if B1 is not None and rng.random() < 0.5: B1 = dual(B1, n); i1 = ('coL', i1[1]); r = n - r
        if B1 is None: return None
        r = popc(B1[0]); B2, i2 = rand_sbo_any(rng, n, r)
    elif fam == 'ST':   # sums / truncations
        n1 = rng.randint(4, n - 4); n2 = n - n1
        def piece(m):
            k = rng.choice(['T', 'G', 'coT', 'L', 'coL', 'SP', 'U'])
            rr = rng.randint(1, m - 1)
            if k == 'T': return rand_transversal(rng, m, rr)[0], k
            if k == 'G': return rand_gammoid(rng, m, rr)[0], k
            if k == 'coT': return rand_cotransversal(rng, m, rr)[0], k
            if k == 'L': return rand_laminar_m(rng, m)[0], k
            if k == 'coL':
                b = rand_laminar_m(rng, m)[0]; return (dual(b, m) if b else None), k
            if k == 'SP':
                if m < 4 or rr < 2 or rr > m - 2: return None, k
                return rand_sparse_paving_sbo(rng, m, rr, tries=5)[0], k
            return list(subsets_of_size(m, rr)), k
        (a, ka), (b, kb) = piece(n1), piece(n2)
        if a is None or b is None: return None
        S = direct_sum(a, n1, b, n2); rs = popc(S[0])
        perm = list(range(n)); rng.shuffle(perm); S = permute(S, perm)
        if rng.random() < 0.75 and rs >= 3: k = rng.randint(2, rs - 1); B1 = truncate(S, k); i1 = ('T%d(%s+%s)' % (k, ka, kb), rs)
        else: B1 = S; i1 = ('%s+%s' % (ka, kb), rs)
        r = popc(B1[0])
        sec = rng.choice(['P', 'T', 'G', 'L', 'ST'])
        if sec == 'P': B2, i2 = rand_partition(rng, n, r)
        elif sec == 'T': B2, i2 = rand_transversal(rng, n, r)
        elif sec == 'G': B2, i2 = rand_gammoid(rng, n, r)
        elif sec == 'L': B2, i2 = rand_laminar_m(rng, n, r)
        else:
            (c, kc), (dd, kd) = piece(n1), piece(n2)
            if c is None or dd is None: return None
            S2 = permute(direct_sum(c, n1, dd, n2), perm[::-1])
            if popc(S2[0]) < r: return None
            B2 = truncate(S2, r); i2 = ('T%d(%s+%s)' % (r, kc, kd), popc(S2[0]))
    elif fam == 'ST2':   # truncations (by 1 or 2) of sums involving non-gammoid-looking SBO matroids (Example D / PY-failure matroids, sparse paving SBO)
        n0, B0 = rng.choice(KNOWN) if rng.random() < 0.6 else (None, None)
        if B0 is None:
            m0 = rng.randint(7, 10); r0 = rng.randint(3, min(5, m0 - 3)); B0, _ = rand_sparse_paving_sbo(rng, m0, r0, tries=5); n0 = m0
            if B0 is None: return None
        m = rng.randint(0, 3)
        if m:
            rr = rng.randint(1, m); Bp = list(subsets_of_size(m, rr)) if (rng.random() < 0.5 or rr == m) else rand_transversal(rng, m, rr)[0]
            S = direct_sum(B0, n0, Bp, m)
        else: S = B0
        n = n0 + m; rs = popc(S[0]); k = rs - rng.choice([1, 1, 2])
        if k < 2: return None
        perm = list(range(n)); rng.shuffle(perm); B1 = truncate(permute(S, perm), k); i1 = ('T%d(K%d+%d)' % (k, n0, m), rs); r = k
        sec = rng.choice(['P', 'T', 'G', 'L'])
        if sec == 'P': B2, i2 = rand_partition(rng, n, r)
        elif sec == 'T': B2, i2 = rand_transversal(rng, n, r)
        elif sec == 'G': B2, i2 = rand_gammoid(rng, n, r)
        else: B2, i2 = rand_laminar_m(rng, n, r)
    else: raise ValueError(fam)
    if B1 is None or B2 is None: return None
    if popc(B1[0]) != popc(B2[0]): return None
    return n, B1, B2, (str(i1)[:300], str(i2)[:300])

def summarize(I, rng, npts, climbs=5, label=''):
    P = gen_points(I, rng, npts); R = I.test([l for k, l in P]); agg = {}; worst = []; fails = []
    for (k, l), r in zip(P, R):
        if r is None: agg['bnd'] = agg.get('bnd', 0) + 1; continue
        agg['n'] = agg.get('n', 0) + 1
        for key in ('SS', 'PY', 'R2any', 'R2all'):
            if not r[key]: agg['fail_' + key] = agg.get('fail_' + key, 0) + 1
        agg['maxfail'] = max(agg.get('maxfail', 0), r['nfail']); agg['minmargin'] = min(agg.get('minmargin', 99), r['nfrac'] - r['nfail'])
        if '0' in r['st']: agg['zero'] = agg.get('zero', 0) + 1
        worst.append((r['nfail'] - r['nfrac'], r['nfail'], k, l, r))
        if not r['SS'] or not r['R2any'] or not r['R2all']: fails.append((k, l, r))
    worst.sort(key=lambda t: (t[0], t[1]), reverse=True)
    for w in worst[:climbs]:
        if w[1] == 0: break
        bl, br = climb(I, rng, w[3], w[4])
        agg['climb_best'] = max(agg.get('climb_best', -99), br['nfail'] - br['nfrac'])
        agg['maxfail'] = max(agg['maxfail'], br['nfail']); agg['minmargin'] = min(agg['minmargin'], br['nfrac'] - br['nfail'])
        if not br['SS'] or not br['R2any']: fails.append(('climb', bl, br))
    return agg, fails

done = 0; skipped = {}
t_start = time.time()
while done < COUNT:
    try:
        g = make(fam)
        if g is None: skipped['gen'] = skipped.get('gen', 0) + 1; continue
        n, B1, B2, info = g
        C = sorted(set(B1) & set(B2))
        if len(C) < 7: skipped['few'] = skipped.get('few', 0) + 1; continue
        Va = np.array([[(b >> i) & 1 for i in range(n)] for b in C]); d = int(np.linalg.matrix_rank(Va[1:] - Va[0]))
        if not (6 <= d <= 9): skipped['dim%d' % d] = skipped.get('dim%d' % d, 0) + 1; continue
        if len(C) > 130: skipped['bigV'] = skipped.get('bigV', 0) + 1; continue
        s1 = sbo(B1, n, 300); s2 = sbo(B2, n, 300)
        rec = dict(fam=fam, seed=seed, n=n, r=popc(B1[0]), nB1=len(B1), nB2=len(B2), info=info, sbo=(s1, s2), nV=len(C), d=d,
                   B1=B1 if len(B1) < 4000 else None, B2=B2 if len(B2) < 4000 else None)
        if s1 != 'SBO' or s2 != 'SBO':
            rec['status'] = 'notSBO'; OUT.write(json.dumps(rec) + '\n'); OUT.flush()
            skipped['notSBO'] = skipped.get('notSBO', 0) + 1; continue
        t0 = time.time(); V = [tuple(v) for v in Va.tolist()]
        ine = candidate_ineqs(B1, B2, n); I = Inst(V, ineqs=ine)
        rec.update(facets=len(I.fac), faces=I.hdr['faces'], hist=I.hdr['hist'], allgood=[e for e, (tt, bb) in enumerate(I.hdr['sj']) if tt > 0 and bb == 0])
        nbadP = sum(v for k, v in I.hdr['hist'].items() if k > 1)
        agg, fails = summarize(I, rng, NPTS if nbadP else max(60, NPTS // 5))
        rec['P'] = agg
        for k, l, r in fails:
            ESC.write(json.dumps(dict(where='P', fam=fam, seed=seed, n=n, B1=B1, B2=B2, verts=C, lam=list(map(float, l)), res=r, kind=k)) + '\n'); ESC.flush()
        faces = [f for f in I.faces if f[0] >= 5]; I.close()
        rng.shuffle(faces); faces.sort(key=lambda f: -f[0])
        pick = faces[:2] + rng.sample(faces[2:], min(3, len(faces[2:])))
        rec['facetests'] = []
        for fd, vid in pick:
            FV = [V[i] for i in vid]; J = Inst(FV, args=('bad', '2000'), ineqs=ine)
            nb = sum(v for k, v in J.hdr['hist'].items() if k > 1)
            a2, f2 = summarize(J, rng, 120 if nb else 40, climbs=2)
            rec['facetests'].append(dict(d=J.d, nV=len(FV), facets=len(J.fac), hist=J.hdr['hist'], res=a2))
            for k, l, r in f2:
                ESC.write(json.dumps(dict(where='face', fam=fam, seed=seed, n=n, B1=B1, B2=B2, verts=[C[i] for i in vid], lam=list(map(float, l)), res=r, kind=k)) + '\n'); ESC.flush()
            J.close()
        rec['time'] = round(time.time() - t0, 1); rec['status'] = 'ok'
        if len(json.dumps(rec)) > 200000: rec['B1'] = rec['B2'] = None
        OUT.write(json.dumps(rec) + '\n'); OUT.flush(); done += 1
        print(fam, seed, done, 'n', n, 'd', d, '#V', len(C), 'fac', rec['facets'], 'hist', rec['hist'], 'P', agg, 'faces', [(t['d'], t['res'].get('fail_SS', 0), t['res'].get('maxfail')) for t in rec['facetests']], rec['time'], 's', flush=True)
    except Exception as ex:
        traceback.print_exc(); skipped['err'] = skipped.get('err', 0) + 1
        if skipped['err'] > 50: break
print('DONE', fam, seed, done, 'skipped', skipped, 'elapsed', round(time.time() - t_start), flush=True)
OUT.write(json.dumps(dict(status='summary', fam=fam, seed=seed, done=done, skipped=skipped)) + '\n'); OUT.close()
