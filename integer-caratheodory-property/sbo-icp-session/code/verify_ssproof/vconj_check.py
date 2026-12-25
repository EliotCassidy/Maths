# Independent exact check of the claimed failures of Conjecture V (vconj_REPORT §4).
# Method (no code shared with vq.py / hs2.py). If (q0,q1) is a vertex of D^Q_e(p), take simplices S0, S1 of bases in the minimal
# faces with q_i in conv(S_i). T0∩T1=0 makes S0∪S1 affinely independent, and p lies in its hull. So every vertex of D^Q_e(p) is
# obtained by splitting p at e inside some full-dimensional simplex of common bases that contains p. We enumerate ALL such simplices
# (float filter with slack 1e-7, then exact Fractions). Vertices of D^(i) in the other polytope are vertices of D^Q (Lemma G),
# so testing T0^(i)∩T1^(i)=0 on all these points decides V at (p,e). T^(i) comes from exactly tight rank inequalities of M_i.
import sys, itertools, random, os
import numpy as np
from fractions import Fraction as F
from math import lcm
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/..')
from sbo_strict import is_matroid, is_sbo
def ranks(B,n):
    S=np.arange(1<<n); r=np.zeros(1<<n,dtype=np.int64)
    pc=np.array([bin(i).count('1') for i in range(1<<n)])
    for b in B: r=np.maximum(r,pc[S&b])
    return r
def rk(rows):   # exact rank over Q
    rows=[[F(x) for x in r] for r in rows]; k=0
    for c in range(len(rows[0]) if rows else 0):
        i=next((i for i in range(k,len(rows)) if rows[i][c]!=0),None)
        if i is None: continue
        rows[k],rows[i]=rows[i],rows[k]
        for j in range(k+1,len(rows)):
            if rows[j][c]!=0:
                f=rows[j][c]/rows[k][c]; rows[j]=[a-f*b for a,b in zip(rows[j],rows[k])]
        k+=1
    return k
def solve(A,b):
    n=len(A); M=[[F(x) for x in r]+[F(y)] for r,y in zip(A,b)]
    for c in range(n):
        i=next((i for i in range(c,n) if M[i][c]!=0),None)
        if i is None: return None
        M[c],M[i]=M[i],M[c]; M[c]=[x/M[c][c] for x in M[c]]
        for j in range(n):
            if j!=c and M[j][c]!=0: f=M[j][c]; M[j]=[a-f*b for a,b in zip(M[j],M[c])]
    return [r[-1] for r in M]
def tight(q,n,r):
    d=1
    for x in q: d=lcm(d,x.denominator)
    qi=[int(x*d) for x in q]; s=[0]*(1<<n)
    for S in range(1,1<<n): l=S&-S; s[S]=s[S^l]+qi[l.bit_length()-1]
    assert all(s[S]<=int(r[S])*d for S in range(1<<n))
    return [S for S in range(1,1<<n) if s[S]==int(r[S])*d]+[1<<i for i in range(n) if qi[i]==0]
PR=1000003  # 0/1 minors of size <=12 are <= 13^6.5/2^12 < 4300 < PR, so rank mod PR equals the rank over Q
def is_vertex(q0,q1,e,n,r):
    piv={}
    for S in sorted(set(tight(q0,n,r))|set(tight(q1,n,r))|{1<<e},key=lambda S:bin(S).count('1')):
        v=[S>>i&1 for i in range(n)]
        for c in range(n):
            if v[c]:
                if c in piv: f=v[c]; v=[(x-f*y)%PR for x,y in zip(v,piv[c])]
                else:
                    f=pow(v[c],-1,PR); piv[c]=[x*f%PR for x in v]; break
        if len(piv)==n: return True
    return False
def check(n,M1,M2,w,name,elems):
    BQ=[b for b in M1 if b in set(M2)]; W=sum(w); assert len(w)==len(BQ)
    p=[F(sum(a for a,b in zip(w,BQ) if b>>i&1),W) for i in range(n)]
    X=[[b>>i&1 for i in range(n)] for b in BQ]
    # coordinates: pairs {i,i+m} -> first m coordinates are an integral chart of the common affine lattice
    m=n//2; assert all(all((b>>i&1)+(b>>(i+m)&1)==1 for i in range(m)) for b in BQ)
    C=np.array([[1]+x[:m] for x in X],float); assert np.linalg.matrix_rank(C)==m+1
    pc=np.array([1.0]+[float(x) for x in p[:m]]); r1,r2=ranks(M1,n),ranks(M2,n)
    sims=[]; sat=0; N=0; allc=itertools.combinations(range(len(BQ)),m+1)
    while True:
        ch=list(itertools.islice(allc,20000))
        if not ch: break
        N+=len(ch); I=np.array(ch); A=np.transpose(C[I],(0,2,1)); det=np.linalg.det(A); ok=np.abs(det)>0.5
        I,A,det=I[ok],A[ok],det[ok]
        if not len(I): continue
        x=np.linalg.solve(A,np.broadcast_to(pc[None,:,None],(len(A),m+1,1)))[:,:,0]
        for j in np.where(x.min(1)>-1e-7)[0]:
            s=I[j]; ex=solve([[X[k][i] if i<m else 1 for k in s] for i in range(m+1)],p[:m]+[1])
            if min(ex)>=0: sims.append((s,ex)); sat+=round(abs(det[j]))==1
    out={}
    for e in elems:
        t=p[e]
        if t in (0,1): continue
        pts=set()
        for s,ex in sims:
            q1=tuple(sum((c for k,c in zip(s,ex) if X[k][e] and X[k][i]),F(0))/t for i in range(n))
            pts.add(q1)
        v1=v2=0
        for q1 in pts:
            q0=tuple((p[i]-t*q1[i])/(1-t) for i in range(n))
            v1+=is_vertex(q0,q1,e,n,r1); v2+=is_vertex(q0,q1,e,n,r2)
        out[e]=(len(pts),v1,v2)
    V=any(a or b for _,a,b in out.values())
    print(f'{name}: |Q|={len(BQ)} subsets={N} simplices containing p={len(sims)} (saturated: {sat}); e:(pts,V1,V2)={out}; V {"HOLDS" if V else "FAILS"}',flush=True)
def load(fn):
    a=list(map(int,open(fn).read().split())); n,k=a[0],a[1]; M1=a[2:2+k]; k2=a[2+k]; M2=a[3+k:3+k+k2]; return n,M1,M2,a[3+k+k2:]
pairs=lambda m:[sum(1<<(i+m*c) for i,c in enumerate(cs)) for cs in itertools.product((0,1),repeat=m)]
def sbo_part(a):      # pairs (A,B) with index of A = part mod parts; backtracking over partial bijections A\\B -> B\\A
    M,n,part,parts=a; Bs=set(M)
    for ia,A in enumerate(M):
        if ia%parts!=part: continue
        for B in M:
            if A>=B: continue
            d=[1<<i for i in range(n) if (A&~B)>>i&1]; c=[1<<i for i in range(n) if (B&~A)>>i&1]
            def rec(k,used,subs):   # subs: (X, image X) over subsets of d[:k]
                if k==len(d): return True
                for y in c:
                    if used&y: continue
                    new=[(X|d[k],Y|y) for X,Y in subs]
                    if all((A&~X|Y) in Bs and (B&~Y|X) in Bs for X,Y in new) and rec(k+1,used|y,subs+new): return True
                return False
            if not rec(0,0,[(0,0)]): return False
    return True
def job(j):
    k=j[0]
    if k=='ctrl':
        U=[sum(1<<i for i in c) for c in itertools.combinations(range(6),3)]
        K4=[b for b in U if b not in {0b000111,0b110001,0b101010,0b011100}]
        for nm,M in (('U(3,6) x pairs',U),('M(K4) x pairs, centroid',K4)):
            Q=[b for b in M if b in set(pairs(3))]
            check(6,M,pairs(3),[1]*len(Q),nm+f' sbo_strict={is_sbo(M,6)} sbo_part={sbo_part((M,6,0,1))}',range(3))
    if k=='v':
        n,M1,M2,w=load(H+'/../vconj/'+j[1]); assert sorted(M2)==sorted(pairs(6)) and is_matroid(M1,n)
        if j[3] is not None: rng=random.Random(j[3]); w=[rng.randint(1,50) for _ in w]
        check(n,M1,M2,w,f'{j[1]} e={j[2]} p={"claimed" if j[3] is None else "random"}',[j[2]])
    if k=='trans':
        n,M1,_,_=load(H+'/../vconj/vfail2.txt'); sets=[{3,5,6,7,9,11},{0,8,11},{0,3},{2,9,10},{2,3,4,5,11},{1,10,11}]
        print('vfail2 M1 = stated transversal matroid:',{sum(1<<i for i in c) for c in itertools.product(*sets) if len(set(c))==6}==set(M1),flush=True)
    if k=='sbo': n,M1,_,_=load(H+'/../vconj/vfail1.txt'); return sbo_part((M1,n,j[1],4))
    if k=='ag':
        P=[(x,y) for x in range(3) for y in range(3)]
        M=[sum(1<<i for i in c) for c in itertools.combinations(range(9),3) if any(sum(P[i][k] for i in c)%3 for k in (0,1))]
        print('AG(2,3): bases',len(M),'matroid',is_matroid(M,9),'strictly SBO',sbo_part((M,9,0,1)),flush=True)
if __name__=='__main__':
    from multiprocessing import Pool
    jobs=[('ctrl',),('trans',),('ag',)]+[('sbo',k) for k in range(4)]+[('v',f,e,None) for f in ('vfail1.txt','vfail2.txt') for e in range(6)]+[('v',f,e,1) for f in ('vfail1.txt','vfail2.txt') for e in (0,1)]
    with Pool(6) as pool: res=pool.map(job,jobs,chunksize=1)
    print('vfail1 M1 strictly SBO:',all(r for j,r in zip(jobs,res) if j[0]=='sbo'))
