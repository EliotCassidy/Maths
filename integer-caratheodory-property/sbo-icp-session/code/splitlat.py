"""Test the split-lattice lemma for SBO pairs.

For p in P = B(M1) cap B(M2), element e with 0<p_e<1, take a vertex (q0,q1) of the
split polytope D(p) = {(q0,q1): (1-t)q0 + t q1 = p, q0 in F0, q1 in F1}, t = p_e.
Let G0, G1 be the minimal faces of F0, F1 containing q0, q1 and L_i = Z^E cap T(G_i).
The inductive weak-unimodular-cover proof needs L_0 + L_1 to be saturated in Z^E.
We record the index [Z^E cap (T0+T1) : L0 + L1].
"""
import sys, random
import numpy as np
from scipy.optimize import linprog

def echelon(M, track=False):
    """Integer row echelon form by unimodular row ops. Returns (H, U, pivots)."""
    M = [list(r) for r in M]
    R = len(M); C = len(M[0]) if R else 0
    U = [[int(i == j) for j in range(R)] for i in range(R)] if track else None
    row = 0; piv = []
    for col in range(C):
        if row >= R: break
        while True:
            nz = [i for i in range(row, R) if M[i][col] != 0]
            if not nz: break
            i0 = min(nz, key=lambda i: abs(M[i][col]))
            M[row], M[i0] = M[i0], M[row]
            if track: U[row], U[i0] = U[i0], U[row]
            done = True
            for i in range(row + 1, R):
                if M[i][col]:
                    q = M[i][col] // M[row][col]
                    M[i] = [a - q * b for a, b in zip(M[i], M[row])]
                    if track: U[i] = [a - q * b for a, b in zip(U[i], U[row])]
                    if M[i][col]: done = False
            if done: break
        if any(M[i][col] for i in range(row, R)):
            piv.append(col); row += 1
    return M, U, piv

def int_kernel(rows, n):
    """Saturated integer basis of {y in Z^n : rows . y = 0}."""
    if not rows: return [[int(i == j) for j in range(n)] for i in range(n)]
    CT = [[rows[k][i] for k in range(len(rows))] for i in range(n)]  # n x k
    H, U, piv = echelon(CT, track=True)
    return [U[i] for i in range(len(piv), n)]

def index_of(vecs):
    """[Z^n cap span : lattice gen by vecs] (vecs linearly independent), else None."""
    if not vecs: return 1
    n = len(vecs[0]); m = len(vecs)
    Y = [[vecs[j][i] for j in range(m)] for i in range(n)]
    H, _, piv = echelon(Y)
    if len(piv) < m: return None
    d = 1
    for i in range(m): d *= abs(H[i][i])
    return d

def ranks(bases, n):
    S = np.arange(1 << n, dtype=np.int64)
    r = np.zeros(1 << n, dtype=np.int64)
    pc = np.array([bin(i).count('1') for i in range(1 << n)], dtype=np.int64)
    for B in bases:
        r = np.maximum(r, pc[S & B])
    return r

def tight_rows(q, e, n, r1, r2, contract):
    """Tight constraint rows (over coords E\\e, as length-n vectors with 0 at e)."""
    others = [i for i in range(n) if i != e]
    rows = []
    full = 0
    for i in others: full |= 1 << i
    # enumerate subsets of E\e
    sub = full
    masks = []
    while True:
        masks.append(sub)
        if sub == 0: break
        sub = (sub - 1) & full
    masks = np.array(masks, dtype=np.int64)
    bits = ((masks[:, None] >> np.arange(n)[None, :]) & 1).astype(float)
    qs = bits @ q
    for r in (r1, r2):
        rv = (r[masks | (1 << e)] - 1) if contract else r[masks]
        tight = np.abs(qs - rv) < 1e-7
        for m in masks[tight]:
            if m: rows.append([int((m >> i) & 1) for i in range(n)])
    for i in others:
        if q[i] < 1e-7:
            rows.append([int(j == i) for j in range(n)])
    rows.append([int(j == e) for j in range(n)])  # tangent has zero e-coordinate
    return rows

def test_pair(n, A, B, rng, samples):
    C = [x for x in A if x in set(B)]
    r1, r2 = ranks(A, n), ranks(B, n)
    V = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
    out = []
    for _ in range(samples):
        k = rng.randint(2, len(C))
        idx = rng.sample(range(len(C)), k)
        w = np.array([rng.random() for _ in idx]); w /= w.sum()
        p = (w[:, None] * V[idx]).sum(0)
        for e in range(n):
            t = p[e]
            if t < 1e-6 or t > 1 - 1e-6: continue
            i1 = [j for j in range(len(C)) if V[j, e] == 1]
            i0 = [j for j in range(len(C)) if V[j, e] == 0]
            n1, n0 = len(i1), len(i0)
            Aeq = np.zeros((n + 2, n1 + n0)); beq = np.zeros(n + 2)
            Aeq[:n, :n1] = t * V[i1].T; Aeq[:n, n1:] = (1 - t) * V[i0].T; beq[:n] = p
            Aeq[n, :n1] = 1; Aeq[n + 1, n1:] = 1; beq[n] = beq[n + 1] = 1
            cvec = np.array([rng.gauss(0, 1) for _ in range(n)])
            obj = np.concatenate([V[i1] @ cvec, np.zeros(n0)])
            res = linprog(obj, A_eq=Aeq, b_eq=beq, bounds=(0, None), method='highs')
            if res.status != 0: out.append(('lpfail', e)); continue
            q1 = V[i1].T @ res.x[:n1]; q0 = V[i0].T @ res.x[n1:]
            K1 = int_kernel(tight_rows(q1, e, n, r1, r2, True), n)
            K0 = int_kernel(tight_rows(q0, e, n, r1, r2, False), n)
            ix = index_of(K0 + K1)
            out.append((ix if ix is not None else 'nontransversal', e, len(K0), len(K1)))
    return out

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    samples = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    from collections import Counter
    tot = Counter(); worst = []
    for li, line in enumerate(open(sys.argv[1])):
        a = list(map(int, line.split()))
        n = a[0]; ka = a[1]; A = a[2:2 + ka]; kb = a[2 + ka]; B = a[3 + ka:3 + ka + kb]
        res = test_pair(n, A, B, rng, samples)
        c = Counter(r[0] for r in res); tot.update(c)
        bad = [r for r in res if r[0] != 1]
        if bad: worst.append((li, bad[:3]))
    print('index distribution:', dict(tot))
    print('pairs with index != 1:', len(worst))
    for w in worst[:10]: print(w)
