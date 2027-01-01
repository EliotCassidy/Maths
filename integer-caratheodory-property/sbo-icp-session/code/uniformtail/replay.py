"""Supplementary checks for the reduction to counts of three."""
from collections import Counter
from itertools import product, combinations_with_replacement
from pathlib import Path
import sys

assert __debug__
root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'seven'))
from check import controls, bits, rank


def patterns():
    """Enumerate independent triples and possible extra degree widths."""
    full = set()
    for c in (1,2):
        for d in product(range(-4,5),repeat=c):
            for r in product(range(5),repeat=3):
                if c+sum(t>0 for t in r) < 3:
                    continue
                if sum(map(abs,d))+sum(r)!=2:
                    continue
                # Both group differences and any one used zero column
                # form an independent triple in the two-group case.
                if c==2 and any(sorted([abs(d[0]),abs(d[1]),m])!=[0,1,1] for m in r if m):
                    continue
                full.add((tuple(sorted(map(abs,d))),tuple(sorted(t for t in r if t))))
    assert full=={((0,1),(1,)),((0,),(1,1))}
    print('Full-dimensional degree patterns', sorted(full))
    for L in range(5,101):
        for parity in (0,1):
            d = next(i for i in range(2,L-1) if i%2==parity)
            assert all(min(1-a*d,1+a*(L-d))<0 for a in range(-50,51) if a)
    for m in range(2,101):
        change=m-1
        assert change+2*m-3*m==-1 and change+2*m>=5
    print('Wider intervals 5..100 and even insertions 4..200')


def descent():
    equal = Counter()
    for u,r,a in product(range(-50,51),range(51),range(51)):
        eps=u%2
        if eps>r:
            continue
        v=-(u+eps)//2+a
        s=r-eps+2*a
        assert 2*v-s==-u-r
        assert max(0,-v-s)<=max(0,2*u-r)
        if -v-s==2*u-r>0:
            equal[u,r,a]+=1
        # Both formulas for the change in X on this coordinate.
        assert (u+eps)//2+(r-eps)//2-r//2 == -v+s//2-r//2
    assert equal=={(1,1,0):1}
    print('Positive equality (u,r,a)',sorted(equal))
    for eps in [(1,0),(0,1),(1,1)]:
        for a,b,c in product(range(3),repeat=3):
            new=(1-eps[0]+2*a,1-eps[1]+2*b,2*c)
            assert sum(new)>2 or sum(x>0 for x in new)<2
    print('Two distinct copies cannot persist after consumption under cap two')


def dot(c,d):
    return sum(i*j for i,j in zip(c,d))


def charges():
    # Build lower envelopes independently for all allowed charge triples.
    tests = Counter()
    remaining = set()
    for c in product(range(-1,15),repeat=3):
        if max(c)-min(c)>1 or min(c[:2])<0:
            continue
        a=min(c[:2])
        h=int(c[0]!=c[1])
        for r in product(range(3),repeat=3):
            i,j,t=r
            if i>j:
                continue
            d=r
            s=3
            if t==0:
                if i==j==2:
                    d=(-1,2,0)
                bound=3*a+2
            elif r in ((0,2,2),(1,2,1)):
                remaining.add(r)
                s=4
                if i==0:
                    d=(3,2,-1)
                bound=4*a+2+h
            elif r==(2,2,1):
                d=(2,2,-2)
                bound=2*a+2
            elif i and t==2:
                d=(i,j,-1)
                bound=3*a+2
            else:
                bound=3*a+2+(h if r in ((0,1,2),(0,2,1)) else 0)
            x=dot(c,d)
            low=max(s*a+(h if a else 0),4 if any(c) else 0)
            b=low+(dot(c,r)-low)%3
            assert -2<=x<=bound<=low+2 and (b-x)%3==0
            assert b>=x and b+2*x>=0
            if t and x<0:
                assert c[:2]==(0,0) and c[2]*t!=0
            tests['two']+=1
    assert remaining=={(0,2,2),(1,2,1)}
    print('Two available, remaining residues at maximum three',sorted(remaining))

    remaining=set()
    for c in product(range(15),repeat=3):
        if max(c)-min(c)>1:
            continue
        a=min(c)
        low=max(3*a,4 if any(c) else 0)
        for r in product(range(3),repeat=3):
            x=dot(c,r)
            b=low+(x-low)%3
            tests['three']+=1
            if b<x:
                assert a>=1
                if sum(r)<=3:
                    assert sorted(r)==[0,1,2] and b==3*a and c.count(a)==1
            if r[:2]==(2,2):
                j=r[2]
                for i in [0,1]:
                    y=x-3*c[i]
                    assert -1<=y<=(1+j)*a+2+j
                    if y>b:
                        assert j==2 and c[i]==a and c.count(a)==1 and b<3*a+2
                    if y<0 and (j or not c[2]):
                        assert c[i]==1 and sum(c)==1
                if j==0:
                    assert dot(c,(1,1,2))>x-3
            if r==(2,1,1):
                y=x-3*c[0]
                assert a-1<=y<=a+2 and y<=b and b+2*y>=0
                if y<0:
                    assert c==(1,0,0)
                # All possible g(A) below c_t in the obstruction.
                for g in range(c[0]):
                    if g+c[1]+c[2]>=2*c[0]:
                        assert min(g+c[i]-c[0] for i in [1,2])>=0
                    if min(g+c[i] for i in [1,2])>=2*c[0]:
                        assert c==(a,a+1,a+1) and g==a-1
                        assert 3*g+y==4*a-1
                        remaining.add(r)
    assert remaining=={(2,1,1)}
    print('Three available, remaining residues up to permutation',sorted(remaining))
    print('Charge checks',sorted(tests.items()))


def example():
    # H=0..5, J=6..11, exceptions p,q,t=12,13,14.
    H,J,p,q,t=63,63<<6,1<<12,1<<13,1<<14
    n,k=15,13
    caps=[(H|t,6),(J|t,2)]
    def member(x):
        return x.bit_count()==7 and all((x&m).bit_count()<=h for m,h in caps)
    V=[x for x in range(1<<n) if member(x)]
    rows=[4159,8255,4711,5291,4540,24755,10812,9325,24883,3103,16479,2622,16671]
    w=(10,)*6+(3,)*6+(4,5,4)
    assert set(rows)<=set(V) and len(rows)==k
    assert tuple(map(sum,zip(*(bits(t,n) for t in rows))))==w
    assert rank([(1,)+bits(t,n) for t in rows])==k
    zeros=[x for x in V if x&(H|J)==H]
    assert zeros==[H|p,H|q] and set(zeros)<=set(rows)
    def slack(x):
        return 2-(x&(J|t)).bit_count()
    assert sum(map(slack,rows))==4
    for triple in combinations_with_replacement(zeros,3):
        assert sum(map(slack,triple))>4
    # Rank of a uniform rank-seven truncation with one extra upper bound.
    small=set()
    for u in range(1,(1<<n)-1):
        mass=sum(w[i] for i in range(n) if u>>i&1)
        for mask,h in caps:
            cap=min(7,u.bit_count(),h+(u&~mask).bit_count())
            gap=k*cap-mass
            assert gap>=3
            if gap==3:
                small.add(u)
    assert small=={1<<i for i in range(6)}|{32767^(1<<i) for i in range(6,12)}
    print('Degree 13 example, common bases',len(V),'rank',k,'zero bases',zeros,
          'maximum zero copies 2, small proper rank masks',len(small))


if __name__=='__main__':
    controls()
    patterns()
    descent()
    charges()
    example()
