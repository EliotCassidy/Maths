"""For every full-support bad face F of random K4-free perfect graphs, look at the odd cycles C inside T_F of
minimum length k_min.  V1: all such C have F_C bad (cycle vector elementary in W_{F_C}); V2: some has;
V3: some is clean; V4: all are clean.  Also V5: some odd cycle (any length) in T_F is clean."""
import sys, random
from conjK_lib import *
from conjK_testAB import elementary, cycle_vector

def fc_data(n, S, Q, C):
    face = [s for s in S if all(popcount(s & Q[c]) == 1 for c in C)]
    U = 0
    for s in face: U |= s
    cl = [j for j, q in enumerate(Q) if all(popcount(s & q) == 1 for s in face)]
    return face, U, cl

def run(seed, N, mode):
    random.seed(seed)
    mins = [l.split()[0] for m in (6, 8, 10) for l in open("../data/k4f_minimal_%d.txt" % m)]
    st = dict(graphs=0, faces=0, V1=0, V2=0, V3=0, V4=0, V5=0)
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
        for cl_, T in bad_clique_faces(n, adj, first_only=False, S=S, Q=Q):
            st['faces'] += 1
            cyc = [(X, tuple(T[i] for i in C)) for X, C in odd_cycles_in(n, [Q[j] for j in T])]
            km = min(len(X) for X, C in cyc)
            res = []
            for X, C in cyc:
                face, U, cl = fc_data(n, S, Q, C)
                rows = [[(Q[j] >> u) & 1 for u in range(n)] for j in cl]
                v = cycle_vector(n, X, [Q[c] for c in C])
                res.append((len(X), elementary(rows, v), len(cl) == len(C)))
            mn = [r for r in res if r[0] == km]
            v1 = all(r[1] for r in mn); v2 = any(r[1] for r in mn); v3 = any(r[2] for r in mn)
            v4 = all(r[2] for r in mn); v5 = any(r[2] for r in res)
            for k_, v_ in zip(("V1", "V2", "V3", "V4", "V5"), (v1, v2, v3, v4, v5)): st[k_] += v_
            if not v2: print("V2FAIL", g6_encode(n, adj), [bin(Q[j]) for j in T], flush=True)
    print(st, flush=True)

if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
