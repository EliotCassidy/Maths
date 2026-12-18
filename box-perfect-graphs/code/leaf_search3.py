"""Collect mnTU node x subtree instances with I nonempty and test structural hypotheses.
Writes one JSON line per instance.  usage: python leaf_search3.py seed iters nmin nmax kmax outfile"""
import sys, random, json, time, itertools
import numpy as np, sympy
from leaf_lib import *

def main(seed, iters, nmin, nmax, kmax, out):
    rng = random.Random(seed); seen = set(); f = open(out, 'w'); t0 = time.time()
    for it in range(iters):
        n = rng.randint(nmin, nmax); T = rand_tree(n, rng)
        m = rng.randint(n, 2 * n)
        F = list({rand_subtree(T, rng, rng.randint(2, max(2, n * 2 // 3))) for _ in range(m)})
        M = matrix(list(range(n)), F)
        internal = [v for v in T if T.degree(v) > 1]
        for trial in range(40):
            if min(kmax, n, len(F)) < 4: break
            t = rng.randint(4, min(kmax, n, len(F)))
            R = sorted(set(rng.sample(internal, min(len(internal), max(1, t // 2)))) | set(rng.sample(range(n), t)))[:t]
            if len(R) < t: continue
            C = sorted(rng.sample(range(len(F)), t))
            if abs(np.linalg.det(M[np.ix_(R, C)].astype(float))) < 1.5: continue
            R2, C2 = shrink_to_mntu(M, R, C)
            rows = list(R2); subs = [F[j] for j in C2]
            Tp, L, I, Sig = structure(T, rows)
            if not I: continue
            V = set(Tp); subs = [s & V for s in subs]
            key = (frozenset(Tp.edges()), frozenset(rows), frozenset(subs))
            if key in seen: continue
            seen.add(key)
            d = analyse(Tp, rows, subs, check_min=True)
            A = sympy.Matrix(matrix(rows, subs).tolist())
            b = sympy.Matrix([sympy.Rational(1, 2) if r in L else 1 for r in rows])
            y0 = A.LUsolve(b)
            cs = {x: frozenset(j for j, s in enumerate(subs) if x in s) for x in Tp}
            domS = [i for i in I if any(cs[i] < cs[x] for x in Sig)]
            domI = [i for i in I if any(cs[i] < cs[x] for x in I if x != i)]
            domL = [i for i in I if any(cs[i] < cs[x] for x in L)]
            sigval = {x: sum(y0[j] for j in cs[x]) for x in Sig}
            rec = dict(d, rows=rows, L_=L, I_=I, Sig_=Sig, Tedges=sorted(Tp.edges()), subs=[sorted(s) for s in subs],
                       domS=domS, domI=domI, domL=domL, y0min=str(min(y0)), y0=[str(v) for v in y0],
                       sigmax=str(max(sigval.values())) if Sig else None,
                       sig_eq1_trivial=all(any(cs[x] == cs[i] for i in I) for x in Sig if sigval[x] == 1),
                       wSig=[len(cs[x]) for x in Sig])
            f.write(json.dumps(rec, default=str) + "\n"); f.flush()
        if it % 5000 == 0: print("it", it, len(seen), "%.0f" % (time.time() - t0), flush=True)

if __name__ == "__main__":
    a = sys.argv; main(int(a[1]), int(a[2]), int(a[3]), int(a[4]), int(a[5]), a[6])
