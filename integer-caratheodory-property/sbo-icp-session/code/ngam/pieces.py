"""Pieces of the truncated-sum example: T_3(AG+e) x T_3(pi AG+e), n=10, one line per orbit of labelled copies of AG(2,3) (peel.cpp format).
argument 'P7': T_3(P7a+e) x T_3(P7b+e)"""
import sys, itertools
from mlib import *
if len(sys.argv)>1:
    A=lines(7,[(0,1,2),(0,3,4),(1,3,5),(2,3,6),(4,5,6)]); prs=[(7,A,lines(7,[(0,1,3),(2,4,5),(2,3,6),(1,4,6),(0,5,6)]))]
else:
    A=ag23(); key=frozenset
    gens=[]                                    # AGL(2,3) generators as permutations of 0..8 (x + 3y)
    for f in (lambda x,y:(x+1,y),lambda x,y:(x,y+1),lambda x,y:(x+y,y),lambda x,y:(y,x),lambda x,y:(2*x,y)): gens.append([ (f(i%3,i//3)[0]%3)+3*(f(i%3,i//3)[1]%3) for i in range(9)])
    tr=[(0,1)]+[(i,i+1) for i in range(1,8)]; seen={}; reps=[]; allc=set(); st=[key(A)]; allc.add(key(A))
    while st:                                  # all 840 labelled copies
        c=st.pop()
        for a,b in tr:
            p=list(range(9)); p[a],p[b]=b,a; d=key(relabel(c,p))
            if d not in allc: allc.add(d); st.append(d)
    left=set(allc)
    while left:
        c=min(left,key=lambda s:sorted(s)); orb={c}; st=[c]
        while st:
            x=st.pop()
            for g in gens:
                d=key(relabel(x,g))
                if d not in orb: orb.add(d); st.append(d)
        left-=orb; reps.append((len(orb),sorted(c)))
    print(len(allc),'copies; orbit sizes',[k for k,_ in reps],file=sys.stderr); prs=[(9,A,c) for _,c in reps]
for n,A,B in prs:
    L=[trunc(sorted(b|x for b in M for x in (0,)) and dsum(n,M,1,[1])[1],3) for M in (A,B)]
    print(n+1,len(L[0]),*L[0],len(L[1]),*L[1])
