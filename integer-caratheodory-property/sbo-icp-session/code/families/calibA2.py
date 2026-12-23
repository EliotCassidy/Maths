"""sampling power: how often do the run.py point generators hit the (open) failure regions of single coordinates
in Example A / B / D, where exact z3 shows such regions exist?"""
import itertools, random, sys
sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code/general')
from famlib import *
exec(open('calibA.py').read().split("I=Inst")[0])
Bm=[x for x in (sum(1<<i for i in c) for c in itertools.combinations(range(8),4)) if x not in [0b11110000]+[(0b1111&~(1<<i))|(1<<(4+i)) for i in range(4)]]
from exD_load import load
n,B1,B2,VD=load()
for lab,(M,Pm,nn) in (('ExA',(A,P,8)),('ExB',(Bm,P,8)),('ExD',(B1,B2,10))):
    C=sorted(set(M)&set(Pm)); V=[tuple((b>>i)&1 for i in range(nn)) for b in C]
    I=Inst(V,ineqs=candidate_ineqs(M,Pm,nn)); rng=random.Random(3)
    for kinds in (('dir','nearfac','fcen','wk','inbad'),('inbad',)):
        Pts=gen_points(I,rng,3000,kinds=kinds); R=[r for r in I.test([l for k,l in Pts]) if r]
        hit=sum(1 for r in R if r['nfail']>0); mx=max(r['nfail'] for r in R)
        print(lab,kinds,'points',len(R),'with a failing coordinate',hit,'max simultaneous',mx,flush=True)
    I.close()
