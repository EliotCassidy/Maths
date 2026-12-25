"""Lemma A' (subcube version), exhaustive by types.  Coordinates typed by (eps,eps') in {-1,0,1}^2:
eps = +1 if k in F, c_k != v_k ; -1 if k in F, c_k = v_k ; 0 if k free in K.   eps' likewise for K' (relative to v).
v captured by K:  delta(D)-delta(F\\D) > (d-1) delta_k  for all k  (D={eps=+1}, d>=3)
vbar captured by K': (1-delta)(D')-(1-delta)(F'\\D') > (d'-1)(1-delta_k) all k  (D'={eps'=-1}, d'>=3)
v,vbar not in K,K':  #{eps=-1}>=1 , #{eps'=+1}>=1.  Distinct subcubes at distance>=2: #{(1,-1),(-1,1)} >= 2.
Claim: infeasible.  (WLOG delta constant on each type: convex + symmetric.)"""
import sys, itertools, z3
T=[(a,b) for a in (-1,0,1) for b in (-1,0,1)]
def comps(m,k):
    if k==1: yield (m,); return
    for a in range(m+1):
        for r in comps(m-a,k-1): yield (a,)+r
def query(n,dmin=2):
    P=[z3.Real('d%d'%i) for i in range(9)]; s=z3.Solver()
    for i in range(9):
        if n[i]: s.add(P[i]>0,P[i]<1)
    D=[i for i in range(9) if T[i][0]==1]; Fm=[i for i in range(9) if T[i][0]==-1]
    Dp=[i for i in range(9) if T[i][1]==-1]; Fp=[i for i in range(9) if T[i][1]==1]
    d=sum(n[i] for i in D); dp=sum(n[i] for i in Dp)
    if d<3 or dp<3 or sum(n[i] for i in Fm)<1 or sum(n[i] for i in Fp)<1: return 'trivial'
    if n[T.index((1,-1))]+n[T.index((-1,1))]<dmin: return 'trivial'
    S=lambda L,f: z3.Sum([n[i]*f(i) for i in L]+[z3.RealVal(0)])
    num=S(D,lambda i:P[i])-S(Fm,lambda i:P[i])
    nump=S(Dp,lambda i:1-P[i])-S(Fp,lambda i:1-P[i])
    for i in range(9):
        if n[i]: s.add(num>(d-1)*P[i], nump>(dp-1)*(1-P[i]))
    r=s.check(); return str(r),(s.model() if r==z3.sat else None)
if __name__=='__main__':
    M=int(sys.argv[1]); dmin=int(sys.argv[2])
    for m in range(3,M+1):
        c={}
        for n in comps(m,9):
            r=query(n,dmin)
            if r=='trivial': continue
            c[r[0]]=c.get(r[0],0)+1
            if r[0]=='sat' and c[r[0]]<=3: print('SAT',m,n,r[1])
        print(m,'dmin',dmin,c,flush=True)
