"""Independent check of the 0/1 cone theorem. For each simplicial cone B of index above one on 0/1 vectors, a SAT solver
proposes sets W containing B. Each proposal is refuted by a lattice point it does not generate or by an explicit cover of B.
Unsatisfiable means that no set W is a counterexample. args: d shard shards"""
import sys, itertools, time
from fractions import Fraction as F
from functools import lru_cache
from pysat.solvers import Glucose4
d, sh, N = map(int, sys.argv[1:4]); control = len(sys.argv) > 4
vec = [tuple(v >> j & 1 for j in range(d)) for v in range(1 << d)]
@lru_cache(None)
def det(B):                                      # Laplace expansion along the first coordinate, rows are vectors
    def go(rows, cols):
        if not rows: return 1
        return sum((-1) ** i * go(rows[:i] + rows[i + 1:], cols[1:]) for i, v in enumerate(rows) if vec[v][cols[0]])
    return go(B, tuple(range(d)))
@lru_cache(None)
def coords(B, v):                                # Cramer: coordinates of v in B
    D = det(B); return tuple(F(det(B[:i] + (v,) + B[i + 1:]), D) for i in range(d))
@lru_cache(None)
def points(B):                                   # nonzero lattice points sum f_i b_i with 0 <= f_i < 1
    out = set(); top = [sum(vec[b][j] for b in B) for j in range(d)]
    D = det(B); unit = [coords(B, 1 << j) for j in range(d)]
    for h in itertools.product(*(range(t + 1) for t in top)):
        if any(h) and all(0 <= sum(h[j] * unit[j][i] for j in range(d)) < 1 for i in range(d)): out.add(h)
    assert len(out) == abs(D) - 1
    return sorted(out, key=sum)
def generated(h, W):
    seen = {h}; st = [h]
    while st:
        g = st.pop()
        if not any(g): return True
        for v in W:
            k = tuple(a - b for a, b in zip(g, vec[v]))
            if min(k) >= 0 and k not in seen: seen.add(k); st.append(k)
    return False
def cover(B, W):                                 # least fixpoint, returns the vectors used or None
    good = {}; todo = []
    for S in itertools.combinations(W, d):
        D = abs(det(S))
        if D == 1: good[S] = frozenset(S)
        elif D: todo.append(S)
    while B not in good:
        new = {}
        for S in todo:
            if S in good: continue
            for v in W:
                if v in S: continue
                u = coords(S, v); parts = [tuple(sorted(S[:i] + S[i + 1:] + (v,))) for i in range(d) if u[i] > 0]
                if parts and all(p in good for p in parts): new[S] = frozenset().union(*(good[p] for p in parts)) | set(S); break
        if not new: return None
        good.update(new)
    return good[B]
perms = list(itertools.permutations(range(d)))
pmap = [[sum(1 << p[j] for j in range(d) if v >> j & 1) for v in range(1 << d)] for p in perms]
classes = []; seen = set()
for S in itertools.combinations(range(1, 1 << d), d):
    if S not in seen and abs(det(S)) > 1:
        classes.append(S); seen.update(tuple(sorted(m[v] for v in S)) for m in pmap)
open_ = rounds = 0; t0 = time.time()
for B in classes[sh::N]:
    s = Glucose4(); s.set_phases([-v for v in range(1, 1 << d)]); [s.add_clause([b]) for b in B]
    while s.solve():
        rounds += 1; m = s.get_model(); W = tuple(v for v in range(1, 1 << d) if v <= len(m) and m[v - 1] > 0); hit = None
        C = None if len(W) > 16 else cover(B, W)
        if C: s.add_clause([-v for v in C if v not in B]); continue
        if not control:
            for S in itertools.chain([B], itertools.combinations(W, d)):
                if abs(det(S)) > 1:
                    hit = next(((S, h) for h in points(S) if not generated(h, W)), None)
                    if hit: break
        if hit:
            S, h = hit; s.add_clause([-v for v in S if v not in B] + [v for v in range(1, 1 << d) if v not in W and all(a <= b for a, b in zip(vec[v], h))]); continue
        C = C or cover(B, W)
        if C: s.add_clause([-v for v in C if v not in B]); continue
        open_ += 1; print("OPEN", B, W); break
    s.delete(); print(B, rounds, round(time.time() - t0, 1), file=sys.stderr, flush=True)
print(f"d={d} shard {sh}/{N}: {len(classes[sh::N])} of {len(classes)} classes, {rounds} proposals, open {open_}", flush=True)
