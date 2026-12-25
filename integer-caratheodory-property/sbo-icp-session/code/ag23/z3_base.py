"""One z3 query over ALL loopless rank-3 matroids N on S (S subset of AG(2,3)) and all p>0 on S:
is there (N,p) where no single common base can be peeled ('rule 1') [and no admissible 2-mixture: added lazily, rule 2]"""
import sys, itertools, time, z3
from fractions import Fraction as Fr
P=[(x,y) for x in range(3) for y in range(3)]
def colAG(a,b,c): return all((P[a][k]+P[b][k]+P[c][k])%3==0 for k in (0,1))
LINES=[c for c in itertools.combinations(range(9),3) if colAG(*c)]
def val(m,x):
    v=m.eval(x,model_completion=True); return Fr(v.numerator_as_long(),v.denominator_as_long())
class Prob:
    def __init__(s,S,mode,e,simple=False,seed=0,tactic=None):
        s.S=S; s.mode=mode; s.e=e; s.sol=z3.Solver(); s.sol.set('random_seed',seed)
        s.p={x:z3.Real('p%d'%x) for x in S}; s.m=z3.Real('m')
        s.par={}; s.col={}
        for a,b in itertools.combinations(S,2): s.par[a,b]=z3.Bool('par%d%d'%(a,b))
        for t in itertools.combinations(S,3): s.col[t]=z3.Bool('col%d%d%d'%t)
        A=s.sol.add; PA=s.PA; CO=s.CO; p=s.p; m=s.m
        for a,b,c in itertools.permutations(S,3):
            if a<b: A(z3.Implies(z3.And(PA(a,c),PA(b,c)),PA(a,b)))
            if a<b: A(z3.Implies(PA(a,b),CO(a,b,c)))
        for a,b in itertools.combinations(S,2):
            for c,d in itertools.combinations([x for x in S if x not in(a,b)],2):
                A(z3.Implies(z3.And(CO(a,b,c),CO(a,b,d),z3.Not(PA(a,b))),z3.And(CO(a,c,d),CO(b,c,d))))
        if simple:
            for v in s.par.values(): A(z3.Not(v))
        A(m>0); A(z3.Sum(list(p.values()))==3)
        for x in S: A(p[x]>=m)
        s.pK={}
        for x in S:
            s.pK[x]=z3.Real('K%d'%x); A(s.pK[x]==p[x]+z3.Sum([z3.If(PA(x,y),p[y],0) for y in S if y!=x]))
            A(z3.Or(s.pK[x]<=1-m,s.pK[x]==1))
        s.pL={}
        for a,b in itertools.combinations(S,2):
            s.pL[a,b]=z3.Real('L%d%d'%(a,b)); A(s.pL[a,b]==p[a]+p[b]+z3.Sum([z3.If(CO(a,b,y),p[y],0) for y in S if y not in(a,b)]))
            A(z3.Implies(z3.Not(PA(a,b)),s.pL[a,b]<=2))
        s.L1=[[x for x in L if x in S] for L in LINES]; s.L1=[L for L in s.L1 if len(L)==3]
        for L in s.L1: A(p[L[0]]+p[L[1]]+p[L[2]]<=2)
        A(p[e]==m if mode=='inc' else s.pK[e]==1-m)
        s.cand=[v for v in itertools.combinations(S,3) if not colAG(*v) and (mode!='inc' or e in v)]
        for v in s.cand: A(s.bad(((v,m),)))
    def PA(s,a,b): return s.par[min(a,b),max(a,b)]
    def CO(s,a,b,c): return s.col[tuple(sorted((a,b,c)))]
    def bad(s,mix):
        """mix: tuple of (base, amount) with amounts summing to m. True iff not all v eligible or some constraint fails"""
        S=s.S;p=s.p;m=s.m; c=[]
        for v,l in mix:
            c.append(s.col[v])
            if s.mode=='om': c+= [z3.Or([s.PA(s.e,x) if x!=s.e else z3.BoolVal(True) for x in v])]
            for x in S:
                if x not in v: c.append(z3.And(s.pK[x]==1,*[z3.Not(s.PA(x,y)) for y in v]))
        for L in s.L1:
            h=[(sum(x in L for x in v),l) for v,l in mix]
            c.append(p[L[0]]+p[L[1]]+p[L[2]]-2+2*m>z3.Sum([a*l for a,l in h if a]+[z3.RealVal(0)]))
        for a,b in itertools.combinations(S,2):
            t=[]
            for v,l in mix:
                for x in v: t.append(l if x in(a,b) else z3.If(s.CO(a,b,x),l,0))
            c.append(z3.And(z3.Not(s.PA(a,b)),s.pL[a,b]-2+2*m>z3.Sum(t)))
        return z3.Or(c)
def show(P_,m):
    S=P_.S; t=lambda x: z3.is_true(m.eval(x,model_completion=True))
    p={x:val(m,P_.p[x]) for x in S}; cls=[];seen=set()
    for x in S:
        if x in seen: continue
        K=[x]+[y for y in S if y!=x and t(P_.PA(x,y))]; seen|=set(K); cls.append(K)
    ln=set()
    for a,b in itertools.combinations(S,2):
        if not t(P_.PA(a,b)): ln.add(tuple(sorted([a,b]+[y for y in S if y not in(a,b) and t(P_.CO(a,b,y))])))
    mm=val(m,P_.m)
    return dict(p={k:str(v) for k,v in p.items()},m=str(mm),classes=[K for K in cls if len(K)>1],crit=[(L,str(sum(p[x] for x in L)-2+2*mm)) for L in sorted(ln) if sum(p[x] for x in L)>2-2*mm],critAG=[(L,str(sum(p[x] for x in L)-2+2*mm)) for L in P_.L1 if sum(p[x] for x in L)>2-2*mm],nlines=len(ln)),p,mm,cls,sorted(ln)
