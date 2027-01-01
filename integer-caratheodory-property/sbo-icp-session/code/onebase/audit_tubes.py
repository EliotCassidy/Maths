"""Independent audit of Lemma 5: linear implications over unbounded integers are checked by
enumerating the finitely many possible blocking slacks; then each system of linear inequalities in the
remaining parameters is refuted by exact Fourier-Motzkin elimination with integer tightening."""
from fractions import Fraction
from math import gcd
from itertools import product
F=[(a,b) for a in(-1,0,1) for b in(-1,0,1)]
def norm(r):
    *c,k=r; g=0
    for t in c: g=gcd(g,t)
    if g==0: return r
    return tuple(t//g for t in c)+(k//g,)     # c.x+k>=0 over integers, k floored
def infeasible(rows,n):
    rows={norm(r) for r in rows}
    for v in range(n):
        pos=[r for r in rows if r[v]>0]; neg=[r for r in rows if r[v]<0]
        new={r for r in rows if r[v]==0}
        for p in pos:
            for q in neg: new.add(norm(tuple(-q[v]*a+p[v]*b for a,b in zip(p,q))))
        rows=new
        best={}
        for r in rows:
            best[r[:-1]]=min(r[-1],best.get(r[:-1],r[-1]))
        rows={c+(k,) for c,k in best.items()}
        if any(not any(r[:-1]) and r[-1]<0 for r in rows): return True
    return False
def run(pts,targets,n,pre,KM=2,LM=6):
    """pts: list of (d,x,y), each an affine row in n variables (tuple length n+1). A violation of the
    lemma needs, for every target, a slack f+lam*d+kap nonnegative on pts and <=-1 at the target."""
    const=[p for p in pts if all(not any(c[:-1]) for c in p)]
    opts=[]
    for T in targets:
        o=[]
        for f in F:
            for kap in range(0,KM+1):
                for lam in range(-LM,LM+1):
                    if f[0]*T[1]+f[1]*T[2]+lam*T[0]+kap>-1: continue
                    if any(f[0]*p[1][-1]+f[1]*p[2][-1]+lam*p[0][-1]+kap<0 for p in const): continue
                    rows=[tuple(f[0]*a+f[1]*b+lam*d for d,a,b in zip(*p)) for p in pts]
                    rows=[r[:-1]+(r[-1]+kap,) for r in rows]
                    if infeasible(rows+pre,n): continue
                    o.append((f,kap,lam,rows))
        opts.append(o)
    surv=[]
    for ch in product(*opts):
        if not infeasible(sum((c[3] for c in ch),[])+pre,n): surv.append([c[:3] for c in ch])
    return [len(o) for o in opts],surv
# degrees (-1,-1,0), h=2.  variables g,p,j,E ; rows (g,p,j,E,1)
C=lambda k:(0,0,0,0,k)
def L(g=0,p=0,j=0,E=0,k=0): return (g,p,j,E,k)
neg=lambda r:tuple(-t for t in r)
bad=0
for eta in(1,-1):
  for sg in(1,-1):
    for c in (1,):
      e1=(C(-1),L(p=1),L(j=1)); e3=(C(0),L(g=1),C(0)); e2=(C(-1),L(k=-1,g=-1,p=-1),L(j=-1))
      gens=[e1,e2,e3];pts=[]
      for m in range(8):
        q=[C(0)]*3
        for i in range(3):
          if m>>i&1: q=[tuple(a+b for a,b in zip(u,v)) for u,v in zip(q,gens[i])]
        pts.append(tuple(q))
      old=[(C(2),C(1),C(0)),(C(2-eta),C(1),C(0)),(L(E=1),C(0),C(1)),(L(E=1,k=eta),C(0),C(1))]
      pts+=old+[tuple(neg(c) for c in q) for q in old]
      pre=[L(g=sg,k=-1),L(j=1,k=-1)]
      n,s=run(pts,[(0,a,b) for a in(1,-1) for b in(1,-1)],4,pre)
      print("degrees (-1,-1,0) eta",eta,"sign g",sg,"blocking options",n,"survivors",len(s)); bad+=len(s)
# tubes with |c'|>=2: variables E
for h,n1 in((1,-1),(1,3),(3,1)):
  for eta in(1,-1):
    for s in(1,-1):
      K=lambda k:(0,k)
      P=[(0,0),(h,1),(-h,-1)]+[(h-eta,1),(eta-h,-1)]
      P+=[(s*i,s*i*n1) for i in(1,2)]+[(-h-s*i,-1-s*i*n1) for i in(1,2)]
      pts=[(K(d),K(x),K(0)) for d,x in P]
      pts+=[((t,t*o),K(0),K(t)) for t in(1,-1) for o in(0,eta)]
      T=[(s,s*n1,y) for y in(-1,1)]  # one step from (s;s*n1,0), which is in P, so the slack is zero there
      # one target with no option suffices
      good=[t for t in T if run(pts,[t],1,[],60,20)[0][0]==0]
      print("tube h",h,"n1",n1,"eta",eta,"side",s,"points forced in P",good[:2]); bad+=not good
print("PASS" if not bad else "FAIL")
