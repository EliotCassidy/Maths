"""Independent instance checks, a common witness and operation identities."""
from itertools import combinations, product
from pathlib import Path
import subprocess
import sys

from cells import E, M, L, masks, pc, permutation

sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "pavingnode"))
from check import strong

if not __debug__:
    raise RuntimeError("Enable assertions")


def cert(B):
    assert len(B)==153
    V = set(B)
    assert len(V)==len(B) and all(pc(v)==4 for v in V)
    # Downward closure instead of the rank generator in cells.py.
    independent = set()
    for b in B:
        t = b
        while t:
            independent.add(t)
            t = (t-1)&b
    rank = [0]*1024
    for v in range(1,1024):
        rank[v] = pc(v) if v in independent else max(
            rank[v ^ (1<<i)] for i in range(10) if v>>i&1)
    assert all(rank[s]+rank[E^s]-4 >= min(2,pc(s),10-pc(s)) for s in masks)
    tests = [V]
    for s in range(1,512):
        if not 2 <= pc(s) <= 8:
            continue
        levels = {}
        for v in V:
            levels.setdefault(pc(s&v),set()).add((s&v,v&~s))
        good = {k for k,P in levels.items() if
                len({a for a,b in P})*len({b for a,b in P})==len(P)}
        assert good!=set(levels)
        for k in sorted(good-{min(levels),max(levels)}):
            tests += [{v for v in V if pc(s&v)<=k}, {v for v in V if pc(s&v)>=k}]
    status = [strong(W) for W in tests]
    assert status[0] and len(tests)==13
    assert not any(a and b for a,b in zip(status[1::2],status[2::2]))
    inp = ''.join(f'10 {len(W)} '+' '.join(map(str,sorted(W)))+'\n' for W in tests)
    rows = subprocess.run([sys.argv[1]],input=inp,text=True,capture_output=True,
                          timeout=30,check=True).stdout.splitlines()
    assert len(rows)==len(tests)
    for W,row,ok in zip(tests,rows,status):
        assert row.startswith(f'n 10 bases {len(W)} matroid 1 SBO {int(ok)} pairs {len(W)*(len(W)-1)//2} bad ')
    print('3-connected, 11628 base pairs, no product, six interior levels, no SBO split')
    return rank


A = cert(M)
B = cert(L)
assert len(set(M)&set(L))==113
target = [43]*9+[10]


def mask(s):
    return sum(1<<int(i) for i in s)


def cut(R,order):
    f = lambda v:sum(1<<j for i,j in enumerate(order) if v>>i&1)
    S = f(127)
    assert R[S]==3
    assert all(R[f(v)]==2 for v in range(128) if pc(v)==2)
    assert {v for v in range(128) if pc(v)==3 and R[f(v)]==2}=={
        mask(s) for s in '014 025 135 126 346'.split()}
    def score(v):
        return sum(a for i,a in enumerate(target) if v>>i&1)-100*R[v]
    assert score(S)==1 and max(score(v) for v in masks if v!=S)==0
    assert R[E^S]==3 and R[E]==4
    print('P7 flat',S,'unique maximum 1/100, complementary count 96/100')
    return S


S,T = cut(A,range(10)),cut(B,permutation)
assert (S,T)==(127,508)
assert 3*42>100 and 5*42>200


def det(A):
    if not A:
        return 1
    return sum(x*(-1)**i*det([r[:i]+r[i+1:] for r in A[1:]])
               for i,x in enumerate(A[0]) if x)


V = [76,277,226,588,169,285,282]
w = [4,28,29,10,14,1,14]
assert sum(w)==100 and all(a>0 for a in w)
assert [sum(a for a,v in zip(w,V) if v>>i&1) for i in range(10)]==target
d = det([[v>>i&1 for v in V] for i in [0,1,2,3,4,9]]+[[1]*7])
assert abs(d)==1
for v in V:
    a = pc(v)-A[v]
    h = 4-A[v]
    assert a==pc(v)-B[v]==pc(v&S)-3==pc(v&T)-3
    assert a+h<=1
    # Delete one selected C bit for a and add one D bit for h.
    # In paired padding switch one cross pair exactly when a+h is one.
    assert pc(v)-4==a-h
    assert a+h==pc(v)-A[v]+4-B[v]
assert sum(a*(pc(v)-A[v]) for a,v in zip(w,V))==1
assert sum(a*(4-A[v]) for a,v in zip(w,V))==4
print('113 common bases, degree 100 support 7 determinant', d, 'direct deficits 1 4, paired cost 5')


def operations():
    # All rank functions of labelled matroids on 3 points by basis exchange.
    count = cases = 0
    for r in range(4):
        choices = [v for v in range(8) if pc(v)==r]
        for j in range(1,1<<len(choices)):
            U = {v for i,v in enumerate(choices) if j>>i&1}
            if not all(any((u ^ x ^ y) in U for y in (1,2,4) if v&~u&y)
                       for u,v in product(U,repeat=2) for x in (1,2,4) if u&~v&x):
                continue
            count += 1
            R = [max(pc(u&v) for u in U) for v in range(8)]
            dual = [pc(v)-r+R[7^v] for v in range(8)]
            for z in product(range(5),repeat=3):
                def excess(H,z):
                    return max(sum(c for i,c in enumerate(z) if v>>i&1)-4*H[v]
                               for v in range(8))
                a = excess(R,z)
                h = 4*r-sum(z)+a
                assert h==excess(dual,[4-c for c in z])
                for t in range(r+1):
                    R1 = [min(v,r-t) for v in R]
                    a1 = excess(R1,z)
                    h1 = 4*(r-t)-sum(z)+a1
                    assert (a1,h1)==(a+max(0,4*t-h),max(0,h-4*t))
                    for shift in range(3):
                        for spent in range(min(4*t,h+shift)+1):
                            u,v = a+shift+4*t-spent,h+shift-spent
                            assert u-a1==v-h1>=0
                    cases += 1
    assert count==16
    print('defect recursion',count,'labelled three-point matroids, quarter-grid truncations',cases)


operations()
