import random, splitlat as S
from collections import Counter
rng = random.Random(3); c = Counter()
for it in range(3000):
    n = rng.randint(3, 7); a = rng.randint(1, n - 1); b = rng.randint(1, n - a)
    def sat(k):  # random saturated rank-k lattice: kernel of random integer matrix
        rows = [[rng.randint(-2, 2) for _ in range(n)] for _ in range(n - k)]
        K = S.int_kernel(rows, n); return K if len(K) == k else None
    A, B = sat(a), sat(b)
    if not A or not B: continue
    i1 = S.index_of(A + B)
    if i1 is None: continue
    Ap, Bp = S.int_kernel(A, n), S.int_kernel(B, n)
    # A^perp + B^perp has full rank n when A cap B = 0; index of their sum in Z^n
    H, _, piv = S.echelon(Ap + Bp)
    d = 1
    for i in range(len(piv)): d *= abs(H[i][piv[i]])
    i2 = d if len(piv) == n else None
    c[(i1 == i2)] += 1
print(c)
