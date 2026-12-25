"""Which capture constraints are needed for Lemma B' (t=1)?  use='F1' : only k in F1 constraints; 'all': all k."""
import sys, z3
from lemB_types import TYPES
def comps(m,k):
    if k==1: yield (m,); return
    for a in range(m+1):
        for r in comps(m-a,k-1): yield (a,)+r
def query(n,use):
    P=[z3.Real('p%d'%i) for i in range(9)]; s=z3.Solver()
    for i in range(9):
        if n[i]: s.add(P[i]>0,P[i]<1)
    q1=lambda i: P[i] if TYPES[i][2]==0 else 1-P[i]
    S0=z3.Sum([n[i]*P[i] for i in range(9) if TYPES[i][0]]+[z3.RealVal(0)])-1
    S1=z3.Sum([n[i]*q1(i) for i in range(9) if TYPES[i][1]]+[z3.RealVal(0)])-1
    s.add(S0>0,S1>0,S1>=S0)
    for wv in (0,1):
        wk=lambda i: TYPES[i][3]^wv
        dl=lambda i: P[i] if wk(i)==0 else 1-P[i]
        D=[i for i in range(9) if TYPES[i][1] and (wk(i)!=TYPES[i][2])]
        Dc=[i for i in range(9) if TYPES[i][1] and (wk(i)==TYPES[i][2])]
        d=sum(n[i] for i in D)
        if d<3: return 'trivial'
        num=z3.Sum([n[i]*dl(i) for i in D]+[z3.RealVal(0)])-z3.Sum([n[i]*dl(i) for i in Dc]+[z3.RealVal(0)])
        for i in range(9):
            if n[i] and (use=='all' or (use=='F1' and TYPES[i][1]) or (use=='D' and i in D)): s.add(num>(d-1)*dl(i))
    return str(s.check())
if __name__=='__main__':
    M=int(sys.argv[1]); use=sys.argv[2]
    for m in range(3,M+1):
        c={}
        for n in comps(m,9):
            if n[1]+n[3]+n[5]!=1: continue
            if n[2]+n[3] < 2+n[8] or sum(n[:6])<2 or sum(n[:4])+n[6]+n[7]<2: continue
            r=query(n,use)
            if r=='trivial': continue
            c[r]=c.get(r,0)+1
            if r=='sat' and c[r]<=3: print('SAT',n)
        print(m,use,c,flush=True)
