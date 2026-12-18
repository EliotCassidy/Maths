"""Analyse minimal non-box-perfect graphs: invariants, all bad faces, unit-vector-extension faces,
reverse splits / unfoldings.  Usage: python3 cens9_analyze.py OUT.jsonl g6 g6 ...   (or -f file)

Definitions used:
* bad face: face of STAB(G) cut out by maximal-clique equalities, lying in no x_v = 0, whose tight
  clique matrix (row basis) is not equimodular.  For a MINIMAL obstruction these are all bad faces.
* extension decomposition of a bad face: a row basis B (k tight cliques) and k columns C with
  |det B[:,C]| >= 2; the other columns are classified unit (col-sum 1 in B) / zero / W (weight >= 2).
  We require [A | U] (A = B[:,C], U = unit columns) itself non-equimodular, so that the badness is
  witnessed without W.  'pure' = no W and no zero column.
* split(H; v, X, Y): delete v, add non-adjacent x ~ X, y ~ Y with X, Y subsets of N_H(v).  Reverse search:
  non-adjacent x, y of G; H = G - x - y + v, N(v) = N(x) u N(y) u Z, Z arbitrary.
  'lemma' = H perfect, and for some bad face of H (clique rows only) with tight cliques T, the cliques of T
  meeting v all satisfy K-v in X or K-v in Y, these good cliques still have full face rank, and one good
  K0 containing v has K0-v in X n Y  (Split Lemma, special_graphs_REPORT Section 2).
* CGR unfolding: delete v, add x ~ X, y ~ Y, z ~ {x, y}, X u Y = N(v), no edges between X-Y and Y-X."""
import sys, json, itertools, subprocess, time
import numpy as np, networkx as nx
from cens9_lib import *
from special_fastbp import stable_masks, maximal_cliques, bad_clique_faces
from mntu import is_minimally_nonTU

# ---------------- canonical BP_k / PERF_k sets for k <= 8 ----------------
OBS = {6: ["EyuG"], 7: ["F@d^w"],
       8: [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]}


def build_levels():
    BP = {1: set(canon(["@"]))}; PF = {1: set(BP[1])}
    for k in range(2, 9):
        gs = subprocess.run(["nauty-geng", "-q", str(k)], capture_output=True, text=True).stdout.split()
        cg = canon(gs); obs = set(canon(OBS.get(k, [])))
        bad = set(canon([cycle_g6(k), cycle_g6(k, True)])) if k >= 5 and k % 2 else set()
        dels = [g6_encode(*delete(*g6_decode(s), v)) for s in gs for v in range(k)]
        cd = canon(dels)
        BP[k] = set(); PF[k] = set()
        for i in range(len(gs)):
            if cg[i] in bad: continue
            if all(cd[i * k + v] in PF[k - 1] for v in range(k)): PF[k].add(cg[i])
            if all(cd[i * k + v] in BP[k - 1] for v in range(k)) and cg[i] not in obs: BP[k].add(cg[i])
    return BP, PF


# ---------------- linear algebra ----------------
def idet(M):
    M = np.asarray(M, dtype=float)
    return 0 if M.shape[0] == 0 else int(round(np.linalg.det(M)))


def minor_vals(B):
    B = np.asarray(B); r, n = B.shape
    vals = set()
    for C in itertools.combinations(range(n), r):
        d = abs(idet(B[:, C]))
        if d: vals.add(d)
    return vals


def row_basis_idx(M):
    idx = []; cur = np.zeros((0, M.shape[1]))
    for i, r in enumerate(M):
        t = np.vstack([cur, r])
        if np.linalg.matrix_rank(t) > len(cur): cur = t; idx.append(i)
    return idx


# ---------------- faces ----------------
def popc(x): return bin(x).count("1")


def bad_faces(n, adj):
    S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
    faces = bad_clique_faces(n, adj, first_only=False)
    out = []
    for cl, T in faces:
        verts = [S[i] for i in range(len(S)) if cl >> i & 1]
        M = np.array([[(Q[c] >> v) & 1 for v in range(n)] for c in T], dtype=int)
        rb = row_basis_idx(M); k = len(rb)
        out.append(dict(stable=verts, cliques=[Q[c] for c in T], M=M, rank=k, dim=n - k,
                        nverts=len(verts), simplex=(len(verts) == n - k + 1),
                        minors=sorted(minor_vals(M[rb]))))
    return out


def face_type(n, verts):
    """membership classes of graph vertices modulo complement, minus constants; returns (multiplicities sorted,
    canonical class set if #verts <= 7)"""
    m = len(verts)
    cols = []
    for v in range(n):
        c = tuple((s >> v) & 1 for s in verts)
        cc = tuple(1 - x for x in c)
        c = min(c, cc)
        if any(c): cols.append(c)
    mult = {}
    for c in cols: mult[c] = mult.get(c, 0) + 1
    canon_t = None
    if m <= 7:
        for p in itertools.permutations(range(m)):
            T = []
            for c in mult:
                d = tuple(c[i] for i in p); dc = tuple(1 - x for x in d)
                T.append((min(d, dc), mult[c]))
            T = tuple(sorted(T))
            if canon_t is None or T < canon_t: canon_t = T
    return sorted(mult.values(), reverse=True), canon_t


def extension_search(n, f, max_rowsets=20000):
    """best extension decomposition of bad face f: minimise (#W, #zero); report det, mnTU."""
    M = f["M"]; k = f["rank"]; T = len(M)
    best = None; cnt = 0
    det2_pure = False; mntu_pure = False
    for R in itertools.combinations(range(T), k):
        cnt += 1
        if cnt > max_rowsets: break
        B = M[list(R)]
        if np.linalg.matrix_rank(B) < k: continue
        cs = B.sum(axis=0)
        for C in itertools.combinations(range(n), k):
            A = B[:, C]; d = abs(idet(A))
            if d < 2: continue
            rest = [j for j in range(n) if j not in C]
            U = [j for j in rest if cs[j] == 1]; Z = [j for j in rest if cs[j] == 0]; W = [j for j in rest if cs[j] >= 2]
            if len(minor_vals(B[:, list(C) + U])) < 2: continue
            key = (len(W), len(Z), 0 if d == 2 else 1)
            if best is None or key < best[0]:
                best = (key, dict(rows=[int(R_) for R_ in R], cols=list(C), det=d, units=U, zeros=Z, W=W,
                                  W_weights=[int(cs[j]) for j in W]))
            if not W and not Z:
                if d == 2: det2_pure = True
                if is_minimally_nonTU(A.tolist()): mntu_pure = True
    res = dict(rowsets_scanned=min(cnt, max_rowsets), truncated=cnt > max_rowsets)
    if best:
        res.update(best[1]); res["minW"] = best[0][0]; res["minZ"] = best[0][1]
    else:
        res["minW"] = None
    res["pure_det2"] = det2_pure; res["pure_mntu"] = mntu_pure
    return res


# ---------------- reverse operations ----------------
def reverse_splits(n, adj, BP, PF, need_lemma=True):
    """all (x, y, Nv) with H = G - x - y + v perfect non-box-perfect; plus lemma check."""
    full = (1 << n) - 1
    cands = []
    for x in range(n):
        for y in range(x + 1, n):
            if adj[x] >> y & 1: continue
            rest = [u for u in range(n) if u not in (x, y)]
            XY = (adj[x] | adj[y]) & ~((1 << x) | (1 << y))
            free = [u for u in rest if not XY >> u & 1]
            for r in range(len(free) + 1):
                for Zs in itertools.combinations(free, r):
                    Nv = XY | sum(1 << u for u in Zs)
                    # H on vertices rest + v (v = last)
                    m, hadj = induced(n, adj, rest)
                    pos = {u: i for i, u in enumerate(rest)}
                    hadj = hadj + [0]
                    for u in rest:
                        if Nv >> u & 1: hadj[pos[u]] |= 1 << (n - 2); hadj[n - 2] |= 1 << pos[u]
                    cands.append((x, y, Nv, g6_encode(n - 1, hadj), pos))
    cg = canon([c[3] for c in cands])
    hits = []
    for (x, y, Nv, s, pos), c in zip(cands, cg):
        if c in PF[n - 1] and c not in BP[n - 1]:
            hits.append(dict(x=x, y=y, Nv=[u for u in range(n) if Nv >> u & 1], H=c, Hg6=s, pos=pos))
    if need_lemma:
        cache = {}
        for h in hits:
            m, hadj = g6_decode(h["Hg6"])
            if h["Hg6"] not in cache:
                cache[h["Hg6"]] = all_bad_faces_any(m, hadj)
            v = m - 1
            X = sum(1 << h["pos"][u] for u in range(n) if adj[h["x"]] >> u & 1)
            Y = sum(1 << h["pos"][u] for u in range(n) if adj[h["y"]] >> u & 1)
            h["lemma"] = any(split_lemma_ok(m, F, v, X, Y) for F in cache[h["Hg6"]])
    return hits


def all_bad_faces_any(n, adj):
    """bad faces of STAB(H) (H possibly non-minimal) cut out by clique equalities only (no x_v=0 needed in
    the description, i.e. clique rows have full face rank); returned as lists of tight clique masks + rank."""
    S = stable_masks(n, adj); Q = maximal_cliques(n, adj)
    nS = len(S)
    tight = []
    for q in Q:
        b = 0
        for i, s in enumerate(S):
            if popc(s & q) == 1: b |= 1 << i
        tight.append(b)
    full = (1 << nS) - 1; seen = set(); out = []; stack = list(tight)
    while stack:
        vs = stack.pop()
        Tt = [c for c in range(len(Q)) if tight[c] & vs == vs]
        cl = full
        for c in Tt: cl &= tight[c]
        if cl in seen: continue
        seen.add(cl)
        verts = [S[i] for i in range(nS) if cl >> i & 1]
        M = np.array([[(Q[c] >> v) & 1 for v in range(n)] for c in Tt], dtype=int)
        rb = row_basis_idx(M); k = len(rb)
        P = np.array([[(s >> v) & 1 for v in range(n)] for s in verts])
        dimF = np.linalg.matrix_rank(P[1:] - P[0]) if len(P) > 1 else 0
        if dimF == n - k and k < n and len(minor_vals(M[rb])) > 1:
            out.append(([Q[c] for c in Tt], k))
        for c in range(len(Q)):
            if c in Tt: continue
            sub = cl & tight[c]
            if sub and sub != cl and sub not in seen: stack.append(sub)
    return out


def split_lemma_ok(n, F, v, X, Y):
    Ts, k = F
    good = []; K0ok = False
    for K in Ts:
        if K >> v & 1:
            R = K & ~(1 << v)
            if R & ~X == 0 or R & ~Y == 0:
                good.append(K)
        else:
            good.append(K)
    M = np.array([[(K >> u) & 1 for u in range(n)] for K in good], dtype=int).reshape(len(good), n)
    if len(good) == 0 or np.linalg.matrix_rank(M) < k: return False
    return any((K >> v & 1) and (K & ~(1 << v)) & ~(X & Y) == 0 for K in good)


def reverse_unfoldings(n, adj, BP, PF):
    hits = []; cands = []
    for z in range(n):
        if popc(adj[z]) != 2: continue
        x, y = [u for u in range(n) if adj[z] >> u & 1]
        if adj[x] >> y & 1: continue
        X = adj[x] & ~(1 << z); Y = adj[y] & ~(1 << z)
        if X >> y & 1 or Y >> x & 1: continue
        strict = not any(adj[a] & (Y & ~X) for a in range(n) if (X & ~Y) >> a & 1)
        rest = [u for u in range(n) if u not in (x, y, z)]
        m, hadj = induced(n, adj, rest); pos = {u: i for i, u in enumerate(rest)}
        hadj = hadj + [0]
        for u in rest:
            if (X | Y) >> u & 1: hadj[pos[u]] |= 1 << m; hadj[m] |= 1 << pos[u]
        cands.append((z, x, y, strict, g6_encode(m + 1, hadj)))
    cg = canon([c[4] for c in cands])
    for (z, x, y, strict, s), c in zip(cands, cg):
        nbp = c in PF[n - 2] and c not in BP[n - 2]
        hits.append(dict(z=z, x=x, y=y, strict_CGR=strict, H=c, H_nonboxperfect=nbp))
    return hits


def analyse(s, BP, PF):
    n, adj = g6_decode(s); G = to_nx(n, adj)
    Q = maximal_cliques(n, adj)
    simp = [v for v in range(n) if all(adj[a] >> b & 1 for a in range(n) for b in range(n)
                                       if a < b and adj[v] >> a & 1 and adj[v] >> b & 1)]
    chordal = nx.is_chordal(G); cochordal = nx.is_chordal(nx.complement(G))
    GM = nx.algorithms.isomorphism.GraphMatcher(G, G)
    aut = sum(1 for _ in GM.isomorphisms_iter())
    R = dict(g6=s, canon=canon([s])[0], n=n, m=G.number_of_edges(), degrees=sorted((d for _, d in G.degree()), reverse=True),
             chordal=chordal, split=chordal and cochordal, omega=max(popc(q) for q in Q), n_maxcliques=len(Q),
             simplicial=len(simp), aut=aut)
    # clique matrix TU? (Cameron's sufficient condition must FAIL for an obstruction)
    BF = bad_faces(n, adj)
    R["n_bad_faces"] = len(BF)
    faces = []
    for f in BF:
        ft = face_type(n, f["stable"])
        ext = extension_search(n, f)
        cs = f["M"].sum(axis=0)
        faces.append(dict(rank=f["rank"], dim=f["dim"], nverts=f["nverts"], simplex=f["simplex"], n_tight=len(f["M"]),
                          minors=f["minors"], class_mult=ft[0], type=ft[1],
                          tight=[[v for v in range(n) if q >> v & 1] for q in f["cliques"]],
                          stable=[[v for v in range(n) if t >> v & 1] for t in f["stable"]],
                          colsums=cs.tolist(), ext=ext))
    R["faces"] = faces
    R["unit_ext_any"] = any(fc["ext"]["minW"] == 0 and fc["ext"]["minZ"] == 0 for fc in faces)
    R["unit_ext_det2"] = any(fc["ext"]["pure_det2"] for fc in faces)
    R["unit_ext_mntu"] = any(fc["ext"]["pure_mntu"] for fc in faces)
    R["min_W"] = min((fc["ext"]["minW"] for fc in faces if fc["ext"]["minW"] is not None), default=None)
    if n >= 7:
        sp = reverse_splits(n, adj, BP, PF)
        R["splits"] = len(sp); R["splits_lemma"] = sum(h["lemma"] for h in sp)
        R["split_sources"] = sorted(set(h["H"] for h in sp))
        R["split_sources_lemma"] = sorted(set(h["H"] for h in sp if h["lemma"]))
        R["split_examples"] = [dict(x=h["x"], y=h["y"], Nv=h["Nv"], H=h["H"], lemma=h["lemma"]) for h in sp[:6]]
    else:
        R["splits"] = R["splits_lemma"] = 0; R["split_sources"] = R["split_sources_lemma"] = []
    if n >= 8:
        uf = reverse_unfoldings(n, adj, BP, PF)
        R["unfoldings"] = [u for u in uf if u["H_nonboxperfect"]]
        R["unfolding_strict"] = any(u["strict_CGR"] and u["H_nonboxperfect"] for u in uf)
    else:
        R["unfoldings"] = []; R["unfolding_strict"] = False
    return R


if __name__ == "__main__":
    out = sys.argv[1]
    args = sys.argv[2:]
    if args and args[0] == "-f":
        L = [l.split()[0] for l in open(args[1]) if l.strip() and not l.startswith("DONE")]
    else:
        L = args
    t0 = time.time()
    BP, PF = build_levels()
    print("levels built %.1fs" % (time.time() - t0), flush=True)
    with open(out, "w") as fo:
        for s in L:
            R = analyse(s, BP, PF)
            fo.write(json.dumps(R) + "\n"); fo.flush()
            print("%s n=%d bad=%d ext=%s det2=%s mntu=%s minW=%s split=%d/%d unf=%s %.0fs" % (
                s, R["n"], R["n_bad_faces"], R["unit_ext_any"], R["unit_ext_det2"], R["unit_ext_mntu"], R["min_W"],
                R["splits_lemma"], R["splits"], R["unfolding_strict"], time.time() - t0), flush=True)
