"""Class-symmetrised LP for exceptional configuration; maximise margin eps; print dual multipliers (Farkas pattern)."""
import sys, numpy as np
from scipy.optimize import linprog
# variables: qk, mu, eta, ta, tb, tc, Nr, eps
V=['qk','mu','eta','ta','tb','tc','Nr','eps']; I={v:i for i,v in enumerate(V)}
def lin(**kw):
    a=np.zeros(len(V)); c0=0.0
    for k,v in kw.items():
        if k=='c': c0=v
        else: a[I[k]]=v
    return a,c0
def run(a,b,c,r,case):
    cons=[]  # (name, vec, const) meaning vec.x + const >= eps  (strict) or >=0 (weak flag)
    def add(name,expr,strict=True): cons.append((name,expr,strict))
    # helper: expressions as dict
    def E(**kw): return kw
    def addE(name,e,strict=True): add(name,e,strict)
    # s_x = a(1+ta)/2 + b(1+tb)/2 - eta + c(1-tc)/2 + Nr
    sx=dict(c=(a+b+c)/2, ta=a/2, tb=b/2, tc=-c/2, eta=-1, Nr=1)
    S=dict(c=(a+b+c)/2, ta=-a/2, tb=-b/2, tc=-c/2, Nr=1, qk=-1)
    Rp=dict(c=b/2, tb=-b/2, Nr=1)  # R' = sum_B n + Nr
    sumq_D=dict(c=(a+c)/2, ta=a/2, tc=c/2)
    def comb(*args):
        out={}
        for coef,d in args:
            for k,v in d.items(): out[k]=out.get(k,0)+coef*v
        return out
    if case=='i': sxp=comb((1,sumq_D),(1,dict(eta=-1)),(1,Rp)); dp=a+c; kk=None
    elif case=='ii': sxp=comb((1,sumq_D),(1,dict(qk=-1)),(1,Rp)); dp=a+c+1; kk='eta'
    else: sxp=comb((1,sumq_D),(1,dict(mu=-1)),(1,Rp)); dp=a+c+1; kk='eta'
    for v in ['qk','mu','eta']: add('pos_'+v,{v:1})
    for cl,n in (('ta',a),('tb',b),('tc',c)):
        if n: add('lo_'+cl,{cl:1,'c':1}); add('hi_'+cl,{cl:-1,'c':1})
    if r: add('Nr',{'Nr':1})
    add('eta-mu',{'eta':1,'mu':-1},False)
    add('S>0',S); add('min_x',comb((1,sx),(-1,S)),False); add('min_xp',comb((1,sxp),(-1,S)),False)
    d1=a+b
    add('cx_mu',comb((1,{'mu':d1}),(-1,sx)))
    if a: add('cx_a',comb((1,{'c':d1/2,'ta':d1/2}),(-1,sx)))
    if b: add('cx_b',comb((1,{'c':d1/2,'tb':d1/2}),(-1,sx)))
    e=dp-1
    if kk: add('cxp_eta',comb((1,{'eta':e}),(-1,sxp)))
    if a: add('cxp_a',comb((1,{'c':e/2,'ta':e/2}),(-1,sxp)))
    if c: add('cxp_c',comb((1,{'c':e/2,'tc':e/2}),(-1,sxp)))
    # LP: max eps s.t. expr - eps*strict >=0, qk+mu+eta=1, Nr=0 if r==0
    A=[];bv=[];names=[]
    for name,e_,st in cons:
        row=np.zeros(len(V)); const=0
        for k,v in e_.items():
            if k=='c': const+=v
            else: row[I[k]]+=v
        if st: row[I['eps']]-=1
        A.append(-row); bv.append(const); names.append(name)
    Aeq=[np.eye(len(V))[0]+np.eye(len(V))[1]+np.eye(len(V))[2]]; beq=[1]
    if not r: Aeq.append(np.eye(len(V))[I['Nr']]); beq.append(0)
    bounds=[(None,None)]*len(V); bounds[I['eps']]=(None,1)
    cvec=np.zeros(len(V)); cvec[I['eps']]=-1
    res=linprog(cvec,A_ub=np.array(A),b_ub=np.array(bv),A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=bounds,method='highs')
    duals=res.ineqlin.marginals
    return -res.fun, {n:round(-d,4) for n,d in zip(names,duals) if abs(d)>1e-9}
case=sys.argv[1]
for a in range(0,6):
  for b in range(0,6):
    for c in range(0,6):
      if a+b<2: continue
      if case=='i' and (b+c<2 or a+c<3): continue
      if case!='i' and (b+c<1 or a+c+1<3): continue
      for r in (0,1):
        eps,du=run(a,b,c,r,case)
        print(a,b,c,r,'eps=%.4f'%eps, du if eps<=1e-9 else 'FEASIBLE')
