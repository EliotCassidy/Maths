"""Single cap: M1 = sparse paving with exactly one circuit-hyperplane H (a laminar matroid), M2 any SBO matroid
(here: certified non-gammoid V8 extensions, relabelled, and gammoids). Q = conv(B(M2) minus H).
Exact enumeration of all split joins (fam) and their indices: count bad joins, per element status."""
import sys, random, json, itertools
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import cert, mops, seeds16, t_core, caps_classify
from famlib import Inst, candidate_ineqs
def popc(x): return bin(x).count('1')
cnt,seed,kind=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
rng=random.Random(seed); n8,V8,_=cert.vamos()
pool=[E for L,E in seeds16.random_extensions(V8,8,150,rng,maxgen=3) if mops.sbo(E,9)]
tot={}; done=0
while done<cnt:
    if kind=='vam':
        E=rng.choice(pool); perm=list(range(9)); rng.shuffle(perm); M2=mops.relabel(E,perm)
    else:
        M2,_=t_core.rand_M2(rng,9,4,kind,pool)
        if not M2 or not mops.sbo(M2,9): continue
    H=rng.choice(M2); M1=cert.sparse_paving(9,4,[H])
    C=sorted(set(M2)-{H})
    if len(C)<10 or len(C)>80 or t_core.dimV(C,9)<5: continue
    done+=1
    st,nb,nv=caps_classify.analyse(9,M1,[H],M2,None)
    print(json.dumps(dict(nV=nv,nbad=nb,stats=st)),flush=True)
    for k,v in st.items(): tot[k]=tot.get(k,0)+v
print('TOTAL',json.dumps(tot))
