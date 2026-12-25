"""w9 helpers: random paving matroids, partition matroids, common-base vertex sets, SBO check, menus."""
import sys, random, itertools, os
sys.path.insert(0, '/Users/cassidy/Documents/Maths/sbo-icp-session/code/general')
from gpoly import *
from sbolib import sbo
pc = lambda x: bin(x).count('1')

def paving_bases(n, r, hyps):
    """bases of the paving matroid of rank r on n elements whose big hyperplanes are hyps (bitmasks, size>=r,
    pairwise |H cap H'| <= r-2)."""
    out = []
    for S in itertools.combinations(range(n), r):
        s = sum(1 << i for i in S)
        if not any(s & h == s for h in hyps): out.append(s)
    return out

def random_paving(n, r, rng, tries=30, sizes=None, sparse=False):
    hyps = []
    for _ in range(tries):
        k = r if sparse else rng.choice(sizes or [r, r, r, r + 1, r + 1, r + 2])
        if k > n - 1: continue
        h = sum(1 << i for i in rng.sample(range(n), k))
        if all(pc(h & g) <= r - 2 for g in hyps): hyps.append(h)
    return hyps

def partition_bases(blocks, caps, n):
    out = []
    for S in itertools.combinations(range(n), sum(caps)):
        s = sum(1 << i for i in S)
        if all(pc(s & b) == c for b, c in zip(blocks, caps)): out.append(s)
    return out

def random_partition(n, r, rng, minb=2):
    """random partition of range(n) into blocks with capacities summing to r, each 1<=c<|S|"""
    for _ in range(1000):
        m = rng.randint(1, r)
        perm = list(range(n)); rng.shuffle(perm)
        cuts = sorted(rng.sample(range(1, n), m - 1)) if m > 1 else []
        parts = [perm[a:b] for a, b in zip([0] + cuts, cuts + [n])]
        if any(len(p) < minb for p in parts): continue
        # capacities
        caps = [1] * m
        rest = r - m
        ok = True
        for _ in range(rest):
            cand = [i for i in range(m) if caps[i] < len(parts[i]) - 1]
            if not cand: ok = False; break
            caps[rng.choice(cand)] += 1
        if not ok: continue
        return [sum(1 << i for i in p) for p in parts], caps
    return None

def common(B1, B2, n):
    C = sorted(set(B1) & set(B2))
    return C, [tuple((b >> i) & 1 for i in range(n)) for b in C]

def rank_fn(B, n):
    r = [0] * (1 << n)
    for S in range(1 << n): r[S] = max(pc(b & S) for b in B)
    return r
