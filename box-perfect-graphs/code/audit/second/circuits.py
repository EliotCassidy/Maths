"""Enumerate every fundamental circuit with unequal coefficients on listed bad faces."""
from verify import *
from math import gcd
from functools import reduce
from operator import xor
def binary(rows):
    a={}
    for word in rows:
        while word:
            h=word.bit_length()-1
            if h not in a:
                a[h]=word
                break
            word^=a[h]
    return a
def span(X,v):
    while v:
        t=v.bit_length()-1
        if t not in X:return False
        v^=X[t]
    return True
def num(c):return sum(1<<j for j in c)
def test(z):
    g=read(z);(S,R,r),=bad(g)
    n=len(g); V=set(g);M=matrix(R,list(g))
    J=basis(M); B=[M[j] for j in J];cols=list(zip(*B))
    dirs=binary(num(s)^num(S[0]) for s in S)
    assert len(dirs)==n-r
    found=set()
    certified=set()
    for I in choose(range(n),r):
        base=[cols[j] for j in I]
        e=det(base)
        if not e:continue
        for t in V.difference(I):
            d=[0]*n;d[t]=-e
            for i,j in enumerate(I):
                d[j]=det(base[:i]+[cols[t]]+base[i+1:])
            a=sorted(abs(y) for y in d if y)
            if a[0]==a[-1]:continue
            assert a==[1]*r+[2]
            assert all(sum(d[v] for v in q)==0 for q in R)
            if next(y for y in d if y)<0:d=[-y for y in d]
            found.add(tuple(d))
            if e%2==0:continue
            C={v for v in g if d[v]%2}
            if num(C) in certified:continue
            assert span(dirs,num(C))
            hist=[]
            for k in range(3,r+1):
                for H in choose(R,k):
                    T=[num(q&C) for q in H]
                    if reduce(xor,T) or sum(v.bit_count() for v in T)%4!=2:continue
                    if len(binary(T))!=k-1:continue
                    keep=set.union(*(C&q for q in H))
                    assert len(keep)>=k
                    # Restrict the transversals to the chosen rows, not just the marks.
                    L=set().union(*H)
                    assert span(binary(num(s&L)^num(S[0]&L) for s in S),num(keep))
                    hist.append((k,len(keep)))
                if hist:break
            assert hist
            certified.add(num(C))
    assert found and certified
    return len(found),len(certified),len(R)-r
if __name__=='__main__':
    allgraphs=[l.split()[1] for l in (D.parent / 'audit/second/verify.log').read_text().splitlines() if ' total ' not in l]
    assert len(allgraphs)==137
    T=Counter(test(z) for z in allgraphs)
    print('Entries by number of bad primitive directions, certified initial marked sets, tight redundancy',T)
    print('Total directions, certificates',sum(a*T[a,b,c] for a,b,c in T),sum(b*T[a,b,c] for a,b,c in T))
