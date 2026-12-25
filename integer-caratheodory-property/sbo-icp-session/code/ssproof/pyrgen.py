# Pyramid criterion for general full-dim 0/1 polytopes in the 4-cube (all 303 IDP orbits + non-IDP)
import sys, pickle, time
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4')
import lib, z3
from fractions import Fraction as Fr
E=pickle.load(open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4/enum4.pkl','rb')) if False else None
n=4; Pts=lib.cube_pts(n)
import os
src='/private/tmp/claude-501/s/818939804822/scratchpad/w3/enum4.pkl'
if not os.path.exists(src): src='/Users/cassidy/Documents/Maths/sbo-icp-session/code/dim4/enum4.pkl'
E=pickle.load(open(src,'rb'))
X=[z3.Real('x%d'%i) for i in range(n)]
def run(mask):
    V=[Pts[i] for i in range(16) if mask>>i&1]
    dim,eqs,fs=lib.facets(V)
    s=z3.Solver(); s.add(lib.relint_expr(V,X))
    for v in V:
        bads=[]
        for a,b,F in fs:
            av=sum(ai*vi for ai,vi in zip(a,v)); dist=b-av
            if dist==0: continue
            if dist>=2:
                lam=z3.Sum([a[i]*(X[i]-v[i]) for i in range(n)])/dist
                cons=[lam>0,lam<1]
                for g,h,G in fs:
                    if G==F: continue
                    gv=sum(gi*vi for gi,vi in zip(g,v))
                    cons.append(z3.Sum([g[i]*(X[i]-v[i]) for i in range(n)])<lam*(h-gv))
                bads.append(z3.And(cons))
        s.add(z3.Or(bads) if bads else z3.BoolVal(False))
    return s.check()
res={'idp':[],'non':[]}
for tag in ('idp','nonidp'):
    for item in E[tag]:
        mask=item[0]; r=run(mask)
        res['idp' if tag=='idp' else 'non'].append((mask,str(r)))
print('IDP orbits:',len(res['idp']),'PY fails:',[m for m,r in res['idp'] if r!='unsat'])
print('nonIDP orbits:',len(res['non']),'PY fails:',sum(1 for m,r in res['non'] if r!='unsat'))
pickle.dump(res,open('pyrgen4.pkl','wb'))
