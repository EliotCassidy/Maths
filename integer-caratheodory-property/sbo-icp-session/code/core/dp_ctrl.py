import sys, itertools, numpy as np
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, dp_avoid, mats
# K4 edges: 0=12,1=34 | 2=13,3=24 | 4=14,5=23 ; triangles: 123={12,13,23}={0,2,5}, 124={0,3,4}, 134={2,1,4}... compute
ed=[(1,2),(3,4),(1,3),(2,4),(1,4),(2,3)]
tri=[]
for T in itertools.combinations(range(1,5),3):
    tri.append(sum(1<<i for i,(a,b) in enumerate(ed) if a in T and b in T))
CH=tri; M1=cert.sparse_paving(6,3,CH)
M2=mats.partition([[0,1],[2,3],[4,5]],[1,1,1],6)
C=sorted(set(M1)&set(M2)); print('common',len(C))
V=np.array([[(x>>j)&1 for j in range(6)] for x in C],dtype=float); p=V.mean(0); print(p)
R=cert.rank_table(M2,6); rng=np.random.default_rng(0)
for e in range(6):
    vs=dp_avoid.split_vertices(R,6,3,e,p,30,rng)
    good=[1 for q0,q1 in vs if all((q1[[j for j in range(6) if H>>j&1]].sum()<=2-1e-7) if H>>e&1 else (q0[[j for j in range(6) if H>>j&1]].sum()<=2-1e-7) for H in CH)]
    print(e,len(vs),'avoiding',len(good))
