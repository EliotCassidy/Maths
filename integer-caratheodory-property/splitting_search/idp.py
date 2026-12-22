"""IDP and ICP for every integer point of kP, k <= K, for the pair in a candidate line (constant-zero elements deleted)."""
import sys,itertools as I
from functools import lru_cache
from split import rank_q
line=open(sys.argv[1]).read().split('\n')[0]; K=int(sys.argv[2])
A=[int(x) for x in line.split('A=')[1].split('B=')[0].split()]; B=[int(x) for x in line.split('B=')[1].split()]
w0=[int(x) for x in line.split('w=')[1].split('A=')[0].split()]; n0=len(w0)
keep=[i for i in range(n0) if w0[i]>0]
def restrict(Bs): return sorted({sum(1<<j for j,i in enumerate(keep) if b>>i&1) for b in Bs if all(not b>>i&1 for i in range(n0) if i not in keep)})
A,B=restrict(A),restrict(B); n=len(keep); rho=bin(A[0]).count('1')
C=sorted(set(A)&set(B)); rk=lambda Bs,X:max(bin(X&b).count('1') for b in Bs)
mr=[min(rk(A,X),rk(B,X)) for X in range(1<<n)]
vec=lambda b:tuple(b>>i&1 for i in range(n))
def decs(w,k):
    out=[]
    def go(j,rem,left,cur):
        if left==0:
            if not any(rem): out.append(list(cur))
            return
        if j==len(C): return
        b=C[j]; mx=min([rem[i] for i in range(n) if b>>i&1]+[left])
        for m in range(mx,-1,-1):
            go(j+1,[rem[i]-m*(b>>i&1) for i in range(n)],left-m,cur+([(b,m)] if m else []))
    go(0,list(w),k,[]); return out
for k in range(1,K+1):
    pts=0;bad_idp=[];bad_icp=[]
    for w in I.product(range(k+1),repeat=n):
        if sum(w)!=rho*k: continue
        if any(sum(w[i] for i in range(n) if X>>i&1)>k*mr[X] for X in range(1,1<<n)): continue
        pts+=1; D=decs(w,k)
        if not D: bad_idp.append(w); continue
        if not any(rank_q([[1]+list(vec(b)) for b,_ in d],n+1)==len(d) for d in D): bad_icp.append(w)
    print('k',k,'integer points',pts,'without decomposition',len(bad_idp),bad_idp[:3],'decomposable without independent decomposition',len(bad_icp),bad_icp[:3],flush=True)
