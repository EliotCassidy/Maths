"""(B''): if C is an odd clique cycle with F_C nonempty, X covered, cycle vector elementary in W_{F_C} (so F_C bad)
and cl(C) != C, then there is a shorter odd cycle C0 inside cl(C) with F_{C0} bad (cycle vector elementary).
Also classify the extra cliques L in cl(C)-C by |L ∩ X| and shortcut type."""
import sys, random
from conjK_lib import *
from conjK_testAB import elementary, cycle_vector

def face_info(n, S, Q, C):
    face = [s for s in S if all(popcount(s & Q[c]) == 1 for c in C)]
    U = 0
    for s in face: U |= s
    cl = [j for j, q in enumerate(Q) if face and all(popcount(s & q) == 1 for s in face)]
    return face, U, cl

def fc_bad(n, S, Q, X, C):
    face, U, cl = face_info(n, S, Q, C)
    if not face or any(not (U >> x & 1) for x in X): return None
    Z = [z for z in range(n) if not U >> z & 1]
    rows = [[(Q[j] >> u) & 1 for u in range(n)] for j in cl] + [[1 if u == z else 0 for u in range(n)] for z in Z]
    v = cycle_vector(n, X, [Q[c] for c in C])
    for z in Z: v[z] = 0
    return elementary(rows, v), cl

def run(seed, N, mode):
    random.seed(seed)
    mins = [l.split()[0] for m in (6, 8, 10) for l in open("../data/k4f_minimal_%d.txt" % m)]
    st = dict(graphs=0, badC=0, unclean=0, B2fail=0)
    from collections import Counter
    typ = Counter()
    for it in range(N):
        if mode == "ext":
            s = random.choice(mins[:7] if random.random() < 0.6 else mins)
            n0, a0 = g6_decode(s)
            r = random_k4f_perfect_ext(n0, a0, random.randint(1, 2 if n0 >= 10 else 3))
            if r is None: continue
            n, adj = r
        else:
            n = random.randint(7, 11)
            while True:
                p = random.uniform(0.2, 0.5)
                n, adj = from_edges(n, [(u, v) for u in range(n) for v in range(u+1, n) if random.random() < p])
                if is_connected(n, adj) and is_k4free(n, adj) and is_perfect(n, adj): break
        st['graphs'] += 1
        S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
        cyc = odd_clique_cycles(n, adj, Q)
        for X, C in cyc:
            r = fc_bad(n, S, Q, X, C)
            if r is None or not r[0]: continue
            st['badC'] += 1; cl = r[1]
            if len(cl) == len(C): continue
            st['unclean'] += 1
            for j in cl:
                if j in C: continue
                typ[popcount(Q[j] & sum(1 << x for x in X))] += 1
            ok = False
            for X0, C0 in odd_cycles_in(n, [Q[j] for j in cl]):
                if len(X0) >= len(X): continue
                C0g = tuple(sorted(cl[i] for i in C0))
                r0 = fc_bad(n, S, Q, X0, C0g)
                if r0 and r0[0]: ok = True; break
            if not ok:
                st['B2fail'] += 1
                print("B2FAIL", g6_encode(n, adj), X, C, flush=True)
    print(st, dict(typ), flush=True)

if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
