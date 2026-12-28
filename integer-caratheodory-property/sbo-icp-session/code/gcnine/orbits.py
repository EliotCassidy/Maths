"""orbits.py CELLS PAIRS: independent check of the enumeration of relative labellings.
The number of double cosets Aut(A)\\S9/Aut(B) is sum_c a_c b_c z_c / (|Aut A| |Aut B|), where
a_c, b_c count automorphisms of cycle type c and z_c is the centralizer order.  Every pair
line of PAIRS must show that number of orbits, and no pair may be missing or repeated."""
import sys
from collections import Counter
from math import factorial, prod
N = 9
T = [x for x in range(512) if x.bit_count() == 4]
def cycles(p):
    seen, out = set(), []
    for i in range(N):
        k = 0
        while i not in seen: seen.add(i); i = p[i]; k += 1
        if k: out.append(k)
    return tuple(sorted(out))
def group(line):
    B = {x for x, c in zip(T, line) if c == '1'}
    # rank of a set, used to prune partial maps: images of placed elements keep all ranks
    r = [max((b & s).bit_count() for b in B) for s in range(512)]
    found = Counter()
    def rec(p, img):
        k = len(p)
        if k == N: found[cycles(p)] += 1; return
        for y in range(N):
            if y in p: continue
            new = img + [s | 1 << y for s in img]
            if all(r[new[s]] == r[s] for s in range(1 << k, 2 << k)): rec(p + [y], new)
    rec([], [0]); return found
def z(c): return prod(k ** m * factorial(m) for k, m in Counter(c).items())
cells = open(sys.argv[1]).read().split(); G = [group(c) for c in cells]; n = len(cells)
seen = set(); total = 0
for line in open(sys.argv[2]):
    if line.startswith('ALL'): continue
    i, j, orbits, thin, adaptive, failed = map(int, line.split()[:6])
    a, b = G[i], G[j]; num = sum(a[c] * b[c] * z(c) for c in a if c in b); den = sum(a.values()) * sum(b.values())
    assert num % den == 0 and num // den == orbits and failed == 0 and (i, j) not in seen, line
    seen.add((i, j)); total += orbits
full = len(seen) == n * (n + 1) // 2
print('labelled cells', sum(factorial(N) // sum(g.values()) for g in G), 'pairs checked', len(seen), 'of', n * (n + 1) // 2, 'orbits', total, 'COMPLETE' if full else 'INCOMPLETE')
