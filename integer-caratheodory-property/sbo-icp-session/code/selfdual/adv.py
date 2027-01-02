"""Points at centres of bad cells. args: seed secs sizes"""
import sys,time,numpy as np

import split as dm; from split import *
rng=dm.rng
# control: the tetrahedron has no saturated split at its centre
V,f=support([0,3,5,6],3); print('control tetrahedron idp',idp2(V,f,3),[split(V,3,np.array([.5]*3),e,40)[0] for e in range(3)])
t0=time.time(); st=dict(idp=0,pts=0,firstbad=0,efail=0,fail=0,hardest=0); mis=[]
while time.time()-t0<secs:
    n=rng.choice(ns); M,F=rand(n)
    if len(F)<n+2: continue
    V,f=support(F,n)
    if np.linalg.matrix_rank(V-V[0])<n or not idp2(V,f,n): continue
    st['idp']+=1
    w=np.array([rng.random()**3 for _ in F]); p=(w/w.sum())@V
    for step in range(8):                     # walk: go to a point of a bad cell, biased to few supports
        E=[e for e in range(n) if 1e-6<p[e]<1-1e-6]
        if not E: break
        st['pts']+=1; good=0; tot=0; nxt=None
        for e in E:
            t,i=split(V,n,p,e,30)
            if not i: continue
            st['firstbad']+=i[0]>1; tot+=len(i)
            if t: good+=1
            else: st['efail']+=1; mis.append((n,F,p.tolist(),e))
        if not good: st['fail']+=1; print('FAIL',n,M,F,p.tolist(),flush=True); break
        st['hardest']=max(st['hardest'],tot/len(E))
        # new point: random weights on a random basic support for p (an LP vertex), which lies in the same kind of cell
        c=np.array([rng.gauss(0,1) for _ in F]); r=linprog(c,A_eq=np.vstack([V.T,np.ones(len(V))]),b_eq=np.append(p,1),method='highs-ds')
        if r.status: break
        B=np.where(r.x>1e-9)[0]; D=abs(round(np.linalg.det(np.hstack([V[B],np.ones((len(B),1))])))) if len(B)==n+1 else 0
        if D>1 or rng.random()<.3: w=np.array([rng.random()+.2 for _ in B]); p=(w/w.sum())@V[B]
        else: w=np.array([rng.random()**3 for _ in F]); p=(w/w.sum())@V
print(ns,st)
bad=0
for n,F,p,e in mis[:12]:
    V,f=support(F,n); t,i=split(V,n,np.array(p),e,600); bad+=t is None
    if t is None: print('coordinate without saturated split',n,F,[round(x,6) for x in p],e,'sizes',sorted(set(i)))
print('missed coordinates retried',len(mis[:12]),'still none',bad)
