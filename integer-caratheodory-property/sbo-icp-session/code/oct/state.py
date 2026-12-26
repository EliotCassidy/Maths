"""Two affine planes. Exhaust all possible saturated side supports at p."""
from itertools import combinations, permutations, product, combinations_with_replacement
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")

E = set(range(9))
B = {frozenset(t) for t in combinations(E, 3)
     if sum(x % 3 for x in t) % 3 or sum(x // 3 for x in t) % 3}
assert len(B) == 72
# All binary choices across an ordered bijection include complementary choices.
for s, t in combinations(B, 2):
    assert all(any((s-{a}) | {b} in B for b in t-s) for a in s-t)
    assert any(all(frozenset(v) in B for v in product(*zip(s, order)))
               for order in permutations(t))

# Each node uses its own label 4 for the basepoint.
blocks = [[{2, 6, 8}, {1}, {3}, {4}, {0, 5, 7}],
          [{1}, {3}, {5}, {4}, {0, 2, 6, 7, 8}]]
w = [(6, 3, 1, 3, 3, 0, 1, 0, 1), (6, 3, 0, 3, 3, 3, 0, 0, 0)]

def determinant(a):
    if not a:
        return 1
    return sum((-1)**i * x * determinant([r[:i]+r[i+1:] for r in a[1:]])
               for i, x in enumerate(a[0]) if x)

def side(j, b):
    counts = tuple(len(b & c) for c in blocks[j])
    if max(counts) != 1 or counts[4] != 1:
        return None
    return tuple(x ^ j for x in counts[:4])

def saturated(vs):
    rows = [(1,)*len(vs)] + list(zip(*vs))
    rows = sorted(set(rows) - {(0,)*len(vs)})
    return gcd(*(determinant(m) for m in combinations(rows, len(vs)))) == 1

def vector(b):
    return tuple(int(i in b) for i in range(9))

def distributions(j):
    candidates = [b for b in B if side(j,b) and
                  all(x != 0 if i in b else x != 6 for i,x in enumerate(w[j]))]
    result = set()
    for seq in combinations_with_replacement(candidates, 6):
        if tuple(map(sum,zip(*map(vector,seq)))) != w[j]:
            continue
        if saturated(list(map(vector,set(seq)))):
            result.add(tuple(sorted(side(j,b) for b in seq)))
    return result

L, R = map(distributions, range(2))
print('saturated state distributions',len(L),len(R),'common',len(L & R))
assert L and R and not L & R
# One global simplex. Recover the right basis from the complementary state.
left = [{0,2,3}, {0,6,4}, {0,8,1}, {0,1,3}, {0,1,4}, {0,3,4}]
right = [{0} | {i for i,x in zip([1,3,5,4],side(0,b)) if not x} for b in left]
for j, seq in enumerate([left,right]):
    assert all(b in B for b in seq)
    assert tuple(map(sum,zip(*map(vector,seq)))) == w[j]
assert all(side(0,b)==side(1,c) for b,c in zip(left,right))
def drop(b):
    return vector(b)[:4]+vector(b)[5:]
assert saturated([drop(b)+drop(c) for b,c in zip(left,right)])
print("AG exchange and SBO, global saturated simplex verified")
