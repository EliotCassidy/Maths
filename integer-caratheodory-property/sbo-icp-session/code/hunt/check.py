"""Exact check of hunt10.jsonl: nodes are SBO and primitive at the point, and the point lies in a saturated simplex of common bases.
An instance is a list of nodes on consecutive elements. Element e has value x_j (sign 0) or 1-x_j (sign 1), var[e] = [j, sign]."""
import json, os, sys
from fractions import Fraction as F
from math import lcm
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "../cells")); sys.dont_write_bytecode = True
from check import strong_fail, proper_cell
def saturated(V):                                # column operations: every pivot has to be a unit
    M = [list(v) for v in V]; n = len(M[0])
    for c in range(len(M)):
        while True:
            nz = [j for j in range(c, n) if M[c][j]]
            if not nz: return False
            p = min(nz, key=lambda j: abs(M[c][j]))
            for row in M: row[c], row[p] = row[p], row[c]
            for j in range(c + 1, n):
                q = M[c][j] // M[c][c]
                if q:
                    for row in M: row[j] -= q * row[c]
            if not any(M[c][c + 1:]): break
        if abs(M[c][c]) != 1: return False
    return True
assert not saturated([[1, 1, 1, 0], [1, 1, 0, 1], [1, 0, 1, 1], [1, 0, 0, 0]])        # index two
def local(var, off, n, x): return [1 - x[j] if s else x[j] for j, s in var[off:off + n]]
def integral(y): D = lcm(*(v.denominator for v in y)); return [int(v * D) for v in y], D
for l in open(os.path.join(here, "hunt10.jsonl")):
    d = json.loads(l); w = [F(v) for v in d["weights"]]; S = d["simplex"]; x = [F(v) for v in d["x"]]; q = [F(v) for v in d["primitive_x"]]; off = 0
    assert min(w) > 0 and sum(w) == 1 and all(sum(a * s[i] for a, s in zip(w, S)) == x[i] for i in range(len(x)))
    assert saturated([[1] + s for s in S])
    for n, r, B in d["nodes"]:
        BS = set(B); assert all(bin(b).count("1") == r for b in B) and strong_fail(BS, n) is None
        for s in S: assert sum(v << e for e, v in enumerate(local(d["var"], off, n, s))) in BS
        y, D = integral(local(d["var"], off, n, q)); assert proper_cell(n, r, B, y, D)[0] is None
        off += n
    print(d["name"], "ok")
