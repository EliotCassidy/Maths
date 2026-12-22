import itertools as I,sys
from split import *
E='abcdepq'; ix={c:i for i,c in enumerate(E)}; n=7
m=lambda s:sum(1<<ix[c] for c in s)
nonb={m(t) for t in ('eab','ecd','pad','qbc')}
B1=[m(''.join(t)) for t in I.combinations(E,3) if m(''.join(t)) not in nonb]
B2=[m(x+y+z) for x in 'ac' for y in 'bd' for z in 'epq']
P=Pair(n,B1,B2); print('common bases',sorted(''.join(c for c in E if b>>ix[c]&1) for b in P.C))
for s in (1,3):
    w=[11*s,11*s,11*s,11*s,8*s,7*s,7*s]; k=22*s
    res={}
    for e in range(n):
        r=w[e]
        if not 1<=r<=k-1: continue
        pts=list(P.points(w,e,r,k)); nv=sum(P.is_vertex(y,w,e,r,k) for y in pts); res[E[e]]=(len(pts),nv)
    print('scale',s,'k',k,'w',w,'per element (integral points, integral vertices):',res,flush=True)
