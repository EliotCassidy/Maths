# <=4 bases theorem: exhaustive check of (0) index of 4 affinely independent 0/1 points is 1 or 2, (1) every pattern of u1 on the three row types, with exact coverage of random points of the simplex.
import itertools,random
from math import gcd
def det(M):
    if len(M)==1: return M[0][0]
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(len(M)) if M[0][j])
def index(cols): # gcd of maximal minors of the matrix with a row of ones; 0 = dependent
    k=len(cols); rows=[[1]*k]+[list(r) for r in set(zip(*cols))]; g=0
    for R in itertools.combinations(rows,k): g=gcd(g,abs(det(list(R))))
    return g
pat=[p for p in itertools.product((0,1),repeat=4) if p[3]==0 and any(p)]; idx={}
for m in range(1,8):
    for R in itertools.combinations(pat,m):
        i=index(list(zip(*R))); idx.setdefault(i,[]).append(R)
print('row-pattern sets by index',{i:len(v) for i,v in idx.items()},'index 2:',idx[2])
ty=[(0,1,1,0),(1,0,1,0),(1,1,0,0)]; n=0; A=B=0; random.seed(1); pts=0
for S in itertools.product(((0,),(1,),(0,1)),repeat=3):
    rows=[(*t,u,1-u) for t,s in zip(ty,S) for u in s]; c=list(zip(*rows)); v=c[:4]; u=c[4:]
    if any(len(s)==2 for s in S):
        A+=1
        for d in range(4): assert index([v[i] for i in range(4) if i!=d]+list(u))==1
        for _ in range(50): # coverage: drop the vertex of least weight
            l=[random.randint(0,9) for _ in range(4)]; d=l.index(min(l)); p=[sum(a*x[r] for a,x in zip(l,v)) for r in range(len(rows))]
            q=[sum((l[i]-l[d])*v[i][r] for i in range(4))+2*l[d]*(u[0][r]+u[1][r]) for r in range(len(rows))]; assert p==q; pts+=1   # 2p with weights: h=(sum v)/2 so l_d*sum v = 2 l_d h
    else:
        B+=1; w=[x for x in u if x not in v]; z=[x for x in u if x in v]; assert len(w)==len(z)==1; i=v.index(z[0]); o=[j for j in range(4) if j!=i]
        for d in o: assert index([v[i],w[0]]+[v[j] for j in o if j!=d])==1
        assert all(sum(v[j][r] for j in o)==v[i][r]+2*w[0][r] for r in range(3)); pts+=1
print('case A patterns',A,'case B patterns',B,'checks',pts,'ALL OK')
