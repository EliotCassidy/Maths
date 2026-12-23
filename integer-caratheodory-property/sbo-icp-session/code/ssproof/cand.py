import sys, z3, time
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4')
import lib
from math import gcd
L=open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/cand15b.txt').read().split('\n')
n=int(L[0]); B1=set(map(int,L[1].split()[2:])); B2=set(map(int,L[2].split()[2:]))
print('ranks',L[1].split()[:2],L[2].split()[:2])
C=sorted(B1&B2); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
print('common bases',len(V))
t=time.time(); dim,eqs,fs=lib.facets(V); print('dim',dim,'facets',len(fs),time.time()-t)
X=[z3.Real('x%d'%i) for i in range(n)]
s=z3.Solver(); s.add(lib.relint_expr(V,X))
v0=V[0]
for v in V:
    bads=[]
    for a,b,F in fs:
        g=0
        for w in V: g=gcd(g,abs(sum(ai*(wi-ui) for ai,wi,ui in zip(a,w,v0))))
        av=sum(ai*vi for ai,vi in zip(a,v)); dist=(b-av)//g
        if dist>=2:
            lam=z3.Sum([a[i]*(X[i]-v[i]) for i in range(n) if a[i]])/(b-av)
            cons=[lam>0,lam<1]
            for a2,b2,F2 in fs:
                if F2==F: continue
                av2=sum(ai*vi for ai,vi in zip(a2,v))
                cons.append(z3.Sum([a2[i]*(X[i]-v[i]) for i in range(n) if a2[i]])<lam*(b2-av2))
            bads.append(z3.And(cons))
    s.add(z3.Or(bads) if bads else z3.BoolVal(False))
r=s.check(); print('PY uncovered-point query:',r)
if r==z3.sat:
    m=s.model(); print([m.eval(x,model_completion=True) for x in X])
