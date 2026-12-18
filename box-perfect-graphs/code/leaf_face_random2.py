"""Stress test of the face corollary on larger chordal graphs built from the collected mnTU instances
(data/leaf_inst_*.jsonl): vertices = the k columns + random extra subtrees + extra vertices making every node of T'
a maximal clique (either private, or a random subtree through the node).  Check dim F_A = n - k and odd vertex."""
import sys, json, random, itertools, numpy as np, networkx as nx, sympy
from leaf_face_check import stable_exact
rng = random.Random(int(sys.argv[1])); st = {}
def inc(k): st[k] = st.get(k, 0) + 1
lines = open(sys.argv[2]).readlines(); rng.shuffle(lines)
for line in lines[:int(sys.argv[3])]:
    d = json.loads(line); T = nx.Graph([tuple(e) for e in d['Tedges']]); rows = d['rows']
    locs = [frozenset(s) for s in d['subs']]; k = len(locs)
    nodes = list(T.nodes)
    def rsub():
        s = {rng.choice(nodes)}
        for _ in range(rng.randint(0, 3)):
            fr = set(w for v in s for w in T[v]) - s
            if fr: s.add(rng.choice(sorted(fr)))
        return frozenset(s)
    locs += [rsub() for _ in range(rng.randint(0, 3))]
    for x in nodes:
        Kx = frozenset(j for j, s in enumerate(locs) if x in s)
        if any(Kx <= frozenset(j for j, s in enumerate(locs) if y in s) for y in nodes if y != x):
            if rng.random() < 0.5: locs.append(frozenset([x]))
            else:
                s = {x}; cand = [y for y in T[x]]
                if cand and rng.random() < 0.7: s.add(rng.choice(cand))
                locs.append(frozenset(s))
    n = len(locs)
    G = nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((u, v) for u, v in itertools.combinations(range(n), 2) if locs[u] & locs[v])
    cl = set(frozenset(c) for c in nx.find_cliques(G))
    rowcl = [frozenset(j for j, s in enumerate(locs) if r in s) for r in rows]
    if not all(c in cl for c in rowcl): inc('rows not maximal cliques (skipped)'); continue
    pts = stable_exact(G, rowcl)
    vec = [[1 if v in P else 0 for v in range(n)] for P in pts]
    dd = sympy.Matrix([[a - b for a, b in zip(p, vec[0])] for p in vec]).rank() if vec else -1
    odd = any(sum(1 for c in rowcl if v in c) % 2 for v in range(n))
    inc(('dim ok', dd == n - k, 'odd vertex', odd, 'leaf lemma (R=L) held', d['lemma']))
print(sorted(st.items(), key=str))
