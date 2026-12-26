"""One three-summand example with 4, 7 and 7 crossing blocks."""
from itertools import combinations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ngam'))
from mlib import ag23, lines, saturated, affdim, partition
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'oct'))
from local import is_sbo

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(bases, n):
    sets = {frozenset(i for i in range(n) if b>>i&1) for b in bases}
    for x in sets:
        for y in sets:
            assert all(any((x-{a}) | {b} in sets for b in y-x) for a in x-y)
    assert is_sbo(sets)


plane = ag23()
L = set(plane) | {(a-1) | (1<<9) for a in plane if a&1}
long = lines(8, [tuple(map(int,t)) for t in ('0123','045','146','257','367')])
check(L,10)
check(plane,9)
check(long,8)
# Class {0,9} spans slots 0 and 3. Merging four blocks leaves six.
blocks = [[0,1,2,10],[3,4,19],[5,6,7,11],[8,9,20],
          [12,13,21],[14,15,22],[16,23,24],[17,25],[18,26]]
cuts = [sum(min(c)<b and max(c)>=b for c in blocks) for b in (10,19)]
cuts.insert(1, sum(any(10<=v<19 for v in c) and any(not 10<=v<19 for v in c)
                   for c in blocks))
assert cuts == [4,7,7]
R = {a<<10 | b<<19 for a in plane for b in long}
P = set(partition(blocks))
leftmask = (1<<10)-1
Q = {b for b in P if b & leftmask in L and b & ~leftmask in R}
merged = [10,11,19,20]
rest = R & set(partition([merged]+blocks[4:]))
left,right = [],[]
for c in blocks[:4]:
    group = [i for i in c if i<10]
    others = [i for i in c if i>=10]
    slots = [[i for i in b if i<10] for b in blocks[:4] if b!=c]
    left.append(sorted(L & set(partition(slots))))
    right.append(sorted(b for b in rest if any(b>>i&1 for i in others)))
assert {a|b for u,v in zip(left,right) for a in u for b in v} == Q
print("Crossings",cuts,"common bases",len(Q),"dimension",affdim(sorted(Q),27))

rng = Random(213)


def sample(parts):
    for _ in range(500):
        support = [rng.sample(part,2) for part in parts]
        if saturated(sum(support, []),27)[0]:
            return support
    raise RuntimeError("No saturated support sampled")


for trial in range(100):
    out = {}
    local = [0]*27
    for A,B in zip(sample(left), sample(right)):
        total = rng.randint(8,60)
        i,j = rng.randrange(1,total),rng.randrange(1,total)
        a,b = [i,total-i],[j,total-j]
        for side,vals in [(A,a),(B,b)]:
            for v,w in zip(side,vals):
                for h in range(27):
                    local[h] += w*(v>>h&1)
        i = j = 0
        while i<len(A) and j<len(B):
            w = min(a[i], b[j])
            out[A[i] | B[j]] = w
            a[i] -= w
            b[j] -= w
            i,j = i+(a[i]==0),j+(b[j]==0)
        assert not any(a+b)
    assert set(out)<=Q and saturated(list(out),27)[0]
    assert local == [sum(w*(v>>i&1) for v,w in out.items()) for i in range(27)]
print('100 exact forest gluings verified')
