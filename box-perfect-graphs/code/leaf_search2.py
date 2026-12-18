"""Random search over mnTU node x subtree matrices with I nonempty.
For each instance: Leaf Lemma (R=L), local minimality, (a)/(b'), weights, and the minimal sets J of
internal rows such that R = L u J gives the spanning property (R-packings: rows outside R covered
exactly once, everything else at most once; uncovered subsets of R affinely span R^R).
Also tests hypothesis D: the lemma fails iff some internal row i has S(i) strictly inside S(x) for a node x of T'.
usage: python leaf_search2.py seed iters nmin nmax kmax"""
import sys, random, json, time, itertools
import numpy as np
from leaf_lib import *

def rpack_span(Tp, rows, subtrees, R):
    nodes = set(Tp.nodes); st = [s & nodes for s in subtrees]; k = len(st)
    must = set(rows) - set(R); pts = set()
    def rec(j, used):
        if j == k:
            if must <= used: pts.add(tuple(0 if r in used else 1 for r in R))
            return
        rec(j + 1, used)
        if not (st[j] & used): rec(j + 1, used | st[j])
    rec(0, frozenset())
    pts = [list(p) for p in pts]
    return affine_dim(pts) == len(R)

def main(seed, iters, nmin, nmax, kmax):
    rng = random.Random(seed); stats = {}; seen = set(); t0 = time.time()
    def inc(x): stats[x] = stats.get(x, 0) + 1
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
            key = (frozenset(Tp.edges()), frozenset(rows), frozenset(s & set(Tp) for s in subs))
            if key in seen: continue
            seen.add(key)
            d = analyse(T, rows, subs, check_min=True)
            colsets = {x: frozenset(j for j, s in enumerate(subs) if x in s) for x in Tp}
            dom = [i for i in I if any(x != i and colsets[i] < colsets[x] for x in Tp)]
            tag = (d['lemma'], d['locmin'], bool(dom))
            inc(('lemma,locmin,dominated', tag)); inc(('k', d['k'], 'L', d['L'], 'I', d['I']))
            if d['lemma'] != d['E1']: inc('lemma!=E1')
            if not (d['wL'] == [2] * d['L'] and d['wI'] == [4] * d['I']): inc(('Wfail', d['locmin']))
            if not d['lemma']:
                mins = []
                for r in range(1, len(I) + 1):
                    for J in itertools.combinations(I, r):
                        if any(set(m_) <= set(J) for m_ in mins): continue
                        if rpack_span(Tp, rows, subs, L + list(J)): mins.append(J)
                inc(('minJ subset of dominated', all(set(J) <= set(dom) for J in mins), 'some minJ', bool(mins)))
                print("FAIL", json.dumps(dict(d, dom=dom, minJ=mins, Tedges=sorted(Tp.edges()), rows=rows,
                                              subs=[sorted(s & set(Tp)) for s in subs]), default=str), flush=True)
        if it % 2000 == 0:
            print("it", it, "time %.0f" % (time.time() - t0), flush=True)
            for s_ in sorted(stats, key=str): print("   ", s_, stats[s_], flush=True)
    print("FINAL time %.0f" % (time.time() - t0))
    for s_ in sorted(stats, key=str): print("   ", s_, stats[s_])

if __name__ == "__main__":
    main(*map(int, sys.argv[1:6]))
