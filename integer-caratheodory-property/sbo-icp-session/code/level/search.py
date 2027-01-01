#!/usr/bin/env python3
"""For a simplex around x, can exchanging at most `pivot` common bases always lower a potential?
Decided against all pairs of matroids at once, as in ../allpairs/pairs.py. Floating-point search, not a verification.

usage: search.py n r hypothesis seed seconds seconds_per_target [logfile]      hypothesis: any k4 sbo split
environment: pivot = 1, 2, 3 exchanges; kind = 4 bad level, 0 integrated log index, 1 log index
             sk = 0 near a class point, 1 or 2 skewed weights; hard = steps of adversarial choice of x; fl = least weight"""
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
PH=ctypes.CDLL(os.environ["LEVEL"]); PH.phi1.restype=ctypes.c_double; PH.phi1.argtypes=[I,D(np.uint32),D(np.float64),I]; PH.lower.argtypes=[I,I,D(np.uint32),D(np.int32),D(np.float64),D(np.float64),I,I,D(np.int32),I]
FL=float(os.environ.get("fl","1e-3")); HARD=int(os.environ.get('hard','0')); SK=int(os.environ.get("sk","0")); DM=int(os.environ.get("dm","6")); KIND=int(os.environ.get("kind","0")); random.seed(sd); np.random.seed(sd); L.seed(ctypes.c_long(sd)); T0=time.time()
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
        if SK==0: return B,d,f+random.choice((.02,.1,.3))*np.array([random.random()+.01 for _ in B])
        if d>DM: continue
        if SK==1: return B,d,np.array([10**(-random.uniform(0,2.5)) for _ in B])          # independent scales
        # class support: one light vertex on it, others heavy; rest mixed scales
        y=np.array([10**(-random.uniform(0,3)) for _ in B]); J=[i for i in range(n) if f[i]>0]
        for i in J: y[i]=random.uniform(.3,1)
        for i in random.sample(J,random.randint(1,max(1,len(J)//2))): y[i]=10**(-random.uniform(.5,3))
        return B,d,y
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
    B,d,x=target()
    if HARD:      # among many weightings of the same simplex keep the one with fewest lowering exchanges
        Cu=np.array(C,np.uint32); M=np.ascontiguousarray(np.linalg.inv(V[B].T)@V.T); ob=np.zeros(8,np.int32); Bi=np.array(B,np.int32); best=None; cu=None
        def score(y): return sum(PH.lower(n,N,Cu,Bi,y,M,mm,KIND,ob,0) for mm in (1,2))
        cu=score(x)
        for it in range(HARD):
            y=x*np.array([10**random.gauss(0,1.0 if it<HARD//3 else .25) for _ in range(n)]) if random.random()<.6 else x.copy()
            q=random.randrange(n); y[q]*=10**random.gauss(0,.5); y=y/y.max(); y=np.where(y<FL,FL*np.array([1+random.random() for _ in range(n)]),y)
            sc=score(y)
            if 0<=sc<cu: cu,x=sc,y
    p=V[B].T@x; t0=time.time(); tot+=1
    S=Solver(name='cadical153',bootstrap_with=base)
    for c in learnt: S.add_clause(c)
    for i in B: S.add_clause([cv(i)])
    fx=np.zeros(N,np.uint8); fx[B]=1; cert={"n":n,"r":r,"hyp":hyp,"B":[C[i] for i in B],"x":[float(t) for t in x],"simplices":[],"split":[]}
    def cover(s): S.add_clause([-cv(a) for a in s]); cert["simplices"].append([C[a] for a in s])
    M=np.linalg.inv(V[B].T)@V.T
    for k in range(N):
        if k in B: continue
        w=M[:,k]; t,i=min((x[i]/w[i],i) for i in range(n) if w[i]>1e-9)
        if pivot: pass
        elif abs(d*w[i])<1.01: cover([k if a==i else B[a] for a in range(n)])
    if pivot:
        EX=[]; EXTRA=[]; Cu=np.array(C,np.uint32); Mc=np.ascontiguousarray(M); ob=np.zeros(9000000,np.int32); Bi=np.array(B,np.int32)
        for mm in ([1,2,3] if pivot==3 else range(1,pivot+1)):
            q=PH.lower(n,N,Cu,Bi,np.ascontiguousarray(x),Mc,mm,KIND,ob,9000000//mm); assert q<9000000//mm
            for a in range(q): t=[int(t) for t in ob[a*mm:a*mm+mm]]; EX.append(t); S.add_clause([-cv(k) for k in t])
    top=1+3*N+2000; used=False; res="time"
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
                for a,c2 in splits(h): top+=1; aux.append(top); S.add_clause([-top,cv(a)]); S.add_clause([-top,cv(c2)]); EXTRA+=[[-top,cv(a)],[-top,cv(c2)]]
                S.add_clause([-cv(a) for a in lam]+aux); EXTRA.append([-cv(a) for a in lam]+aux); cert["split"].append([list(map(int,h)),[C[a] for a in lam]]); continue
        res="no pivot" if pivot else "UNCOVERED"
        if stats.get(res,0)<int(os.environ.get("show","2")):
            print(res,json.dumps({"n":n,"r":r,"index":d,"B":[C[i] for i in B],"x":[round(float(t),4) for t in x],"M1":[C[i] for i in range(N) if m[b(0,i)-1]>0],"M2":[C[i] for i in range(N) if m[b(1,i)-1]>0]}),flush=True)
        break
    useful+=used; stats[res]=stats.get(res,0)+1
    if log and res=="covered":
        from pysat.solvers import Glucose4
        G=Glucose4(bootstrap_with=base)
        for c in learnt+EXTRA+[[cv(i)] for i in B]: G.add_clause(c)
        z0=1+3*N+5000
        for a,t in enumerate(EX): G.add_clause([-cv(k) for k in t]+[-(z0+a)])
        assert G.solve(assumptions=[z0+a for a in range(len(EX))]) is False
        core=[EX[a-z0] for a in G.get_core() or []]; G.delete(); W=np.linalg.inv(V[B].T)@V.T; cert["exchanges"]=[]
        for t in core:
            for R in combinations(range(n),len(t)):
                A=W[np.ix_(R,t)]
                if abs(np.linalg.det(A))<1e-7: continue
                y=np.linalg.solve(A,x[list(R)]); w=x-W[:,t]@y; w[list(R)]=y
                if w.min()<1e-9: continue
                v=[C[i] for i in B]
                for q,i in enumerate(R): v[i]=C[t[q]]
                f=PH.phi1(n,np.array(v,np.uint32),np.ascontiguousarray(w),KIND)
                if 0<=f<PH.phi1(n,np.array([C[i] for i in B],np.uint32),np.ascontiguousarray(x),KIND)*(1-1e-6): cert["exchanges"].append([list(R),[C[a] for a in t]]); break
            else: raise SystemExit("exchange not found")
        cert["lemmas"]=[list(t) for t in {(a,c,tuple(Z)) for a,c,Z in lkeys}]; log.write(json.dumps(cert,separators=(",",":"))+"\n"); log.flush()
    S.delete()
print("DONE n",n,"r",r,hyp,"pivot=%d"%pivot if pivot else "","targets",tot,stats,"(targets using a split condition: %d)"%useful if hyp=="split" else "")
