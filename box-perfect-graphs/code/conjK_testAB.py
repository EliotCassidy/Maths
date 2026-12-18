"""Test two intermediate claims on random K4-free perfect graphs.
 (B') for every odd clique cycle C with F_C nonempty and X covered: the cycle vector v' (Z-coords zeroed)
      is elementary in W_{F_C} = span(cl C) + span(e_Z)  <=>  cl(C) == C.   ('=>' direction is the claim)
 (A)  every full-support bad face F has an odd cycle C within T_F whose cycle vector is elementary in W_F."""
import sys, random
from conjK_lib import *

def elementary(Wrows, v):
    B = np.array(Wrows, float); r = np.linalg.matrix_rank(B)
    out = [j for j in range(len(v)) if abs(v[j]) < 1e-9]
    if not out: return r == 1
    return r - np.linalg.matrix_rank(B[:, out]) == 1

def cycle_vector(n, X, Cq):
    # order the cycle: K_i ∩ X = {x_i,x_{i+1}}
    Xs = set(X); rows = [set(v for v in range(n) if q >> v & 1) & Xs for q in Cq]
    order = [0]; cur = min(rows[0]); used = {0}
    # walk
    start = cur; v = np.zeros(n); sign = 1
    curv = next(iter(rows[0] - {cur})); v += np.array([(Cq[0] >> u) & 1 for u in range(n)])
    while True:
        nxt = [i for i in range(len(Cq)) if i not in used and curv in rows[i]]
        if not nxt: break
        i = nxt[0]; used.add(i); sign = -sign
        v += sign * np.array([(Cq[i] >> u) & 1 for u in range(n)])
        curv = next(iter(rows[i] - {curv}))
    assert len(used) == len(Cq)
    return v

def test_graph(n, adj, stats, tag):
    S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
    # (B')
    for X, C in odd_clique_cycles(n, adj, Q):
        face = [s for s in S if all(popcount(s & Q[c]) == 1 for c in C)]
        if not face: continue
        U = 0
        for s in face: U |= s
        if any(not (U >> x & 1) for x in X): continue
        cl = [j for j, q in enumerate(Q) if all(popcount(s & q) == 1 for s in face)]
        Z = [z for z in range(n) if not U >> z & 1]
        rows = [[(Q[j] >> u) & 1 for u in range(n)] for j in cl] + [[1 if u == z else 0 for u in range(n)] for z in Z]
        v = cycle_vector(n, X, [Q[c] for c in C])
        for z in Z: v[z] = 0
        el = elementary(rows, v)
        clean = (len(cl) == len(C))
        stats['B_cycles'] += 1
        if el != clean:
            stats['B_fail'] += 1
            print("BFAIL", tag, g6_encode(n, adj), X, C, "el", el, "clean", clean, flush=True)
    # (A)
    bad = bad_clique_faces(n, adj, first_only=False, S=S, Q=Q)
    for cl_, T in bad:
        stats['A_faces'] += 1
        rows = [[(Q[j] >> u) & 1 for u in range(n)] for j in T]
        ok = False
        for X, C in odd_cycles_in(n, [Q[j] for j in T]):
            v = cycle_vector(n, X, [Q[T[i]] for i in C])
            if elementary(rows, v): ok = True; break
        if not ok:
            stats['A_fail'] += 1
            print("AFAIL", tag, g6_encode(n, adj), [bin(Q[j]) for j in T], flush=True)

if __name__ == "__main__":
    seed = int(sys.argv[1]); N = int(sys.argv[2]); mode = sys.argv[3]
    random.seed(seed)
    mins = [l.split()[0] for m in (6, 8, 10) for l in open("../data/k4f_minimal_%d.txt" % m)]
    stats = dict(graphs=0, B_cycles=0, B_fail=0, A_faces=0, A_fail=0)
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
        stats['graphs'] += 1
        test_graph(n, adj, stats, mode)
    print(stats)
