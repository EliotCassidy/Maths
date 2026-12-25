# Independent adversarial check of ag23_REPORT (no code shared with verif.cpp / peel.cpp / z3_*.py). SAMPLING, not a proof.
# Test points: nonzero lattice points sum c_i v_i (0<=c_i<1) in the half-open parallelepiped of a random NON-unimodular simplex of common
# bases. An ICP/WUC failure must show up at such a point. Covered = an LP basic solution whose support simplex is saturated,
# re-verified in exact Fractions. Usage: ag23_check.py family seed seconds
import sys, os, time, random, itertools, numpy as np
from fractions import Fraction as F
from collections import Counter
from scipy.optimize import linprog
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/..']
from sbo_strict import is_matroid
from splitlat_min import index_of
from vconj_check import sbo_part, load, solve
fam,seed,T=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); rng=random.Random(seed); nr=np.random.default_rng(seed)
mask=lambda c:sum(1<<i for i in c); C=itertools.combinations
P=[(x,y) for x in range(3) for y in range(3)]
def ag(k=9): return [mask(c) for c in C(range(k),3) if any(sum(P[i][j] for i in c)%3 for j in (0,1))]
def coext(B,n):   # free coextension: B+e, and the spanning (r+1)-sets
    r=bin(B[0]).count('1'); s=set(B); return [b|1<<n for b in B]+[S for S in map(mask,C(range(n),r+1)) if any(S&~(1<<i) in s for i in range(n) if S>>i&1)]
def relab(B,n): s=list(range(n)); rng.shuffle(s); return [sum(1<<s[i] for i in range(n) if b>>i&1) for b in B]
def rank3(n):     # random labelled rank-3 matroid with many long lines, possibly parallel elements
    while True:
        k=rng.choice([n,n,n,n-1,n-2,n-3]); cl=list(range(k))+[rng.randrange(k) for _ in range(n-k)]; rng.shuffle(cl); L=[]
        for _ in range(60):
            l=set(rng.sample(range(k),rng.choice([3,3,4,5]))) if k>5 else set(rng.sample(range(k),3))
            if all(len(l&m)<=1 for m in L): L.append(l)
        B=[mask(c) for c in C(range(n),3) if len({cl[i] for i in c})==3 and not any({cl[i] for i in c}<=m for m in L)]
        if B: return B
def chart(X):     # unimodular column operations: integral coordinates of the saturated lattice spanned by the rows
    A=[list(map(int,r)) for r in X]; c=0
    for r in range(len(A)):
        while True:
            nz=[j for j in range(c,len(A[0])) if A[r][j]]
            if not nz: break
            j0=min(nz,key=lambda j:abs(A[r][j]))
            if len(nz)==1:
                for a in A: a[c],a[j0]=a[j0],a[c]
                c+=1; break
            for j in nz:
                if j!=j0:
                    q=A[r][j]//A[r][j0]
                    for a in A: a[j]-=q*a[j0]
    return np.array([a[:c] for a in A])
def saturated(rows):
    return index_of([list(map(int,r)) for r in rows])==1
def exact_ok(Y,sup,w):
    A=[[int(v) for v in Y[i]] for i in sup]; m=len(sup)       # solve sum l_i A_i = w exactly (normal equations)
    G=[[sum(a*b for a,b in zip(x,y)) for y in A] for x in A]; l=solve(G,[sum(a*b for a,b in zip(x,w)) for x in A])
    return l is not None and min(l)>=0 and all(sum(l[i]*A[i][j] for i in range(m))==w[j] for j in range(len(w)))
def test(n,M1,M2,npts,st):
    s2=set(M2); Q=[b for b in M1 if b in s2]
    if len(Q)<3: st['tiny']+=1; return
    X=[[1]+[b>>i&1 for i in range(n)] for b in Q]; Y=chart(X); m=Y.shape[1]; Yf=Y.astype(float); st['pairs']+=1; st['dim%d'%(m-1)]+=1
    got=0
    for _ in range(npts*60):
        if got>=npts: break
        # random simplex: vertices with a biased choice, keep the ones with |det|>=2
        S=nr.choice(len(Q),(400,min(m,len(Q))),replace=True) if len(Q)>=m else None
        if S is None: return
        d=np.rint(np.linalg.det(Yf[S])); ix=np.where(np.abs(d)>1.5)[0]
        if not len(ix): st['no nonunimodular simplex in batch']+=1; return
        s=S[max(ix[:40],key=lambda i:abs(d[i]))] if rng.random()<.5 else S[rng.choice(list(ix))]
        u=[rng.randrange(-9,10) for _ in range(m)]; A=[[int(Y[i][j]) for i in s] for j in range(m)]; c=[x-(x.numerator//x.denominator) for x in solve(A,u)]
        if not any(c): continue
        w=[int(sum(ci*int(Y[i][j]) for ci,i in zip(c,s))) for j in range(m)]; got+=1; st['points']+=1
        for t in range(300):
            res=linprog(nr.random(len(Q))**rng.choice([1,3]),A_eq=Yf.T,b_eq=w,bounds=(0,None),method='highs-ds')
            assert res.status==0; sup=[i for i in range(len(Q)) if res.x[i]>1e-9]
            if saturated([Y[i] for i in sup]) and exact_ok(Y,sup,w): st['covered']+=1; st['maxtries']=max(st['maxtries'],t+1); break
        else: st['UNCOVERED']+=1; print('UNCOVERED',n,'w(chart)',w,flush=True)
st=Counter(); t0=time.time(); A9=ag(); A8=[b for b in A9 if not b>>8&1]; C9=coext(A8,8); C10=coext(A9,9)
if fam=='info':
    for nm,B,n in (('AG(2,3)',A9,9),('C9',C9,9),('C10',C10,10),('coext C9',coext(C9,9),10)): print(nm,len(B),'matroid',is_matroid(B,n),'strictly SBO',sbo_part((B,n,0,1)),flush=True)
    # number of double cosets H\S_n/H = |H|^-2 sum over cycle types of |H∩C|^2 |centralizer|
    from math import factorial
    def auts(k): 
        L=[p for p in itertools.permutations(range(9)) if k(p)] ; return L
    lin=set()
    for a,b,c,d in itertools.product(range(3),repeat=4):
        if (a*d-b*c)%3:
            for e,f in itertools.product(range(3),repeat=2): lin.add(tuple(P.index(((a*x+b*y+e)%3,(c*x+d*y+f)%3)) for x,y in P))
    def ct(p):
        s=set(); o=[]
        for i in range(len(p)):
            if i not in s:
                l=0
                while i not in s: s.add(i); i=p[i]; l+=1
                o.append(l)
        return tuple(sorted(o))
    def dc(H,n):
        cnt=Counter(ct(p) for p in H); tot=0
        for ty,k in cnt.items():
            z=1
            for l,mm in Counter(ty).items(): z*=l**mm*factorial(mm)
            tot+=k*k*z
        assert tot%len(H)**2==0; return tot//len(H)**2
    H8=[p[:8] for p in lin if p[8]==8]
    print('|AGL(2,3)|',len(lin),'double cosets: AGxAG in S9',dc(lin,9),'C10xC10 in S10',dc([p+(9,) for p in lin],10),'C9xC9 in S9',dc([p+(8,) for p in H8],9)); sys.exit()
while time.time()-t0<T:
    if fam=='agN': N=rank3(9); assert is_matroid(N,9); test(9,relab(A9,9),N,4,st)
    elif fam=='agag': test(9,A9,relab(A9,9),4,st)
    elif fam=='c9': test(9,C9,relab(C9,9),4,st)
    elif fam=='c10': test(10,C10,relab(C10,10),4,st)
    elif fam=='cc': D=coext(C9,9); test(10,D,relab(D,10),4,st)
    elif fam=='ctrl':   # M(K4)+U(1,3) against pairs+U(1,3)
        U=[mask(c) for c in C(range(6),3)]; K=[b for b in U if b not in {0b000111,0b110001,0b101010,0b011100}]; O=[mask(c) for c in itertools.product((0,3),(1,4),(2,5))]
        ad=lambda B:[b|1<<i for b in B for i in (6,7,8)]; test(9,ad(K),ad(O),4,st); break
    elif fam=='vf':
        for f in ('vfail1.txt','vfail2.txt'): n,a,b,_=load(H+'/../vconj/'+f); test(n,a,b,6,st)
print(fam,seed,dict(st),flush=True)
