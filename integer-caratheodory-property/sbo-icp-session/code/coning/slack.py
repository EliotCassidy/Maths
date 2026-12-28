"""slack.py NAME|N R STRING: exact test of the slack condition for a connected matroid N.
Facets of B(N) are g>=0 with integral height g(v) at a base v. For p in the interior put
s = min of p_e and 1-p_e, attained at g. A base v is bad if min over facets f of f(p)/f(v) is
attained only at heights f(v)>=2. We show that p is never a convex combination of bad bases:
the bases with g(v)=1 have total weight s>0, so one of them occurs, and if all that occur were
bad, each would have a facet f with f(v)>=2 and f(p)<f(v)*s. Branch on these reasons. Every
leaf is an exact linear program over the weights, scaled to s=1, with a checked dual solution."""
import sys
from fractions import Fraction as Q
from itertools import combinations
NAMED = {'X7': (8, 3, "015 026 136 456 127 047 357"), 'X8': (8, 3, "014 025 135 126 346 037 247 567"),
         'Y8': (8, 4, "0126 0346 1356 0237 1347 1257 2467 0567"), 'P7': (7, 3, "014 025 135 126 346"),
         'K4': (6, 3, "013 024 125 345")}
def bases(arg):
    if arg[0] in NAMED:
        n, r, s = NAMED[arg[0]]; H = {frozenset(map(int, x)) for x in s.split()}
        return n, r, [frozenset(b) for b in combinations(range(n), r) if frozenset(b) not in H]
    n, r = int(arg[0]), int(arg[1]); F = [x for x in range(1 << n) if x.bit_count() == r]
    return n, r, [frozenset(e for e in range(n) if x >> e & 1) for x, c in zip(F, arg[2]) if c == '1']
def facets(n, r, B):
    """list of (name, heights at the bases); irredundant bounds only"""
    rk = {}
    for k in range(n + 1):
        for S in combinations(range(n), k): rk[frozenset(S)] = max(len(b & set(S)) for b in B)
    E = frozenset(range(n)); out = {}
    def conn(S, C=frozenset()):
        L = sorted(S)
        for k in range(1, len(L)):
            for A in combinations(L[1:], k):
                A = frozenset(A)
                if rk[A | C] - rk[C] + rk[(S - A) | C] - rk[C] == rk[S | C] - rk[C]: return False
        return True
    assert conn(E)
    for e in range(n): out[tuple(int(e in b) for b in B)] = ('x', e)
    for e in range(n): out.setdefault(tuple(int(e not in b) for b in B), ('1-x', e))
    for S in rk:
        if 1 < len(S) < n - 1 and all(rk[S | {e}] > rk[S] for e in E - S) and conn(S) and conn(E - S, S):
            out.setdefault(tuple(rk[S] - len(b & S) for b in B), ('r-x', tuple(sorted(S))))
    return [(m, h) for h, m in out.items()]
def solve(c, A, b, eq):
    """max c.w, rows A w <= b or = b (eq), w>=0, exact two-phase simplex with Bland's rule.
    Returns None if infeasible, else (value, w). Optimality or infeasibility is re-proved from
    the dual vector and the original data."""
    m, k = len(A), len(c); T = []; sl = [i for i in range(m) if not eq[i]]; pos = {i: k + j for j, i in enumerate(sl)}
    N = k + len(sl) + m; sgn = []
    for i in range(m):
        s = -1 if b[i] < 0 else 1; sgn.append(s); row = [Q(s * a) for a in A[i]] + [Q(0)] * (len(sl) + m) + [Q(s * b[i])]
        if not eq[i]: row[pos[i]] = Q(s)
        row[k + len(sl) + i] = Q(1); T.append(row)
    bs = [k + len(sl) + i for i in range(m)]
    def run(cost, lim):
        z = [-x for x in cost] + [Q(0)]
        for i in range(m):
            f = z[bs[i]]
            if f: z = [a - f * d for a, d in zip(z, T[i])]
        while True:
            j = next((j for j in range(lim) if z[j] < 0), None)
            if j is None: return z
            cand = [(T[i][-1] / T[i][j], bs[i], i) for i in range(m) if T[i][j] > 0]
            assert cand, 'unbounded'
            p = min(cand)[2]; q = T[p][j]; T[p] = [a / q for a in T[p]]
            for i in range(m):
                f = T[i][j]
                if i != p and f: T[i] = [a - f * d for a, d in zip(T[i], T[p])]
            f = z[j]; z = [a - f * d for a, d in zip(z, T[p])]; bs[p] = j
    z = run([Q(0)] * (k + len(sl)) + [Q(-1)] * m, k + len(sl))
    y = [(z[k + len(sl) + i] - 1) * sgn[i] for i in range(m)]       # dual of phase one
    if z[-1] < 0:
        assert all(eq[i] or y[i] >= 0 for i in range(m))
        assert all(sum(y[i] * A[i][j] for i in range(m)) >= 0 for j in range(k)) and sum(y[i] * b[i] for i in range(m)) < 0
        return None
    for i in range(m):                                              # drive artificials out
        if bs[i] >= k + len(sl):
            j = next((j for j in range(k + len(sl)) if T[i][j]), None)
            if j is None: continue
            q = T[i][j]; T[i] = [a / q for a in T[i]]
            for h in range(m):
                f = T[h][j]
                if h != i and f: T[h] = [a - f * d for a, d in zip(T[h], T[i])]
            bs[i] = j
    z = run([Q(x) for x in c] + [Q(0)] * (len(sl) + m), k + len(sl))
    w = [Q(0)] * N
    for i in range(m): w[bs[i]] = T[i][-1]
    y = [z[k + len(sl) + i] * sgn[i] for i in range(m)]
    assert all(eq[i] or y[i] >= 0 for i in range(m)) and all(sum(y[i] * A[i][j] for i in range(m)) >= c[j] for j in range(k))
    assert sum(y[i] * b[i] for i in range(m)) == z[-1] == sum(a * x for a, x in zip(c, w))
    return z[-1], w[:k]
def orbits(n, B):
    """representatives of the elements under the automorphism group"""
    S = set(B); deg = [sum(e in b for b in B) for e in range(n)]; rep = list(range(n))
    pair = {(e, f): sum(e in b and f in b for b in B) for e in range(n) for f in range(n)}
    def ext(m):
        k = len(m)
        if k == n: return all(frozenset(m[e] for e in b) in S for b in B)
        return any(ext(m + [y]) for y in range(n) if y not in m and deg[y] == deg[k] and all(pair[i, k] == pair[m[i], y] for i in range(k)))
    for e in range(n):
        for f in range(e):
            if rep[f] == f and deg[e] == deg[f]:
                # move e to the front by relabelling
                o = [f] + [x for x in range(n) if x != f]; T = {frozenset(o.index(x) for x in b) for b in B}
                D = [deg[x] for x in o]
                def go(m):
                    k = len(m)
                    if k == n: return all(frozenset(m[x] for x in b) in S for b in T)
                    return any(go(m + [y]) for y in range(n) if y not in m and deg[y] == D[k] and all(pair[o[i], o[k]] == pair[m[i], y] for i in range(k)))
                if go([e]): rep[e] = f; break
    return [e for e in range(n) if rep[e] == e]
def test(n, r, B, show=None, limit=10**9):
    """Branching: first on the relations f(p) < h*s for the possible reasons (f,h) of bases with
    g(v)=1, then, where that does not suffice, on complete reasons of single bases."""
    F = facets(n, r, B); reps = orbits(n, B); m = len(B)
    el = [i for i, (q, _) in enumerate(F) if q[0] != 'r-x']; big = [i for i, (_, h) in enumerate(F) if max(h) > 1]
    H = [h for _, h in F]; leaves = full = 0
    for g in el:
        if F[g][0][1] not in reps: continue
        Vg = [j for j in range(m) if H[g][j]]
        # state: rel[(f,h)] in {True: f(p)<h s, False: f(p)>=h s}, zero bases, complete reasons
        stack = [({}, frozenset(), ())]
        while stack:
            rel, zero, comp = stack.pop(); leaves += 1
            if leaves > limit: return None, leaves, full
            dead = set(zero)
            for j in Vg:
                R = [(i, H[i][j]) for i in big if H[i][j] >= 2]
                if all(rel.get(x) is False for x in R): dead.add(j)
            idx = [j for j in range(m) if j not in dead]
            A, b, eq = [[H[g][j] for j in idx] + [0]], [1], [True]
            def le(row, rhs, strict):
                A.append(row + [1 if strict else 0]); b.append(rhs); eq.append(False)
            for i in el:
                if i != g: le([-H[i][j] for j in idx], -1, False)
            for i in big: le([-H[i][j] for j in idx], 0, True)
            for (i, h), v in rel.items(): le([H[i][j] if v else -H[i][j] for j in idx], h if v else -h, v)
            for v, i in comp:                                   # f_i(p)/h < f_j(p) whenever f_j(v)=1
                for k in range(len(F)):
                    if H[k][v] == 1: le([H[i][j] - H[i][v] * H[k][j] for j in idx], 0, True)
            le([0] * len(idx), 1, True)
            sol = solve([0] * len(idx) + [1], A, b, eq)
            if sol is None or sol[0] <= 0: continue
            w = dict(zip(idx, sol[1])); val = [sum(H[i][j] * w[j] for j in idx) for i in range(len(F))]
            open_ = None
            for j in Vg:
                if not w.get(j): continue
                R = [(i, H[i][j]) for i in big if H[i][j] >= 2]
                if any(rel.get(x) for x in R): continue
                und = [x for x in R if x not in rel]
                x = min(und, key=lambda x: val[x[0]] / x[1]); open_ = x
                if val[x[0]] >= x[1]: break
            if open_:
                for v in (False, True): stack.append(({**rel, open_: v}, zero, comp))
                continue
            sup = [j for j in idx if w[j]]; done = {v for v, _ in comp}; pick = None
            for j in sup:
                if j in done: continue
                one = min(val[i] for i in range(len(F)) if H[i][j] == 1)
                R = [i for i in big if H[i][j] >= 2]
                if not any(val[i] < H[i][j] * one for i in R):
                    if pick is None or len(R) < len(pick[1]): pick = (j, R)
            if pick is None:
                if show: print('  open: g', F[g][0], 'point', [str(sum(w[j] for j in sup if e in B[j]) / sum(w[j] for j in sup)) for e in range(n)], 'bases', [''.join(map(str, sorted(B[j]))) for j in sup])
                return False, leaves, full
            full += 1; j, R = pick; stack.append((rel, zero | {j}, comp))
            for i in R: stack.append((rel, zero, comp + ((j, i),)))
    return True, leaves, full
if __name__ == '__main__':
    n, r, B = bases(sys.argv[1:]); F = facets(n, r, B)
    print(sys.argv[1], 'bases', len(B), 'facets', len(F), 'max height', max(max(h) for _, h in F), 'element orbits', orbits(n, B), flush=True)
    ok, leaves, full = test(n, r, B, True); print('SLACK CONDITION HOLDS' if ok else 'NOT PROVED', 'linear programs', leaves, 'splits on single bases', full)
