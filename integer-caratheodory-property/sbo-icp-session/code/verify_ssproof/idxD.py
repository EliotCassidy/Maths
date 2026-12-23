import itertools
from fractions import Fraction as Fr
from math import gcd
def det(M):
    M=[[Fr(x) for x in r] for r in M]; n=len(M); d=Fr(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return 0
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]; M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return int(d)
def delta(D):
    if not D: return 1
    k=len(D); g=0
    for cols in itertools.combinations(range(len(D[0])),k):
        g=gcd(g,abs(det([[r[c] for c in cols] for r in D])))
    return g
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt').read().split('\n')
A=set(list(map(int,L[1].split()))[2:]); B=set(list(map(int,L[2].split()))[2:]); C=A&B
print('common bases',len(C))
G0=[(1,0,1,1,0,1,0,0,0),(1,1,0,1,0,0,0,1,0),(0,0,0,1,1,1,0,1,0)]
G1=[(1,1,0,0,1,0,0,0,0),(1,1,0,0,0,0,0,1,0),(0,1,1,0,0,0,0,0,1),(1,0,0,0,0,1,0,0,1)]
def mask(e,lev,v):  # insert coordinate e
    full=list(v[:e])+[lev]+list(v[e:]); return sum(b<<i for i,b in enumerate(full))
print('all 7 are common bases:',all(mask(0,0,v) in C for v in G0) and all(mask(0,1,v) in C for v in G1))
D0=[[a-b for a,b in zip(v,G0[0])] for v in G0[1:]]; D1=[[a-b for a,b in zip(v,G1[0])] for v in G1[1:]]
d0,d1,d01=delta(D0),delta(D1),delta(D0+D1)
print('delta D0',d0,'delta D1',d1,'delta D0+D1',d01,'index',Fr(d01,d0*d1))
# normalised volume of 6-simplex in the 6-dim lattice of P: compute delta of all diffs of all common bases
V=[[x>>i&1 for i in range(10)] for x in sorted(C)]
W=[[mask(0,0,v)>>i&1 for i in range(10)] for v in G0]+[[mask(0,1,v)>>i&1 for i in range(10)] for v in G1]
DW=[[a-b for a,b in zip(w,W[0])] for w in W[1:]]
DV=[[a-b for a,b in zip(v,V[0])] for v in V[1:]]
# lattice of P: Z^10 ∩ aff span. index of DW in sat = delta(DW)
print('simplex normalised volume (index of edge lattice in Z∩span):',delta(DW))
