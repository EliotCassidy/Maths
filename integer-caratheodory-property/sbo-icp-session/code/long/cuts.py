"""Exact example for the two-block cut, on 26 points with a four-point line."""
from itertools import combinations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'ngam'))
from mlib import ag23, lines, saturated, partition, affdim
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'oct'))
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
long = lines(8, [tuple(map(int,t)) for t in ('0123','045','146','257','367')])
check(plane, 9)
check(long, 8)
# The final two blocks cross the cut after the first plane.
blocks = [[0,1,2], [3,4,5], [9,10,18], [11,12,19], [13,20,21],
          [14,15,22], [16,23,24], [6,7,17], [8,25]]
L = set(plane)
R = {a | (b<<9) for a in plane for b in long}
P = set(partition(blocks))
Q = {b for b in P if b & 511 in L and b>>9 in R}
left = sorted(L & set(partition(blocks[:2]+[[6,7,8]])))
right = sorted(R & set(partition([[i-9 for i in c] for c in blocks[2:7]]+[[8,16]])))
states = [[b for b in left if bool(b>>8&1)==i] for i in range(2)]
partners = [[b for b in right if bool(b>>8&1)==i] for i in range(2)]
assert {x | (y<<9) for u,v in zip(states, partners) for x in u for y in v} == Q
print("Common bases", len(Q), "dimension", affdim(sorted(Q),26))

rng = Random(31)
def sample(parts, n):
    for _ in range(1000):
        support = [rng.sample(part, min(len(part), 3)) for part in parts]
        if saturated(sum(support, []), n)[0]:
            return support
    raise RuntimeError("No saturated support sampled")


def weights(length, total):
    points = [0]+sorted(rng.sample(range(1,total),length-1))+[total]
    return [b-a for a,b in zip(points,points[1:])]


for trial in range(100):
    out = {}
    local = [0]*26
    for A,B in zip(sample(states,9),sample(partners,17)):
        total = rng.randint(8,60)
        a,b = weights(len(A),total), weights(len(B),total)
        for side, vals, offset, n in [(A,a,0,9),(B,b,9,17)]:
            for v,w in zip(side,vals):
                for i in range(n):
                    local[i+offset] += w*(v>>i&1)
        i = j = 0
        while i<len(A) and j<len(B):
            w = min(a[i], b[j])
            out[A[i] | (B[j]<<9)] = w
            a[i] -= w
            b[j] -= w
            i,j = i+(a[i]==0),j+(b[j]==0)
        assert not any(a+b)
    assert set(out)<=Q and saturated(list(out),26)[0]
    assert local == [sum(w*(v>>i&1) for v,w in out.items()) for i in range(26)]
print('100 exact forest gluings verified')
