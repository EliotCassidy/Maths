#!/usr/bin/env python3
"""Decide one generic point x against ALL pairs of matroids (M1,M2) of rank r on n elements at once.

Fixed: n sets v_1..v_n spanning a simplex of index > 1, and a point x inside it.
Unknown: both matroids, in which every v_i is a common base.
Question: can x avoid every unimodular simplex of common bases?
Lazy clauses: each says "these n sets are not all common bases" (a unimodular simplex containing x),
or is a consequence of the hypothesis. UNSAT means: for every pair satisfying the hypothesis, x is covered.

usage: pairs.py n r hypothesis seed seconds seconds_per_target [logfile]
hypothesis: any    no condition
            k4     no M(K4) minor in either matroid
            sbo    both matroids strongly base orderable (implies k4)
            split  any matroids, but lattice points of 2Q needed as Hilbert elements split into two common bases
pivot=1 or 2 in the environment tests instead whether exchanging at most that many vertices always lowers the index.
"""
import sys,os,time,random,ctypes,json
import numpy as np
from itertools import combinations,permutations
from pysat.solvers import Solver
n,r,hyp,sd,secs,per=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])
log=open(sys.argv[7],"w") if len(sys.argv)>7 else None
pivot=int(os.environ.get("pivot","0"))
assert hyp in("any","k4","sbo","split")
if hyp=="split":
    import PyNormaliz
    from scipy.optimize import linprog
L=ctypes.CDLL(os.environ["WALK"]); D=np.ctypeslib.ndpointer; I=ctypes.c_int
L.walks.argtypes=[I,I,D(np.float64),D(np.int32),D(np.float64),D(np.uint8),ctypes.c_double,I,I,D(np.int32),I]
L.fibre.argtypes=[I,I,D(np.float64),D(np.int32),D(np.float64),ctypes.c_double,I,D(np.int32)]
L.sbo.argtypes=[I,D(np.uint8),I,D(np.uint32),I]
random.seed(sd); np.random.seed(sd); L.seed(ctypes.c_long(sd)); T0=time.time()
CAP=60000 if n<=8 else 8000
C=[sum(1<<i for i in c) for c in combinations(range(n),r)]; N=len(C); ix={m:i for i,m in enumerate(C)}
V=np.array([[m>>i&1 for i in range(n)] for m in C],float)
b=lambda s,i:1+s*N+i; cv=lambda i:1+2*N+i
base=[]
for s in (0,1):
    for i,X in enumerate(C):
        for j,Y in enumerate(C):
            a=X&~Y
            if bin(a).count("1")<2: continue
            for e in range(n):
                if a>>e&1: base.append([-b(s,i),-b(s,j)]+[b(s,ix[X&~(1<<e)|1<<f]) for f in range(n) if (Y&~X)>>f&1])
    if hyp in("k4","sbo"):
        lab={frozenset(frozenset(p[i] for i in t) for t in ((0,1,2),(0,3,4),(1,3,5),(2,4,5))) for p in permutations(range(6))}
        tr=[frozenset(c) for c in combinations(range(6),3)]
        for J in combinations(range(n),r-3):
            J0=sum(1<<i for i in J)
            for Q in combinations([e for e in range(n) if e not in J],6):
                v={c:b(s,ix[J0|sum(1<<Q[i] for i in c)]) for c in tr}
                for l in lab: base.append([v[c] if c in l else -v[c] for c in tr])
for i in range(N): base+=[[-cv(i),b(0,i)],[-cv(i),b(1,i)],[cv(i),-b(0,i),-b(1,i)]]
LAT=[[1 if a==i else -1 if a==i+1 else 0 for a in range(n+1)] for i in range(n-1)]+[[1 if a<r else 0 for a in range(n)]+[1]]

def simplex():
    while 1:
        B=[]
        for i in random.sample(range(N),N):
            if np.linalg.matrix_rank(V[B+[i]])==len(B)+1: B.append(i)
            if len(B)==n: break
        for _ in range(random.choice((0,5,20,80))):
            M=np.linalg.inv(V[B].T)@V.T; k=random.randrange(N); c=[i for i in range(n) if abs(M[i,k])>1+1e-6]
            if c: B[random.choice(c)]=k
        d=round(abs(np.linalg.det(V[B])))
        if d>=2*r: return B,d//r
def target():
    # x = sum f_i v_i + small positive terms, where sum f_i v_i is an integral point of the half-open parallelepiped
    while 1:
        B,d=simplex(); F=np.linalg.inv(V[B].T)@V.T
        k=random.choice([k for k in range(N) if np.abs(F[:,k]-np.round(F[:,k])).max()>1e-6])
        f=random.randint(1,d-1)*F[:,k]; f=f-np.floor(f+1e-7); f[f<1e-6]=0
        if f.max()==0 or (d>6 and random.random()<.9): continue
        return B,d,f+random.choice((.02,.1,.3))*np.array([random.random()+.01 for _ in B])
def support(P,h):
    A=np.array([list(V[i])+[1] for i in P]).T; R=linprog(np.random.rand(len(P)),A_eq=A,b_eq=h,method="highs-ds"); assert R.status==0
    return [P[i] for i in range(len(P)) if R.x[i]>1e-9]
def splits(h):
    o=[]
    for i,m0 in enumerate(C):
        q=[h[e]-(m0>>e&1) for e in range(n)]
        if all(t in(0,1) for t in q):
            j=ix[sum(t<<e for e,t in enumerate(q))]
            if i<=j: o.append((i,j))
    return o
learnt=[]; lkeys=[]; stats={}; tot=0; useful=0
while time.time()-T0<secs:
    B,d,x=target(); p=V[B].T@x; t0=time.time(); tot+=1
    S=Solver(name='cadical153',bootstrap_with=base)
    for c in learnt: S.add_clause(c)
    for i in B: S.add_clause([cv(i)])
    fx=np.zeros(N,np.uint8); fx[B]=1; cert={"n":n,"r":r,"hyp":hyp,"B":[C[i] for i in B],"x":[float(t) for t in x],"simplices":[],"split":[]}
    def cover(s): S.add_clause([-cv(a) for a in s]); cert["simplices"].append([C[a] for a in s])
    M=np.linalg.inv(V[B].T)@V.T
    for k in range(N):
        if k in B: continue
        w=M[:,k]; t,i=min((x[i]/w[i],i) for i in range(n) if w[i]>1e-9)
        if pivot:
            if w[i]<1-1e-6: S.add_clause([-cv(k)])
        elif abs(d*w[i])<1.01: cover([k if a==i else B[a] for a in range(n)])
    if pivot==2:   # every simplex containing x, of smaller index, that shares n-2 vertices with B
        pr=[(i,j) for i in range(n) for j in range(i+1,n)]; oth=[k for k in range(N) if k not in B]
        for i,j in pr:
            rest=[t for t in range(n) if t!=i and t!=j]
            a=np.array(oth); u=M[i,a]; v=M[j,a]; R=M[np.ix_(rest,a)]
            det=np.outer(u,v)-np.outer(v,u); ok=(np.abs(det)>1e-7)&(np.abs(det)<1-1e-6)
            with np.errstate(all="ignore"):
                s1=(x[i]*v[None,:]-x[j]*u[None,:])/det; s2=(u[:,None]*x[j]-v[:,None]*x[i])/det
            ok&=(s1>1e-9)&(s2>1e-9); A1,A2=np.nonzero(np.triu(ok,1))
            if len(A1)==0: continue
            left=x[rest][:,None]-R[:,A1]*s1[A1,A2]-R[:,A2]*s2[A1,A2]
            for q in np.nonzero((left>1e-9).all(0))[0]: S.add_clause([-cv(int(a[A1[q]])),-cv(int(a[A2[q]]))])
    top=1+3*N+10; used=False; res="time"
    while time.time()-t0<per:
        if not S.solve(): res="covered"; break
        m=S.get_model(); P=[i for i in range(N) if m[cv(i)-1]>0]; loc={g:k for k,g in enumerate(P)}; Bp=np.array([loc[i] for i in B],np.int32)
        out=np.zeros(40*n,np.int32); AP=np.ascontiguousarray(V[P])
        g=0 if pivot else L.walks(n,len(P),AP,Bp,x,np.ascontiguousarray(fx[P]),float(r),60,60,out,40)
        for a in range(g): cover([P[k] for k in out[a*n:a*n+n]])
        vio=0
        if hyp=="sbo":
            for s in (0,1):
                isb=np.zeros(1<<n,np.uint8)
                for i in range(N):
                    if m[b(s,i)-1]>0: isb[C[i]]=1
                o=np.zeros(4000,np.uint32); q=0
                for _ in range(L.sbo(n,isb,6,o,4000)):
                    a0,b0,k=int(o[q]),int(o[q+1]),int(o[q+2]); Z=[int(z) for z in o[q+3:q+3+k]]; q+=3+k; vio+=1; lkeys.append([a0,b0,Z])
                    for s2 in (0,1):
                        c=[-b(s2,ix[a0]),-b(s2,ix[b0])]+[b(s2,ix[z]) for z in Z]; S.add_clause(c); learnt.append(c)
        if g or vio: continue
        f=L.fibre(n,len(P),AP,Bp,x,float(r),CAP,out)
        if f==1 and not pivot: cover([P[k] for k in out[:n]]); continue
        if f==-1: res="undecided"; break
        if hyp=="split":
            H=PyNormaliz.Cone(cone=[[int(t) for t in V[i]]+[1] for i in P],lattice=LAT).HilbertBasis(); bad=[h for h in H if h[-1]>1]
            if bad:
                h=min(bad,key=lambda h:h[-1])
                if h[-1]!=2: res="first hole above degree 2"; break
                lam=support(P,h); aux=[]; used=True
                for a,c2 in splits(h): top+=1; aux.append(top); S.add_clause([-top,cv(a)]); S.add_clause([-top,cv(c2)])
                S.add_clause([-cv(a) for a in lam]+aux); cert["split"].append([list(map(int,h)),[C[a] for a in lam]]); continue
        res="no pivot" if pivot else "UNCOVERED"
        if stats.get(res,0)<2:
            print(res,json.dumps({"n":n,"r":r,"index":d,"B":[C[i] for i in B],"x":[round(float(t),4) for t in x],"M1":[C[i] for i in range(N) if m[b(0,i)-1]>0],"M2":[C[i] for i in range(N) if m[b(1,i)-1]>0]}),flush=True)
        break
    useful+=used; stats[res]=stats.get(res,0)+1
    if log and res=="covered": cert["lemmas"]=[list(t) for t in {(a,c,tuple(Z)) for a,c,Z in lkeys}]; log.write(json.dumps(cert)+"\n"); log.flush()
    S.delete()
print("DONE n",n,"r",r,hyp,"pivot=%d"%pivot if pivot else "","targets",tot,stats,"(targets using a split condition: %d)"%useful if hyp=="split" else "")
