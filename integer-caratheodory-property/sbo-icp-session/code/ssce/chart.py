"""Unimodular coordinate chart (dim4_REPORT Lemma 1) for a 0/1 vertex set V in R^E:
find J, |J| = dim, with pi_J : Z^E ∩ aff -> Z^J bijective.  Also 0/±1-closedness test."""
import itertools
from gx import hnf_rows, bareiss, Poly
def chart(V):
    n = len(V[0]); D = [[a - b for a, b in zip(v, V[0])] for v in V[1:]]
    H = hnf_rows(D); k = len(H)
    if k == 0: return [], H
    for J in itertools.combinations(range(n), k):
        if abs(bareiss([[h[j] for j in J] for h in H])) == 1: return list(J), H
    return None, H
def project(V):
    J, H = chart(V)
    assert J is not None, 'no unimodular chart'
    return sorted(set(tuple(v[j] for j in J) for v in V)), J
def pm1_closed(V):
    """is V = {0,1}^d ∩ (all 0/±1 halfspaces valid on V)?"""
    d = len(V[0]); S = set(V); cube = list(itertools.product((0, 1), repeat=d))
    bad = [z for z in cube if z not in S]
    for a in itertools.product((-1, 0, 1), repeat=d):
        if not any(a): continue
        b = max(sum(x * y for x, y in zip(a, v)) for v in V)
        bad = [z for z in bad if sum(x * y for x, y in zip(a, z)) <= b]
        if not bad: return True, []
    return False, bad
def load_pair(fn):
    L = open(fn).read().split('\n'); n = int(L[0])
    def bl(s): w = list(map(int, s.split())); return w[0], w[2:2 + w[1]]
    r1, B1 = bl(L[1]); r2, B2 = bl(L[2])
    return n, B1, B2
def vec(b, n): return tuple((b >> i) & 1 for i in range(n))
