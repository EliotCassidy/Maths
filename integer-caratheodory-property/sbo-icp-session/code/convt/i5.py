"""N=5 lemma, all graphs on {1..5}: columns v_i = (1, chi_{i in e})_{e in G}. (a) is (1/5)sum v_i in a saturated simplex on a subset of the v_i?  (b) if not, is there c in Q^5, sum c = 2, c.e = 1 for every edge (so that sum c_i v_i is the all-one vector, degree 2, integral)?"""
from itertools import combinations
from fractions import Fraction as F
from kappa import index
def solve(A,b):
    """one rational solution of Ax=b (free variables 0) and rank, or None"""
    M=[[F(x) for x in r]+[F(y)] for r,y in zip(A,b)]; n=len(A[0]); r=0; piv=[]
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[x/q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]: t=M[i][c]; M[i]=[x-t*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
    if any(M[i][n] for i in range(r,len(M))): return None
    x=[F(0)]*n
    for i,c in enumerate(piv): x[c]=M[i][n]
    return x
E=list(combinations(range(5),2))
def good(G):
    V=[[int(i in e) for e in G] for i in range(5)]; D=sorted(set(map(tuple,V))); m=[sum(tuple(v)==d for v in V) for d in D]
    R=list(zip(*[[1]+list(d) for d in D])); b=[sum(x*y for x,y in zip(r,m)) for r in R]
    for k in range(1,len(D)+1):
        for S in combinations(range(len(D)),k):
            r,ix=index([D[i] for i in S])
            if r<k or ix!=1: continue
            x=solve([[r[i] for i in S] for r in R],b)
            if x is not None and min(x)>=0: return True
    return False
bad=[];cnt=0
for M in range(1024):
    G=[E[i] for i in range(10) if M>>i&1]; cnt+=1
    if not G or good(G): continue
    ok=solve([[int(i in e) for i in range(5)] for e in G]+[[1]*5],[1]*len(G)+[2]) is not None
    d=tuple(sorted(sum(i in e for e in G) for i in range(5))); bad.append((d,len(G),ok))
from collections import Counter
print(cnt,'graphs; not good:',Counter(bad))
K=[(i,j) for i in (0,1) for j in (2,3,4)]
print('subgraphs of K_{2,3} good:',sum(good([K[i] for i in range(6) if M>>i&1]) for M in range(1,64)),'of 63')
