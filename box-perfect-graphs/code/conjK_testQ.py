"""Test on random K4-free perfect graphs (extensions of minimal obstructions + random graphs):
 Q' : every maximal full-support bad face F has tight set T_F = exactly an odd clique cycle;
 Q  : some odd cycle C in T_F is clean in G.
 Also record whether any bad face exists."""
import sys, random
from conjK_lib import *
seed = int(sys.argv[1]); N = int(sys.argv[2]); mode = sys.argv[3]
random.seed(seed)
mins = [l.split()[0] for m in (6, 8, 10) for l in open("../data/k4f_minimal_%d.txt" % m)]
cnt = dict(tested=0, withbad=0, Qp_fail=0, Q_fail=0)
for it in range(N):
    if mode == "ext":
        s = random.choice(mins[:7] if random.random() < 0.6 else mins)
        n0, a0 = g6_decode(s)
        r = random_k4f_perfect_ext(n0, a0, random.randint(1, 2 if n0 >= 10 else 3))
        if r is None: continue
        n, adj = r
    else:
        n = random.randint(8, 11)
        while True:
            p = random.uniform(0.2, 0.45)
            n, adj = from_edges(n, [(u, v) for u in range(n) for v in range(u+1, n) if random.random() < p])
            if is_connected(n, adj) and is_k4free(n, adj) and is_perfect(n, adj): break
        M, Q = clique_matrix(n, adj)
        if is_TU_small(M): continue
    cnt['tested'] += 1
    S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
    mx, bad = maximal_bad_faces(n, adj, S, Q)
    if not bad: continue
    cnt['withbad'] += 1
    for cl, T in mx:
        cyc = odd_cycles_in(n, [Q[j] for j in T])
        exact = any(len(C) == len(T) for X, C in cyc)
        clean = [ (X, C) for X, C in cyc if is_clean(n, adj, X, tuple(sorted(T[i] for i in C)), S, Q)]
        if not exact:
            cnt['Qp_fail'] += 1
        if not clean:
            cnt['Q_fail'] += 1
            print("QFAIL", g6_encode(n, adj), "T", [bin(Q[j]) for j in T], flush=True)
        elif not exact:
            print("QPFAIL", g6_encode(n, adj), len(T), sorted(popcount(Q[j]) for j in T), flush=True)
print(cnt)
