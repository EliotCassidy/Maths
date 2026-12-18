"""Sanity check of Theorem S: for every full-support clique-defined face F (bad or not) whose tight clique vectors
are linearly independent, every odd clique cycle C inside T_F is clean (cl(C) = C).  Also count, among all
full-support faces with an odd cycle in T_F, how many are simplicial."""
import sys, random
from conjK_lib import *

def all_fullsupport_faces(n, adj, S, Q):
    nS = len(S); nQ = len(Q)
    tight = []
    for q in Q:
        b = 0
        for i, s in enumerate(S):
            if popcount(s & q) == 1: b |= 1 << i
        tight.append(b)
    full = (1 << nS) - 1; allV = (1 << n) - 1
    seen = set(); out = []
    stack = [tight[c] for c in range(nQ)]
    while stack:
        vs = stack.pop()
        T = [c for c in range(nQ) if tight[c] & vs == vs]
        cl = full
        for c in T: cl &= tight[c]
        if cl in seen: continue
        seen.add(cl)
        U = 0; x = cl
        while x:
            b = x & -x; U |= S[b.bit_length() - 1]; x ^= b
        if U == allV: out.append((cl, T))
        for c in range(nQ):
            if c not in T:
                sub = cl & tight[c]
                if sub and sub not in seen: stack.append(sub)
    return out

random.seed(int(sys.argv[1])); N = int(sys.argv[2])
st = dict(graphs=0, faces=0, indep=0, indep_cyc=0, S_fail=0)
mins = [l.split()[0] for m in (6, 8, 10) for l in open("../data/k4f_minimal_%d.txt" % m)]
for it in range(N):
    if it % 2:
        n0, a0 = g6_decode(random.choice(mins[:7]))
        r = random_k4f_perfect_ext(n0, a0, random.randint(1, 3))
        if r is None: continue
        n, adj = r
    else:
        n = random.randint(7, 10)
        while True:
            p = random.uniform(0.25, 0.5)
            n, adj = from_edges(n, [(u, v) for u in range(n) for v in range(u+1, n) if random.random() < p])
            if is_connected(n, adj) and is_k4free(n, adj) and is_perfect(n, adj): break
    st['graphs'] += 1
    S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
    for cl, T in all_fullsupport_faces(n, adj, S, Q):
        st['faces'] += 1
        M = np.array([[(Q[j] >> u) & 1 for u in range(n)] for j in T], float)
        if np.linalg.matrix_rank(M) < len(T): continue
        st['indep'] += 1
        for X, C in odd_cycles_in(n, [Q[j] for j in T]):
            st['indep_cyc'] += 1
            if not is_clean(n, adj, X, tuple(sorted(T[i] for i in C)), S, Q):
                st['S_fail'] += 1; print("SFAIL", g6_encode(n, adj), flush=True)
print(st)
