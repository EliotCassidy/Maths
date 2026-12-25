"""Random rainbow instances from transversal / cotransversal / truncated-free SBO matroids N of rank m on 2m elements
(a_k = 2k, b_k = 2k+1).  Strict SBO check, exact PY query; SS (and J) queries when PY fails."""
import sys, random, itertools, time
from sbolib import sbo
from gpoly import *
from rules2 import light
def transversal_bases(sets, n):
    m=len(sets); out=[]
    for S in itertools.combinations(range(n),m):
        # perfect matching sets<->S ?
        match={}
        def aug(i,seen):
            for e in sets[i]:
                if e in S and e not in seen:
                    seen.add(e)
                    if e not in match or aug(match[e],seen): match[e]=i; return True
            return False
        if all(aug(i,set()) for i in range(m)): out.append(sum(1<<e for e in S))
    return out
def dual(B,n): full=(1<<n)-1; return [full^b for b in B]
rng=random.Random(int(sys.argv[1])); m=int(sys.argv[2]); N=int(sys.argv[3]); n=2*m
stats={}
for t in range(N):
    kind=rng.choice(['T','coT'])
    while True:
        dens=rng.uniform(0.25,0.6)
        if kind=='T':
            sets=[[e for e in range(n) if rng.random()<dens] for _ in range(m)]
            B=transversal_bases(sets,n)
        else:   # dual of a transversal matroid of rank n-m=m (cotransversal = strict gammoid), also SBO
            sets=[[e for e in range(n) if rng.random()<dens] for _ in range(n-m)]
            B=dual(transversal_bases(sets,n),n)
        if B and len(B)<len(list(itertools.combinations(range(n),m)))-5: break
    Bs=set(B)
    V=[tuple(y) for y in itertools.product((0,1),repeat=m) if sum((1<<(2*k)) if y[k] else (1<<(2*k+1)) for k in range(m)) in Bs]
    if len(V)<m+1: continue
    s=sbo(B,n)[:6]
    Q=Poly(V)
    if Q.d<6: stats['lowdim']=stats.get('lowdim',0)+1; continue
    t0=time.time(); Q.face_lattice(); J=full_joins(Q); Cl=light(Q,J)
    r,y,_=uncovered(Q,[join_facets(Q,G0,G1) for G0,G1,ix,tg in Cl if 'PY' in tg])
    rs='-'
    if r!='unsat':
        rs,y2,_=uncovered(Q,[join_facets(Q,G0,G1) for G0,G1,ix,tg in Cl if 'SS' in tg])
    stats[(kind,s,r,rs)]=stats.get((kind,s,r,rs),0)+1
    print(t,kind,s,'dim',Q.d,'#V',len(V),'facets',len(Q.fac),'PY',r,'SS',rs,round(time.time()-t0,1),(sets if r!='unsat' else ''),flush=True)
print(stats)
