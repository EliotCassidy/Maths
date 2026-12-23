# Lemma A check (z3, exact): v=0 (v-centric coords, delta=p), x=1_D captures v, x'=1_{D'^c}... i.e. vbar captured by x' with
# D' = vbar ^ x'.  Claim: if v, vbar not in X (D != [m], D' != [m]) and both captured, then x == x'.
# Parametrise by a=|D\D'|, b=|D'\D|, c=|D∩D'|, r=|outside|; x != x' iff c+r>=1 (and code needs c+r>=2).
import sys
from pycore import *
M=int(sys.argv[1])
for m in range(3,M+1):
    bad=[]; n=0
    for a in range(m+1):
        for b in range(m+1-a):
            for c in range(m+1-a-b):
                r=m-a-b-c
                if c+r<1: continue           # x == x'
                Dset=list(range(0,a))+list(range(a+b,a+b+c)); Dp=list(range(a,a+b+c))
                D=sum(1<<k for k in Dset); Dq=sum(1<<k for k in Dp)
                F=(1<<m)-1
                if D==F or Dq==F: continue    # x = vbar or x' = v
                if pc(D)<3 or pc(Dq)<3: continue
                v=0; vb=F; x=D; xp=vb^Dq
                P=[z3.Real('p%d'%i) for i in range(m)]
                s=z3.Solver()
                for i in range(m): s.add(P[i]>0,P[i]<1)
                for (u,y) in ((v,x),(vb,xp)):
                    S=z3.Sum([zq(P,y,k) for k in range(m)])-1
                    s.add(S>0); DD=u^y; d=pc(DD)
                    for k in range(m):
                        if bit(DD,k): s.add((d-1)*zq(P,y,k)>S)
                n+=1
                if s.check()!=z3.unsat: bad.append((a,b,c,r))
    print('m',m,'configs',n,'violations',bad,flush=True)
