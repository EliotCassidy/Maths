import itertools, random, numpy as np
import splitlat as S, exist as X
names = ['a1','a2','a3','a4','b1','b2','b3','b4']
nb = "a1a2a3a4 a1a2a3b1 a1a2a3b2 a1a2a3b3 a1a2a3b4 a1a2b2b3 a1a2b2b4 a1a2b3b4 a1a3b2b3 a1a3b2b4 a1a3b3b4 a1a4b2b3 a1b1b2b3 a1b2b3b4 a2a3b2b3 a2a3b2b4 a2a3b3b4 a2a4b3b4 a2b1b3b4 a2b2b3b4 a3a4b1b2 a3b2b3b4".split()
nbm = set(sum(1 << names.index(s[i:i+2]) for i in (0,2,4,6)) for s in nb)
A = [sum(1 << i for i in c) for c in itertools.combinations(range(8), 4)]; A = [x for x in A if x not in nbm]
B = [sum(1 << (i + 4*s) for i, s in enumerate(ch)) for ch in itertools.product([0,1], repeat=4)]
# basis exchange + SBO brute force
bs = set(A)
def sbo_pair(X_, Y):
    d = [i for i in range(8) if X_ >> i & 1 and not Y >> i & 1]; c = [i for i in range(8) if Y >> i & 1 and not X_ >> i & 1]
    for perm in itertools.permutations(c):
        if all(((X_ & ~sum(1 << d[j] for j in sub)) | sum(1 << perm[j] for j in sub)) in bs for k in range(len(d)+1) for sub in itertools.combinations(range(len(d)), k)): return True
    return False
# NOTE: the one-sided test above was too weak; the strict two-sided SBO check (sbo_strict.py) is used instead.
from sbo_strict import is_sbo
print('#bases', len(A), 'SBO (strict)', is_sbo(A, 8))
C = [x for x in A if x in set(B)]; print('common', len(C))
n = 8; r1, r2 = S.ranks(A, n), S.ranks(B, n)
V = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
pa = [10/23, 25/43, 20/39, 24/37]; p = np.array(pa + [1 - z for z in pa])
rng = random.Random(1)
for e in range(8):
    res = [X.split_index(n, V, r1, r2, p, e, np.array([rng.gauss(0,1) for _ in range(n)])) for _ in range(20)]
    print(names[e], sorted(set(map(str, res))))
