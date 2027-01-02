"""Exact, standard library only, no code shared with the search: the matroid in sbo_class.txt is strongly base orderable, and the saturated complex of its common bases with five pairs has homology in degree four."""
from itertools import combinations, permutations
from fractions import Fraction as F
B={frozenset(e for e in range(10) if int(x)>>e&1) for x in open("sbo_class.txt").read().split()}
assert all(len(b)==5 for b in B)
assert all(any(A-{a}|{b} in B for b in C-A) for A in B for C in B for a in A-C); print("matroid of rank 5 on 10 elements, bases:",len(B))
def strong(A,C):
    x=sorted(A-C); return any(all(A-set(x[i] for i in I)|set(y[i] for i in I) in B for k in range(len(x)+1) for I in combinations(range(len(x)),k)) for y in permutations(sorted(C-A)))
assert all(strong(A,C) for A in B for C in B); print("strongly base orderable: all ordered pairs of bases checked",len(B)**2)
V=sorted(tuple(int(2*i+1 in b) for i in range(5))+(1,) for b in B if all((2*i in b)!=(2*i+1 in b) for i in range(5))); print("common bases with the pairs:",len(V),[sum(v[i]<<i for i in range(5)) for v in V])
def minorgcd(R):
    from math import gcd
    k=len(R); g=0
    def d(M): return M[0][0] if len(M)==1 else sum((-1)**j*M[0][j]*d([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)) if M[0][j])
    for c in combinations(range(6),k):
        g=gcd(g,d([tuple(r[j] for j in c) for r in R]))
        if g==1: return 1
    return g
K=[[()]]
for k in range(1,7): K.append([s for s in combinations(range(len(V)),k) if minorgcd([V[i] for i in s])==1])
def rank(k,p):
    """rank of the boundary map on sets of size k over the field with p elements, or over Q for p=0"""
    ix={s:i for i,s in enumerate(K[k-1])}; piv={}
    for s in K[k]:
        v={ix[s[:i]+s[i+1:]]:((-1)**i%p if p else F((-1)**i)) for i in range(k)}
        while v:
            l=min(v)
            if l not in piv:
                c=pow(v[l],-1,p) if p else 1/v[l]; piv[l]={a:(b*c%p if p else b*c) for a,b in v.items()}; break
            c=v[l]
            for a,b in piv[l].items():
                z=v.get(a,0)-c*b; z=z%p if p else z
                if z: v[a]=z
                else: v.pop(a,None)
    return len(piv)
print("saturated sets by size:",[len(x) for x in K])
for p in (2,3,0):
    r=[0]+[rank(k,p) for k in range(1,7)]+[0]; print("reduced homology by size of sets, field",p or "Q",[len(K[k])-r[k]-r[k+1] for k in range(7)])
