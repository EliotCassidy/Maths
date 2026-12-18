"""Check, for every matrix in a file:  (i) minimal non-TU (independent check),
(ii) r(A) = 0 iff A^{-1}1 in {0,1}^m, (iii) r+(A) = max(3, wmax-1) (Conjecture 1),
(iv) feasible sizes form an interval [r+, m], (v) end-to-end verification of the
optimal extension (actual graph G, brute-force face dimension, perfection,
non-equimodularity)."""
import sys, itertools, json
from fractions import Fraction
from uncovered import packings
from solver import r_values, verify_result
from mntu import *

def feasible_sizes(A):
    m = len(A); fam = [U for _, U in packings(A)]; out = {}
    for r in range(m + 1):
        for R in itertools.combinations(range(m), r):
            Rs = set(R); pts = [[1 if i in U else 0 for i in R] for U in fam if U <= Rs]
            if pts and affine_dim_exact(pts) == r: out[r] = R; break
    return out

fn = sys.argv[1]; lim = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
stats = {}; bad = []
for idx, line in enumerate(open(fn)):
    if idx >= lim: break
    A = [list(r) for r in parse_line(line)]; m = len(A)
    assert is_minimally_nonTU(A)
    n, E = column_graph(A); pf = is_perfect(n, E)
    wmax = max(map(sum, A)); pred = max(3, wmax - 1)
    Ainv = inverse_frac(A); assert all(abs(x) == Fraction(1, 2) for r in Ainv for x in r)
    exact = all(sum(r) in (0, 1) for r in Ainv)   # A^{-1}1 entries
    if pf:
        fs = feasible_sizes(A)
        rplus = min(k for k in fs if k > 0); r0 = 0 in fs
        interval = sorted(k for k in fs if k > 0) == list(range(rplus, m + 1))
        R = fs[rplus]; H = sorted(E)
    else:
        res = r_values(A); rplus = res["r_free"]; r0 = False; interval = None
        R = res["free_R"]; H = res["free_H"]
    ok_face, msg, eqm = verify_result(A, R, H)
    key = (m, pf, wmax, r0, rplus, interval, ok_face, eqm)
    stats[key] = stats.get(key, 0) + 1
    if rplus != pred or r0 != exact or not ok_face or eqm: bad.append((line.strip(), key))
for k, v in sorted(stats.items(), key=str):
    print("m=%d GApf=%s wmax=%d exactcover(r=0)=%s r+=%s interval=%s verified=%s equimodular=%s : %d" % (*k, v))
print("violations of Conjecture 1 / checks:", len(bad))
for b in bad[:10]: print(b)
