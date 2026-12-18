"""Library for testing the Leaf Lemma on node x subtree incidence matrices of trees.
Rows = nodes of a tree T, columns = subtrees.  Functions to find mnTU submatrices,
compute Steiner tree T', leaves L, internal rows I, Steiner nodes Sigma, packings, etc."""
import itertools, random
import numpy as np
import networkx as nx
import sympy
from scipy.optimize import linprog

def rand_tree(n, rng):
    if n <= 2:
        return nx.path_graph(n)
    pr = [rng.randrange(n) for _ in range(n - 2)]
    return nx.from_prufer_sequence(pr)

def rand_subtree(T, rng, size):
    start = rng.randrange(T.number_of_nodes())
    S = {start}; front = set(T[start])
    while len(S) < size and front:
        v = rng.choice(sorted(front)); S.add(v); front |= set(T[v]); front -= S
    return frozenset(S)

def bad_minor(A, tmin=2, tmax=None):
    """Return (R,C) of a square submatrix with |det|>=2 of size in [tmin,tmax], smallest first, or None."""
    A = np.asarray(A, dtype=float); m, n = A.shape
    if tmax is None: tmax = min(m, n)
    for t in range(tmin, tmax + 1):
        Cs = list(itertools.combinations(range(n), t)); Ci = np.array(Cs)
        for R in itertools.combinations(range(m), t):
            sub = A[list(R)]
            blocks = sub[:, Ci].transpose(1, 0, 2)
            d = np.abs(np.linalg.det(blocks))
            idx = np.nonzero(d > 1.5)[0]
            if len(idx): return (R, Cs[idx[0]])
    return None

def is_tu(A):
    A = np.asarray(A)
    if A.size == 0: return True
    return bad_minor(A) is None

def shrink_to_mntu(M, R, C):
    R, C = list(R), list(C)
    while True:
        A = M[np.ix_(R, C)].astype(float); t = len(R)
        bm = bad_minor(A, 2, t - 1)
        if bm is None: return tuple(R), tuple(C)
        R = [R[i] for i in bm[0]]; C = [C[j] for j in bm[1]]

def steiner(T, rows):
    rows = list(rows); sub = {rows[0]}
    for b in rows[1:]: sub |= set(nx.shortest_path(T, rows[0], b))
    return T.subgraph(sub).copy()

def structure(T, rows):
    Tp = steiner(T, rows); rs = set(rows)
    L = [r for r in rows if Tp.degree(r) <= 1]
    I = [r for r in rows if Tp.degree(r) > 1]
    Sig = [v for v in Tp.nodes if v not in rs]
    return Tp, L, I, Sig

def packings(T, rows, subtrees):
    Tp, L, I, Sig = structure(T, rows)
    k = len(subtrees); nodes = set(Tp.nodes)
    st = [s & nodes for s in subtrees]
    res = []; Iset = set(I)
    def rec(j, used, chosen):
        if j == k:
            if Iset <= used:
                res.append((tuple(chosen), frozenset(l for l in L if l not in used)))
            return
        rec(j + 1, used, chosen)
        if not (st[j] & used):
            rec(j + 1, used | st[j], chosen + [j])
    rec(0, frozenset(), [])
    return res

def affine_dim(points):
    if not points: return -1
    P = sympy.Matrix([[x - y for x, y in zip(p, points[0])] for p in points])
    return P.rank()

def strict_lp(T, rows, subtrees):
    """max t s.t. y>=t, A_I y = 1, A_Sigma y <= 1-t, t<=1. Returns t* or None if infeasible."""
    Tp, L, I, Sig = structure(T, rows)
    k = len(subtrees)
    AI = np.array([[1 if i in s else 0 for s in subtrees] for i in I], dtype=float).reshape(len(I), k)
    AS = np.array([[1 if i in s else 0 for s in subtrees] for i in Sig], dtype=float).reshape(len(Sig), k)
    c = np.zeros(k + 1); c[-1] = -1
    Aub = []; bub = []
    for v in range(k):
        row = np.zeros(k + 1); row[v] = -1; row[-1] = 1; Aub.append(row); bub.append(0)
    for r in AS:
        row = np.zeros(k + 1); row[:k] = r; row[-1] = 1; Aub.append(row); bub.append(1)
    Aeq = np.hstack([AI, np.zeros((len(I), 1))]) if len(I) else None
    beq = np.ones(len(I)) if len(I) else None
    res = linprog(c, A_ub=np.array(Aub), b_ub=np.array(bub), A_eq=Aeq, b_eq=beq,
                  bounds=[(None, None)] * k + [(None, 1)], method="highs")
    if res.status != 0: return None
    return -res.fun

def matrix(rows, subtrees):
    return np.array([[1 if r in s else 0 for s in subtrees] for r in rows], dtype=int)

def locally_minimal(T, rows, subtrees, Mfull_cols=None):
    """Check the 'useful fact': for every leaf l, rows V(T')\\{l} restricted to S give a TU matrix."""
    Tp, L, I, Sig = structure(T, rows)
    nodes = list(Tp.nodes)
    for l in L:
        B = matrix([v for v in nodes if v != l], subtrees)
        if not is_tu(B): return False
    return True

def analyse(T, rows, subtrees, check_min=False):
    A = matrix(rows, subtrees)
    Tp, L, I, Sig = structure(T, rows)
    k = len(rows)
    P = packings(T, rows, subtrees)
    pts = [[1 if l in U else 0 for l in L] for (_, U) in P]
    dimspan = affine_dim(pts) if pts else -1
    t = strict_lp(T, rows, subtrees)
    cols_in = set(j for (Pp, _) in P for j in Pp)
    a = (len(cols_in) == k)
    b = all(any(not any(s in subtrees[j] for j in Pp) for (Pp, _) in P) for s in Sig)
    w = A.sum(axis=1); rp = {r: i for i, r in enumerate(rows)}
    deg = dict(Tp.degree())
    d = dict(k=k, nT=Tp.number_of_nodes(), L=len(L), I=len(I), Sig=len(Sig),
             wL=sorted(int(w[rp[l]]) for l in L), wI=sorted(int(w[rp[i]]) for i in I),
             npack=len(P), dimspan=dimspan, lemma=(dimspan == len(L)),
             E1=(t is not None and t > 1e-9), t=t, a=a, b=b,
             sigw=sorted(sum(1 for s in subtrees if x in s) for x in Sig),
             spider=(sum(1 for v in Tp if deg[v] > 2) <= 1))
    if check_min: d['locmin'] = locally_minimal(T, rows, subtrees)
    return d
