"""Random search for mnTU node x subtree matrices on random trees; test the Leaf Lemma.
usage: python leaf_search.py seed iterations nmin nmax"""
import sys, random, json, time
import numpy as np
from leaf_lib import *

def main(seed, iters, nmin, nmax, kmax=10):
    rng = random.Random(seed)
    seen = set(); stats = {}; fails = []
    t0 = time.time()
    for it in range(iters):
        n = rng.randint(nmin, nmax)
        T = rand_tree(n, rng)
        m = rng.randint(n, 2 * n)
        F = list({rand_subtree(T, rng, rng.randint(2, max(2, n * 2 // 3))) for _ in range(m)})
        M = matrix(list(range(n)), F)
        for trial in range(40):
            t = rng.randint(3, min(kmax, n, len(F)))
            R = sorted(rng.sample(range(n), t)); C = sorted(rng.sample(range(len(F)), t))
            if abs(np.linalg.det(M[np.ix_(R, C)].astype(float))) < 1.5: continue
            R2, C2 = shrink_to_mntu(M, R, C)
            rows = list(R2); subs = [F[j] for j in C2]
            key = (tuple(edge for edge in sorted(T.edges())), tuple(sorted(rows)), tuple(sorted(tuple(sorted(s)) for s in subs)), it)
            if key in seen: continue
            seen.add(key)
            d = analyse(T, rows, subs, check_min=False)
            sig = (d['k'], d['L'], d['I'], d['Sig'], d['spider'])
            stats[sig] = stats.get(sig, 0) + 1
            Wfail = (d['I'] > 0 and (d['wL'] != [2] * d['L'] or d['wI'] != [4] * d['I']))
            for nm, cond in (('lemmafail', not d['lemma']), ('E2strictfail', not d['E1']), ('Wfail', Wfail), ('afail', not d['a']), ('Ipos', d['I'] > 0), ('L>3&I>0', d['L'] > 3 and d['I'] > 0), ('nonspider', not d['spider'])):
                if cond: stats[nm] = stats.get(nm, 0) + 1
            bad = (not d['lemma']) or Wfail or (d['L'] > 3 and d['I'] > 0) or not d['a']
            if bad:
                if 'locmin' not in d and d['k'] <= 9: d['locmin'] = locally_minimal(T, rows, subs)
                rec = dict(d, edges=sorted(T.edges()), rows=rows, subs=[sorted(s) for s in subs])
                fails.append(rec)
                print("FLAG", json.dumps(rec, default=str), flush=True)
    print("time", time.time() - t0)
    for s in sorted(stats, key=str): print("k,L,I,Sig,spider", s, stats[s])

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
