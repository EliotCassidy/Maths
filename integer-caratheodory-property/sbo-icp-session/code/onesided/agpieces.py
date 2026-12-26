"""agpieces.py KIND > pairs.in : every piece (up to Aut(AG(2,3)) and exchange of the two crossing blocks) that Theorem 5 can produce at an AG(2,3) part crossed by exactly two capacity-1 blocks.
KIND: leafpar  AG with point 8 replaced by a parallel pair f1,f2          (r=3, n=10, 3 blocks)
      leafser  AG with point 8 replaced by a series pair                  (r=4, n=10, 4 blocks)
      trpar    T_3(AG+e), e replaced by a parallel pair                   (r=3, n=11, 3 blocks)
      trser    T_3(AG+e), e replaced by a series pair                     (r=4, n=11, 4 blocks)
      leafpar3  AG with point 8 replaced by a parallel triple, three crossing blocks, none inside (r=3, n=11)
      tr1    T_3(AG+e), one crossing block (r=3, n=10, 3 blocks)
      midXY    AG with points 7 and 8 replaced (X,Y in p,s)               (n=11, r=3..5)"""
import sys, itertools
from olib import *
AG=ag23(); SA=set(AG)
aut=[]
for q in itertools.permutations(range(3)):   # affine maps x->Mx+t on F3^2, point (a,b)=a+3b
    pass
for m in itertools.product(range(3),repeat=4):
    if (m[0]*m[3]-m[1]*m[2])%3==0: continue
    for t in itertools.product(range(3),repeat=2): aut.append([ (m[0]*(x%3)+m[1]*(x//3)+t[0])%3+3*((m[2]*(x%3)+m[3]*(x//3)+t[1])%3) for x in range(9)])
assert len(aut)==432 and all(set(relabel(AG,g))==SA for g in aut)
kind=sys.argv[1]
def emit(n,A,blocks): print(line(n,A,partition(blocks)))
if kind in('leafpar','leafser','trpar','trser'):
    leaf=kind.startswith('leaf'); r=3 if kind.endswith('par') else 4; m=8 if leaf else 9
    if leaf: G=[g for g in aut if g[8]==8]; N=(9,AG); e=8
    else: G=aut; N=(10,trunc(dsum(9,AG,1,uniform(1,1))[1],3)); e=9
    n,A=replace(N[0],N[1],e,1 if r==3 else 2,2); assert pc(A[0])==r and n==m+2
    seen=set(); nd=r-2      # nd blocks inside, blocks nd, nd+1 cross
    for c in itertools.product(range(r),repeat=m):
        if len(set(c))<r: continue
        if c in seen: continue
        for g in G:
            d=[0]*m
            for x in range(m): d[g[x]]=c[x]
            for pi in itertools.permutations(range(nd)):
                for sw in ((nd,nd+1),(nd+1,nd)): q=list(pi)+list(sw); seen.add(tuple(q[y] for y in d))
        bl=[[x for x in range(m) if c[x]==b] for b in range(r)]; bl[nd].append(m); bl[nd+1].append(m+1); emit(n,A,bl)
elif kind in('leafpar3','tr1'):
    if kind=='leafpar3': m=8; G=[g for g in aut if g[8]==8]; n,A=replace(9,AG,8,1,3); pm=list(itertools.permutations(range(3)))
    else: m=9; G=aut; n,A=10,trunc(dsum(9,AG,1,uniform(1,1))[1],3); pm=[(0,1,2),(1,0,2)]
    seen=set()
    for c in itertools.product(range(3),repeat=m):
        if len(set(c))<3 or c in seen: continue
        for g in G:
            d=[0]*m
            for x in range(m): d[g[x]]=c[x]
            for q in pm: seen.add(tuple(q[y] for y in d))
        bl=[[x for x in range(m) if c[x]==b] for b in range(3)]
        for i in range(n-m): bl[2-i].append(m+i)
        emit(n,A,bl)
else:
    X,Y=kind[3],kind[4]; kx,ky=1+(X=='s'),1+(Y=='s'); G=[(g,0) for g in aut if g[8]==8 and g[7]==7]+([(g,1) for g in aut if g[8]==7 and g[7]==8] if X==Y else [])
    n,A=replace(9,AG,8,ky,2); n,A=replace(n,A,7,kx,2); r=pc(A[0]); assert n==11      # labels 0..6 AG, 7,8 from point 8, 9,10 from point 7
    # colours of the 7 points and of the four new elements; the pair of an edge must lie in two different blocks, and each new element together with at least one other element
    seen=set(); perms=list(itertools.permutations(range(r)))
    for c in itertools.product(range(r),repeat=11):
        if c[0]!=0 or c[7]==c[8] or c[9]==c[10] or len(set(c))<r or c in seen: continue
        ok=all(c[1:i+1] and c[i]<=max(c[:i])+1 for i in range(1,11))       # restricted growth: blocks unlabelled
        if not ok: continue
        for g,s in G:
            d=[0]*7
            for x in range(7): d[g[x]]=c[x]
            for u in ((0,1),(1,0)):
                for v in ((0,1),(1,0)):
                    a=[c[7+u[0]],c[7+u[1]]]; b=[c[9+v[0]],c[9+v[1]]]; t=d+(b+a if s else a+b); mp={}; seen.add(tuple(mp.setdefault(z,len(mp)) for z in t))
        emit(n,A,[[x for x in range(11) if c[x]==b] for b in range(r)])
