"""Stress test of the face corollary on random chordal graphs (intersection graphs of random subtrees, n up to ~14):
find mnTU submatrices A of the clique matrix (random sampling + shrinking), then check
dim F_A = n - k (F_A = stable sets meeting each row clique exactly once) and that some vertex meets an odd number of rows."""
import sys, random, itertools, numpy as np, networkx as nx, sympy
from leaf_lib import rand_tree, rand_subtree, shrink_to_mntu
from leaf_face_check import stable_exact
rng = random.Random(int(sys.argv[1])); st = {}
def inc(k): st[k] = st.get(k, 0) + 1
for it in range(int(sys.argv[2])):
    m = rng.randint(5, 10); T = rand_tree(m, rng)
    nv = rng.randint(6, 14)
    subs = [rand_subtree(T, rng, rng.randint(1, max(1, m // 2))) for _ in range(nv)]
    G = nx.Graph(); G.add_nodes_from(range(nv))
    G.add_edges_from((u, v) for u, v in itertools.combinations(range(nv), 2) if subs[u] & subs[v])
    if not nx.is_connected(G): continue
    cl = [frozenset(c) for c in nx.find_cliques(G)]
    B = np.array([[1 if v in c else 0 for v in range(nv)] for c in cl])
    found = set()
    if len(cl) < 3: continue
    for trial in range(60):
        t = rng.randint(3, min(len(cl), nv, 8))
        if t > len(cl): continue
        R = sorted(rng.sample(range(len(cl)), t)); C = sorted(rng.sample(range(nv), t))
        if abs(np.linalg.det(B[np.ix_(R, C)].astype(float))) < 1.5: continue
        found.add(shrink_to_mntu(B, R, C))
    for rows, S in found:
        k = len(rows)
        pts = stable_exact(G, [cl[r] for r in rows])
        vec = [[1 if v in P else 0 for v in range(nv)] for P in pts]
        d = sympy.Matrix([[a - b for a, b in zip(p, vec[0])] for p in vec]).rank() if vec else -1
        odd = any(sum(1 for r in rows if v in cl[r]) % 2 for v in range(nv))
        inc(('k', k, 'dim ok', d == nv - k, 'odd vertex', odd))
print(sorted(st.items(), key=str))
