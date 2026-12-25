"""Lemma B' (subcube version) by type-symmetrisation.
K0=(F0,c0=0), K1=(F1,c1), w with |(w xor c0) cap F0| = t.  Ask: exists p in (0,1)^m with s0>0, s1>=s0,
K1 captures w and wbar?  Feasible set is convex and symmetric inside each coordinate type, so WLOG p constant per type.
Types (inF0,inF1,c1,w): see TYPES.  Exhaustive over counts with total m<=M."""
import sys, itertools, z3
TYPES=[(1,1,0,0),(1,1,0,1),(1,1,1,0),(1,1,1,1),(1,0,0,0),(1,0,0,1),(0,1,0,0),(0,1,0,1),(0,0,0,0)]
def query(n, minslack=True, extra=None):
    P=[z3.Real('p%d'%i) for i in range(9)]; s=z3.Solver()
    for i in range(9):
        if n[i]: s.add(P[i]>0,P[i]<1)
    q0=lambda i: P[i]                       # |p-c0| on F0, c0=0
    q1=lambda i: P[i] if TYPES[i][2]==0 else 1-P[i]
    S0=z3.Sum([n[i]*q0(i) for i in range(9) if TYPES[i][0]]+[z3.RealVal(0)])-1
    S1=z3.Sum([n[i]*q1(i) for i in range(9) if TYPES[i][1]]+[z3.RealVal(0)])-1
    s.add(S0>0,S1>0)
    if minslack: s.add(S1>=S0)
    for wv in (0,1):   # wv=0: w ; wv=1: wbar
        wk=lambda i: TYPES[i][3]^wv
        dl=lambda i: P[i] if wk(i)==0 else 1-P[i]
        D=[i for i in range(9) if TYPES[i][1] and (wk(i)!=TYPES[i][2])]
        Dc=[i for i in range(9) if TYPES[i][1] and (wk(i)==TYPES[i][2])]
        d=sum(n[i] for i in D)
        if d<3: return 'trivial'
        num=z3.Sum([n[i]*dl(i) for i in D]+[z3.RealVal(0)])-z3.Sum([n[i]*dl(i) for i in Dc]+[z3.RealVal(0)])
        for i in range(9):
            if n[i]: s.add(num>(d-1)*dl(i))
    r=s.check()
    return str(r), (s.model() if r==z3.sat else None)
if __name__=='__main__':
    M=int(sys.argv[1]); tset=list(map(int,sys.argv[2].split(',')))
    cnt={}
    for m in range(3,M+1):
        for n in itertools.product(range(m+1),repeat=9):
            if sum(n)!=m: continue
            t=n[1]+n[3]+n[5]
            if t not in tset: continue
            if n[2]+n[3] < 2+n[8]: continue          # paving: delta(K0,K1) >= 2+|S0 cap S1|
            if sum(n[:6])<2 or sum(n[:4])+n[6]+n[7]<2: continue
            r=query(n)
            if r=='trivial': continue
            cnt[r[0]]=cnt.get(r[0],0)+1
            if r[0]=='sat': print('SAT',m,t,n,r[1],flush=True)
        print('m',m,cnt,flush=True)
