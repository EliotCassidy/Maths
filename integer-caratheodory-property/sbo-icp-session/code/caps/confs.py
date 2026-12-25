"""Detect planar configurations in a sparse code X (r-sets, pairwise distance >= 4):
pasch(X, r): 4 codewords C+L_i, |C| = r-3, L_i pairwise meeting in exactly 1 point, |union L_i| = 6.
fano(X, r): 7 codewords C+L_i with L_i the lines of a Fano plane on 7 points."""
import itertools
pc = lambda x: bin(x).count('1')

def planes(X, r):
    """group codewords by (r-3)-subsets C: returns dict C -> list of triples (bitmask x & ~C)"""
    G = {}
    for x in X:
        el = [i for i in range(x.bit_length()) if x >> i & 1]
        for T in itertools.combinations(el, 3):
            t = sum(1 << i for i in T)
            G.setdefault(x & ~t, []).append(t)
    return G

def pasch(X, r):
    for C, L in planes(X, r).items():
        if len(L) < 4: continue
        for Q in itertools.combinations(L, 4):
            if all(pc(a & b) == 1 for a, b in itertools.combinations(Q, 2)) and pc(Q[0] | Q[1] | Q[2] | Q[3]) == 6:
                return (C, Q)
    return None

def fano(X, r):
    for C, L in planes(X, r).items():
        if len(L) < 7: continue
        for Q in itertools.combinations(L, 7):
            U = 0
            for a in Q: U |= a
            if pc(U) == 7 and all(pc(a & b) == 1 for a, b in itertools.combinations(Q, 2)):
                return (C, Q)
    return None
