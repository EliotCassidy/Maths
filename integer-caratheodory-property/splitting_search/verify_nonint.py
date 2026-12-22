"""Exact check that the common-base polytope P of an SBO pair is not in the Gijswijt-Regts class:
a vertex of Q = rP cap (w-(k-r)P) cap {y_e = r} is fractional. Pure Python, Fractions only."""
import sys,itertools as I
from fractions import Fraction as F
line=open(sys.argv[1]).read().split('\n')[0]
k=int(line.split(' k ')[1].split()[0]); e=int(line.split(' e ')[1].split()[0])
w=eval(line.split(' w ')[1].split(' vertex')[0]); y=[F(s) for s in eval(line.split(' vertex ')[1].split(' A ')[0])]
A=eval(line.split(' A ')[1].split(' B ')[0]); B=eval(line.split(' B ')[1])
n=len(w); r=w[e]
keep=[i for i in range(n) if w[i]>0]           # delete elements of weight zero (a face of P)
def restrict(Bs): return sorted({sum(1<<j for j,i in enumerate(keep) if b>>i&1) for b in Bs if all(not b>>i&1 for i in range(n) if i not in keep)})
A,B=restrict(A),restrict(B); w=[w[i] for i in keep]; y=[y[i] for i in keep]; e=keep.index(e); n=len(keep)
rho=bin(A[0]).count('1'); names='abcdefghij'[:n]; nm=lambda X:''.join(names[i] for i in range(n) if X>>i&1)
def sbo(Bs):
    S=set(Bs)
    for b1,b2 in I.permutations(Bs,2):
        X=[i for i in range(n) if b1>>i&1 and not b2>>i&1]; Y=[i for i in range(n) if b2>>i&1 and not b1>>i&1]
        if not any(all(b1^sum((1<<X[j])|(1<<p[j]) for j in range(len(X)) if m>>j&1) in S for m in range(1<<len(X))) for p in I.permutations(Y)): return False
    return True
rk=lambda Bs,X:max(bin(X&b).count('1') for b in Bs)
R=[min(rk(A,X),rk(B,X)) for X in range(1<<n)]
nonbases=lambda Bs:[nm(sum(1<<i for i in t)) for t in I.combinations(range(n),rho) if sum(1<<i for i in t) not in Bs]
print('ground set',names,'rank',rho,'k',k,'w',dict(zip(names,w)),'split element',names[e],'r',r)
print('non-bases of M1',nonbases(A)); print('non-bases of M2',nonbases(B))
print('M1 SBO',sbo(A),' M2 SBO',sbo(B))
z=[w[i]-y[i] for i in range(n)]
s=lambda v,X:sum(v[i] for i in range(n) if X>>i&1)
ok=y[e]==r and s(y,(1<<n)-1)==r*rho and all(0<=y[i] and 0<=z[i] for i in range(n))
ok&=all(s(y,X)<=r*R[X] and s(z,X)<=(k-r)*R[X] for X in range(1,1<<n))
print('y =',dict(zip(names,map(str,y))),' feasible:',ok)
# active constraints
rows=[[F(1)]*n,[F(int(i==e)) for i in range(n)]]
for i in range(n):
    if y[i]==0 or z[i]==0: rows.append([F(int(j==i)) for j in range(n)])
act=[]
for X in range(1,(1<<n)-1):
    if s(y,X)==r*R[X]: rows.append([F(X>>i&1) for i in range(n)]); act.append(('y',nm(X)))
    if s(z,X)==(k-r)*R[X]: rows.append([F(X>>i&1) for i in range(n)]); act.append(('w-y',nm(X)))
def rank(M):
    M=[list(r) for r in M]; rk=0
    for c in range(n):
        p=next((i for i in range(rk,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]
        for i in range(len(M)):
            if i!=rk and M[i][c]!=0:
                f=M[i][c]/M[rk][c]; M[i]=[a-f*b for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
print('tight subset constraints',act); print('rank of active constraints',rank(rows),'of',n,'-> vertex' if rank(rows)==n else '-> NOT a vertex')
print('fractional:',any(v.denominator!=1 for v in y))
