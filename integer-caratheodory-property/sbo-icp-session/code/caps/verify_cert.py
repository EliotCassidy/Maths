"""Independent check (scipy HiGHS + exact Fractions, no z3) of abstract Lemmas A''' / B''' for a spec.
For each configuration: LP  max eps  s.t. a_i.p + eps <= b_i (strict constraints), block sums.  If eps* <= 0, take the
dual support I, solve exactly (Fractions) for y_I >= 0, z with  sum y_i a_i + sum z_j e_j = 0, sum y_i = 1  and check
sum y_i b_i + sum z_j c_j <= 0: an exact Farkas certificate that the strict system is infeasible.
usage: verify_cert.py spec [A|B|AB]"""
import sys, time, itertools, numpy as np
from fractions import Fraction as Fr
from scipy.optimize import linprog
sys.path.insert(0, '/Users/cassidy/Documents/Maths/sbo-icp-session/code/pavpart')
from plib import Inst, pc
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
which = sys.argv[2] if len(sys.argv) > 2 else 'AB'
inst = Inst(spec, []); B = inst.M2B; n = inst.n
blk = [next(j for j, b in enumerate(inst.blocks) if b >> e & 1) for e in range(n)]

def slack_form(x):  # s_x = sum_{e not in x} p_e - 1
    return [1 if not x >> e & 1 else 0 for e in range(n)], -1
def capture_rows(v, x):
    d = pc(v & ~x); a0, c0 = slack_form(x); rows = []
    for e in range(n):
        a = a0[:]
        if v >> e & 1: a[e] -= (d - 1); b = -c0            # s_x - (d-1) p_e < 0
        else: a[e] += (d - 1); b = (d - 1) - c0           # s_x - (d-1)(1-p_e) < 0
        rows.append((a, b))
    return rows
def system(kind, X):
    rows = []
    if kind == 'A':
        x, xp, w, u = X
        rows += capture_rows(w, x) + capture_rows(u, xp)
        for xx in (x, xp):
            a, c = slack_form(xx); rows.append(([-t for t in a], c))      # -s_x < 0  <=>  -sum p + 1 < 0
    else:
        x0, xx, w, u = X
        rows += capture_rows(w, xx) + capture_rows(u, xx)
        a, c = slack_form(x0); rows.append(([-t for t in a], c))          # s_x0 > 0
        a1, c1 = slack_form(xx); rows.append(([s - t for s, t in zip(a, a1)], 0))  # s_x0 - s_x <= 0 (non-strict)
    for e in range(n):
        rows.append(([-1 if i == e else 0 for i in range(n)], 0)); rows.append(([1 if i == e else 0 for i in range(n)], 1))
    return rows
def solve_exact(M, rhs):
    """least-norm-free: Gaussian elimination, returns one solution (free vars = 0) or None"""
    M = [[Fr(v) for v in r] + [Fr(b)] for r, b in zip(M, rhs)]; m = len(M); k = len(M[0]) - 1; piv = []; r = 0
    for c in range(k):
        p = next((i for i in range(r, m) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; inv = 1 / M[r][c]; M[r] = [t * inv for t in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    if any(all(t == 0 for t in M[i][:k]) and M[i][k] != 0 for i in range(m)): return None
    sol = [Fr(0)] * k
    for i, c in enumerate(piv): sol[c] = M[i][k]
    return sol
def check(kind, X):
    rows = system(kind, X); strict = len(rows) - (2 * n) - (1 if kind == 'B' else 0)
    nonstrict = {len(rows) - 2 * n - 1} if kind == 'B' else set()
    A_ub = [a + [0 if i in nonstrict else 1] for i, (a, b) in enumerate(rows)]; b_ub = [b for a, b in rows]
    A_eq = [[1 if blk[e] == j else 0 for e in range(n)] + [0] for j in range(len(spec))]; b_eq = [c for s, c in spec]
    res = linprog([0] * n + [-1], A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(None, None)] * n + [(None, 1)], method='highs')
    eps = -res.fun
    if eps > 1e-7: return 'feasible', eps
    y = -np.array(res.ineqlin.marginals)
    r1 = certify(rows, nonstrict, A_eq, b_eq, [i for i in range(len(rows)) if y[i] > 1e-10])
    if r1 == 'certified': return r1, eps
    # fallback: solve the dual LP directly with simplex (basic solution => independent support)
    ny = len(rows); ne = len(spec)
    Aeq2 = [[rows[i][0][e] for i in range(ny)] + [A_eq[j][e] for j in range(ne)] for e in range(n)]
    Aeq2.append([0 if i in nonstrict else 1 for i in range(ny)] + [0] * ne)
    beq2 = [0] * n + [1]
    cost = [rows[i][1] for i in range(ny)] + list(b_eq)
    res2 = linprog(cost, A_ub=[[-c for c in cost]], b_ub=[1], A_eq=Aeq2, b_eq=beq2, bounds=[(0, None)] * ny + [(None, None)] * ne, method='highs-ds')
    if res2.status != 0: return 'nocert-lp', eps
    I2 = [i for i in range(ny) if res2.x[i] > 1e-10]
    return certify(rows, nonstrict, A_eq, b_eq, I2) + '(fallback)', eps
def certify(rows, nonstrict, A_eq, b_eq, I):
    # unknowns: y_I (len I), z (len eq); equations: for each coordinate e: sum y_i a_ie + sum z_j E_je = 0 ; sum_{strict i} y_i = 1
    k = len(I) + len(spec)
    M = []; rhs = []
    for e in range(n):
        M.append([rows[i][0][e] for i in I] + [A_eq[j][e] for j in range(len(spec))]); rhs.append(0)
    M.append([0 if i in nonstrict else 1 for i in I] + [0] * len(spec)); rhs.append(1)
    sol = solve_exact(M, rhs)
    if sol is None: return 'nocert'
    yI, z = sol[:len(I)], sol[len(I):]
    if any(t < 0 for t in yI): return 'nocert-neg'
    val = sum(t * rows[i][1] for t, i in zip(yI, I)) + sum(zj * b_eq[j] for j, zj in enumerate(z))
    return ('certified' if val <= 0 else 'nocert-val')
t0 = time.time(); stats = {}
x = B[0]
if 'A' in which:
    for xp in B:
        if pc(x ^ xp) < 4: continue
        for w in B:
            if w in (x, xp) or pc(w & ~x) < 3: continue
            for u in B:
                if u & w or u in (x, xp) or pc(u & ~xp) < 3: continue
                r, eps = check('A', (x, xp, w, u)); stats[('A', r)] = stats.get(('A', r), 0) + 1
if 'B' in which:
    for xx in B:
        if pc(xx ^ x) < 4: continue
        for w in B:
            if pc(w & ~x) != 1 or pc(w & ~xx) < 3: continue
            for u in B:
                if u & w or u in (x, xx) or pc(u & ~xx) < 3: continue
                r, eps = check('B', (x, xx, w, u)); stats[('B', r)] = stats.get(('B', r), 0) + 1
print(spec, stats, 'time', int(time.time() - t0), flush=True)
