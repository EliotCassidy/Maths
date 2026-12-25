"""Class P (paving M1, partition M2): for each fractional e, exact z3 query 'exists p in int Q with every vertex at e bad'.
Record block size and capacity of e's block.  SBO optional (argv)."""
import sys, random, time
from lib9 import *
from allbad import ss_joins, allbad_point
seed=int(sys.argv[1]); N=int(sys.argv[2]); minb=int(sys.argv[3]); needsbo=sys.argv[4]=='1'
dmax=int(sys.argv[5]) if len(sys.argv)>5 else 5
rng=random.Random(seed); done=0
while done<N:
    n=rng.randint(7,10); r=rng.randint(2,min(5,n-3))
    hyps=random_paving(n,r,rng,tries=rng.randint(6,60),sparse=rng.random()<0.4)
    if not hyps: continue
    part=random_partition(n,r,rng,minb=minb)
    if part is None: continue
    blocks,caps=part
    B1=paving_bases(n,r,hyps); B2=partition_bases(blocks,caps,n)
    C,V=common(B1,B2,n)
    if len(V)<6 or len(V)>30: continue
    d=Chart(V).d
    if d<4 or d>dmax: continue
    if needsbo and sbo(B1,n)!='SBO': continue
    done+=1; t0=time.time()
    Q=Poly(V); Q.face_lattice(); res=[]
    for e in range(n):
        if len({v[e] for v in V})<2: continue
        J=ss_joins(Q,e)
        if all(j[2]==1 for j in J): res.append((e,'nobad')); continue
        y=allbad_point(Q,J)
        k=[i for i,b in enumerate(blocks) if b>>e&1][0]
        res.append((e,(pc(blocks[k]),caps[k]),'ALLBAD' if y else 'ok'))
    print('n=%d r=%d hyps=%s blocks=%s caps=%s dim %d verts %d'%(n,r,hyps,blocks,caps,d,len(V)),res,'%.0fs'%(time.time()-t0),flush=True)
