"""general_decide.py seconds seed 0: for random concrete pairs of grids, decide exactly whether some target admits no removable base through one of the two lightest elements of R. Required for at least seven elements in R."""
import sys,random,itertools as I,time
from fractions import Fraction as Q
secs,seed,embed=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); rnd=random.Random(seed); t0=time.time()
if 1:
    from general import *
    from fractions import Fraction as Q
    V=lambda x:RealVal(str(x))
def grid(q):
    while 1:
        mc,md=rnd.randint(1,5),rnd.randint(1,5); sp=rnd.choice((0,0,.1,.3)); g=[rnd.choice(('PZ','ZP','ZZ')) if rnd.random()<sp else (rnd.randint(1,mc),rnd.randint(1,md)) for _ in range(q)]
        pt={x for x in g if type(x) is tuple}
        if not any(a[0]!=d[0] and a[1]!=d[1] and (a[0],d[1]) in pt and (d[0],a[1]) in pt for a in pt for d in pt): return g
def ind(g,z,r,s): return g[r][z]!='P'!=g[s][z] and g[r][z]!=g[s][z]
def facets(g,w,h,k):
    """(slack, rank, elements of R, specials) from the rank inequalities"""
    R=range(len(g)); F=[]
    for p in set(g): 
        if type(p) is tuple: F.append((1,{r for r in R if g[r]==p},()))
    Z={r for r in R if type(g[r]) is str}
    if Z: F.append((1,Z,()))
    for z in (0,1):
        Pz={r for r in R if g[r][z]=='P'}; F.append((1,Pz,(z,)))
        for l in {g[r][z] for r in R}-{'P','Z'}: F.append((2,Pz|{r for r in R if g[r][z]==l},(z,)))
    return [(r*k-sum(w[e] for e in f)-sum(h[z] for z in s),r,f,s) for r,f,s in F]

cnt={}
while time.time()-t0<secs:
    # exact decision for one pair of grids: elements 0 and 1 are the lightest, is there a target where no base through them is removable
    q=rnd.choice((5,6,7,7,8,9)); g=(grid(q),grid(q)); C=[(r,s,z,y) for r,s in I.combinations(range(q),2) for z in (0,1) if ind(g[0],z,r,s) for y in (0,1) if ind(g[1],y,r,s)]
    if len({e for c in C for e in c[:2]})<q or len({c[2] for c in C})<2 or len({c[3] for c in C})<2: continue
    w=[Real(f'w{i}') for i in range(q)]; h=[[Real(f'h{i}{z}') for z in (0,1)] for i in (0,1)]; k=RealVal(1); S=SolverFor('QF_LRA'); S.set('timeout',30000)
    S.add(Sum(w)==2,w[0]>0,w[0]<=w[1],*[w[1]<=x for x in w[2:]]); S.add([x[0]+x[1]==1 for x in h]+[t>0 for x in h for t in x])
    F=[[(rk*k-Sum([w[e] for e in f])-sum(h[i][z] for z in s),rk,f,s) for _,rk,f,s in facets(g[i],[0]*q,[0,0],0)] for i in (0,1)]
    D=[]
    for i in (0,1):
        for x,rk,f,s in F[i]:
            d=[rk-len({c[0],c[1]}&f)-sum(t in s for t in ((c[2],),(c[3],))[i]) for c in C]; assert min(d)>=0
            S.add(x>0 if max(d) else x==0); D.append((x,d))
    for n,(r,s,z,y) in enumerate(C):
        if r>1: continue
        a=Real(f'a{n}'); S.add(a<=w[r],a<=w[s],a<=h[0][z],a<=h[1][y],*[a<=x for x,d in D if d[n]==1]); S.add(Or([BoolVal(False)]+[x<d[n]*a for x,d in D if d[n]>1]))
    r=S.check(); cnt[q,str(r)]=cnt.get((q,str(r)),0)+1
    if q>=7 and r!=unsat: print('FAILS',g,r); sys.exit(1)
print('seed',seed,dict(sorted(cnt.items())))
