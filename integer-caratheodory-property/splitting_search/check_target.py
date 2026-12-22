import sys,itertools as I
from fractions import Fraction as Fr
from split import *
line=open(sys.argv[1]).read().split('\n')[int(sys.argv[2]) if len(sys.argv)>2 else 0]
k=int(line.split('k=')[1].split()[0]); w=[int(x) for x in line.split('w=')[1].split('A=')[0].split()]
A=[int(x) for x in line.split('A=')[1].split('B=')[0].split()]; B=[int(x) for x in line.split('B=')[1].split()]
n=len(w); P=Pair(n,A,B)
def sbo(Bs):
    S=set(Bs)
    for b1 in Bs:
        for b2 in Bs:
            X=[i for i in range(n) if b1>>i&1 and not b2>>i&1]; Y=[i for i in range(n) if b2>>i&1 and not b1>>i&1]
            if len(X)<2: continue
            ok=False
            for p in I.permutations(Y):
                good=True
                for m in range(1,1<<len(X)):
                    sw=sum((1<<X[j])|(1<<p[j]) for j in range(len(X)) if m>>j&1)
                    if b1^sw not in S: good=False;break
                if good: ok=True;break
            if not ok: return False,(b1,b2)
    return True,None
print('n',n,'k',k,'w',w,'common bases',len(P.C),'SBO A',sbo(A)[0],'SBO B',sbo(B)[0])
for e in range(n):
    r=w[e]
    if not 1<=r<=k-1: continue
    pts=list(P.points(w,e,r,k)); nv=sum(P.is_vertex(y,w,e,r,k) for y in pts); print('element',e,'w_e',r,'points',len(pts),'vertices',nv)
