"""Classify the K4-free minimal obstructions (6 on 8 vertices, 80 on 10 vertices).
Output: ../data/k4f_classify_out.txt (one block per graph) and a summary."""
import itertools, sys, json
import numpy as np, networkx as nx
from pathlib import Path
from k4f_lib import *
from k4f_clean import clean_cycles
from k4f_verifyT import in_T
from k4f_analyze import holes
from mntu import is_perfect
DATA = str(Path(__file__).resolve().parents[1] / "data")

OBS = [l.split()[0] for f in ("cens9_small_obs.txt", "cens9_minimal9.txt") for l in open("%s/%s" % (DATA, f)) if l.strip()]
OBS_C = set(canon_batch(OBS))
GOOD = {m: set(open("%s/k4f_good_%d.txt" % (DATA, m)).read().split()) for m in range(3, 10)}


def edges_of(n, adj): return [(u, v) for u in range(n) for v in range(u + 1, n) if adj[u] >> v & 1]


def omega(n, adj): return max(len(c) for c in nx.find_cliques(to_nx(n, adj)))


def nonbp_batch(graphs):
    """graphs: list of (n, adj), n <= 9. Returns list of True (perfect & non-box-perfect) / False."""
    g6s = [g6_encode(n, a) for n, a in graphs]
    can = canon_batch(g6s)
    res = [None] * len(graphs); need = []
    for i, (n, a) in enumerate(graphs):
        if not is_perfect(n, edges_of(n, a)): res[i] = False; continue
        if omega(n, a) <= 3: res[i] = can[i] not in GOOD[n]; continue
        need.append(i)
    # graphs with K4: non-box-perfect iff they contain an induced obstruction on <= 9 vertices
    subs = []; owner = []
    for i in need:
        n, a = graphs[i]
        for k in range(6, n + 1):
            for S in itertools.combinations(range(n), k):
                subs.append(g6_encode(*induced_sub(n, a, list(S)))); owner.append(i)
    cs = canon_batch(subs)
    hit = set(owner[j] for j in range(len(cs)) if cs[j] in OBS_C)
    for i in need: res[i] = i in hit
    return res


def reverse_splits(n, adj):
    """H = G - x - y + v, x,y non-adjacent, N(v) = N(x) ∪ N(y) ∪ E for arbitrary E."""
    out = []
    for x, y in itertools.combinations(range(n), 2):
        if adj[x] >> y & 1: continue
        keep = [u for u in range(n) if u not in (x, y)]
        base = (adj[x] | adj[y]) & ~((1 << x) | (1 << y))
        rest = [u for u in keep if not base >> u & 1]
        for k in range(len(rest) + 1):
            for E in itertools.combinations(rest, k):
                Nv = base | sum(1 << u for u in E)
                m, a = induced_sub(n, adj, keep)
                idx = {u: i for i, u in enumerate(keep)}
                a = a + [0]
                for u in keep:
                    if Nv >> u & 1: a[idx[u]] |= 1 << (m); a[m] |= 1 << idx[u]
                out.append(((x, y, tuple(E)), (m + 1, a)))
    return out


def reverse_unfoldings(n, adj):
    """G = unfold(H; v): z of degree 2 with non-adjacent neighbours x, y; H = G - {x,y,z} + v, N(v) = (N(x) ∪ N(y)) - z."""
    out = []
    for z in range(n):
        if popcount(adj[z]) != 2: continue
        x, y = [u for u in range(n) if adj[z] >> u & 1]
        if adj[x] >> y & 1: continue
        X = adj[x] & ~(1 << z); Y = adj[y] & ~(1 << z)
        strict = not any(adj[a] >> b & 1 for a in range(n) if (X & ~Y) >> a & 1 for b in range(n) if (Y & ~X) >> b & 1)
        keep = [u for u in range(n) if u not in (x, y, z)]
        m, a = induced_sub(n, adj, keep); idx = {u: i for i, u in enumerate(keep)}; a = a + [0]
        for u in keep:
            if (X | Y) >> u & 1: a[idx[u]] |= 1 << m; a[m] |= 1 << idx[u]
        out.append(((x, y, z, strict), (m + 1, a)))
    return out


def unit_extension(n, adj, T, Q):
    """Does the tight system T have a row basis R with matrix [A | unit columns (| zero cols)], |det A| = 2?"""
    M = np.array([[(Q[c] >> v) & 1 for v in range(n)] for c in T])
    r = np.linalg.matrix_rank(M)
    found = []
    for R in itertools.combinations(range(len(T)), r):
        B = M[list(R)]
        if np.linalg.matrix_rank(B) < r: continue
        cs = B.sum(axis=0)
        nonunit = [v for v in range(n) if cs[v] >= 2]
        if len(nonunit) != r: continue
        d = abs(round(np.linalg.det(B[:, nonunit])))
        units = sorted(set(int(np.argmax(B[:, v])) for v in range(n) if cs[v] == 1))
        if d == 2: found.append((R, nonunit, len(units)))
    return found


def sigma(m):
    E = [(i, (i + 1) % m) for i in range(m)] + [(0, 2), (m, 0), (m, 1), (m + 1, 1), (m + 1, 2), (m + 2, 2), (m + 2, 3)]
    return from_edges(m + 3, E)


def zigzag(k, Nc):
    """path a1 b1 ... ak bk (indices 0..2k-1), w=2k ~ path, c=2k+1 ~ Nc (indices on path), p=2k+2 ~ a1,c ; q=2k+3 ~ bk,c"""
    P = 2 * k; w, c, p, q = P, P + 1, P + 2, P + 3
    E = [(i, i + 1) for i in range(P - 1)] + [(w, i) for i in range(P)] + [(c, i) for i in Nc] + [(p, 0), (p, c), (q, P - 1), (q, c)]
    return from_edges(P + 4, E)


def named():
    out = {"Sigma_5": sigma(5), "Sigma_7": sigma(7)}
    # k = 3 zigzag realisations (special report 4.1): N_c in path labels a1=0,b1=1,a2=2,b2=3,a3=4,b3=5
    pats = {"Z3[a1,b1,b3]": [0, 1, 5], "Z3[a1,b1,b2,b3]": [0, 1, 3, 5], "Z3[a1,b1,a2,b2,b3]": [0, 1, 2, 3, 5],
            "Z3[a1,b1,a2,a3,b3]": [0, 1, 2, 4, 5], "Z'3[path]": [0, 1, 2, 3, 4, 5], "Z3[a1,a2,a3,b3]": [0, 2, 4, 5]}
    for k_, v in pats.items(): out[k_] = zigzag(3, v)
    out["Z2"] = zigzag(2, [0, 2, 3]); out["Z'2"] = zigzag(2, [0, 1, 2, 3])
    names = list(out); cs = canon_batch([g6_encode(*out[k_]) for k_ in names])
    return dict(zip(cs, names))


def main():
    gl = [l.split()[0] for f in ("k4f_minimal_8.txt", "k4f_minimal_10.txt") for l in open("%s/%s" % (DATA, f)) if l.strip()]
    NAMES = named()
    canon = canon_batch(gl)
    fout = open("%s/k4f_classify_out.txt" % DATA, "w"); rows = []
    for s, cs in zip(gl, canon):
        n, adj = g6_decode(s)
        S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
        bad = bad_clique_faces(n, adj, first_only=False, S=S, Q=Q)
        faces = []
        for cl, T in bad:
            nv = popcount(cl)
            P = np.array([[(S[i] >> v) & 1 for v in range(n)] for i in range(len(S)) if cl >> i & 1])
            dim = int(np.linalg.matrix_rank(P[1:] - P[0]))
            ue = unit_extension(n, adj, T, Q)
            faces.append(dict(nverts=nv, dim=dim, ntight=len(T), rank=n - dim, unitext=bool(ue),
                              units=max((u for _, _, u in ue), default=0)))
        rs = reverse_splits(n, adj); ru = reverse_unfoldings(n, adj)
        nb_s = nonbp_batch([H for _, H in rs]) if rs else []
        nb_u = nonbp_batch([H for _, H in ru]) if ru else []
        splits = [rs[i][0] for i in range(len(rs)) if nb_s[i]]
        unf = [ru[i][0] for i in range(len(ru)) if nb_u[i]]
        cc = clean_cycles(n, adj)
        univ = any(popcount(adj[v]) == n - 1 for v in range(n))
        row = dict(g6=s, n=n, m=len(edges_of(n, adj)), name=NAMES.get(cs, ""), holes=holes(n, adj),
                   chordal=nx.is_chordal(to_nx(n, adj)), inT=in_T(n, adj), universal=univ,
                   nbad=len(bad), faces=faces, unitext=any(f["unitext"] for f in faces),
                   nsplit=len(splits), split_ex=splits[:1], nunfold=len(unf), unfold_ex=unf[:1],
                   unfold_strict=any(u[3] for u in unf), clean=bool(cc), clean_len=(len(cc[0][0]) if cc else 0))
        rows.append(row); fout.write(json.dumps(row) + "\n"); fout.flush()
        print(s, row["name"], "holes", row["holes"], "faces", [(f["dim"], f["nverts"], f["unitext"]) for f in faces],
              "split", len(splits), "unf", len(unf), "clean", row["clean_len"], flush=True)
    # summary
    ok = [r for r in rows if r["unitext"] or r["nsplit"] or r["nunfold"]]
    print("\nSUMMARY: %d graphs; unit-extension %d; reverse split %d; reverse unfolding %d; universal vertex %d; "
          "structure conj (op1 or op2) holds for %d; clean odd cycle %d; C4-free %d; simplex bad faces only %d" % (
          len(rows), sum(r["unitext"] for r in rows), sum(bool(r["nsplit"]) for r in rows), sum(bool(r["nunfold"]) for r in rows),
          sum(r["universal"] for r in rows), len(ok), sum(r["clean"] for r in rows), sum(4 not in r["holes"] for r in rows),
          sum(all(f["nverts"] == f["dim"] + 1 for f in r["faces"]) for r in rows)))
    print("exceptions to structure conjecture:", [r["g6"] for r in rows if r not in ok])


if __name__ == "__main__":
    main()
