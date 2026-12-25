import itertools, random, numpy as np
import splitlat as S, exist as X
# a_i = i (0..3), b_i = 4+i. Circuit-hyperplanes: {b1..b4} and (A - a_i) + b_i
CH = [0b11110000] + [(0b1111 & ~(1 << i)) | (1 << (4 + i)) for i in range(4)]
A = [sum(1 << i for i in c) for c in itertools.combinations(range(8), 4)]; A = [x for x in A if x not in CH]
B = [sum(1 << (i + 4*s) for i, s in enumerate(ch)) for ch in itertools.product([0,1], repeat=4)]
bs = set(A)
def ok(X_, Y):
    d = [i for i in range(8) if X_ >> i & 1 and not Y >> i & 1]; c = [i for i in range(8) if Y >> i & 1 and not X_ >> i & 1]
    return any(all(((X_ & ~sum(1 << d[j] for j in sub)) | sum(1 << perm[j] for j in sub)) in bs for k in range(len(d)+1) for sub in itertools.combinations(range(len(d)), k)) for perm in itertools.permutations(c))
# NOTE: the one-sided test above was too weak; the strict two-sided SBO check (sbo_strict.py) is used instead.
from sbo_strict import is_sbo
print('#bases', len(A), 'SBO (strict)', is_sbo(A, 8))
C = [x for x in A if x in set(B)]
print('common (a-part weights):', sorted(bin(x & 15).count('1') for x in C))
n = 8; r1, r2 = S.ranks(A, n), S.ranks(B, n); V = np.array([[(x >> i) & 1 for i in range(n)] for x in C], dtype=float)
pa = [37/77, 40/77, 4/7, 43/77]; p = np.array(pa + [1 - z for z in pa]); rng = random.Random(2)
for e in range(8):
    res = [X.split_index(n, V, r1, r2, p, e, np.array([rng.gauss(0,1) for _ in range(n)])) for _ in range(30)]
    print(e, sorted(set(map(str, res))))
