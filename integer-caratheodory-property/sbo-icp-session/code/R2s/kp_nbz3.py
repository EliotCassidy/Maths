"""Exact z3: with x0 a min-slack codeword, can ALL neighbours x0[k->g] be bad apexes?  (K', any code, mixed sizes)
Also RULE=pair2: test 'w_r2 or w_r5 good' (r2: global argmin off-x0 entry; r5: argmin off-x0 entry within size>=3 blocks)."""
import sys, random, itertools, os
from z3 import *
from kp_rules import dist, random_code
sizes=list(map(int,sys.argv[1].split(','))); rng=random.Random(int(sys.argv[2])); ncodes=int(sys.argv[3]); m=len(sizes)
RULE=os.environ.get('RULE','nb')
fails=0; q=0
for c in range(ncodes):
    X=random_code(sizes,rng,rng.randint(2,60))
    P=[[Real('p%d_%d'%(k,i)) for i in range(s)] for k,s in enumerate(sizes)]
    def sl(x): return Sum([1-P[k][x[k]] for k in range(m)])-1
    def bad(v):
        Y2=[y for y in X if dist(v,y)==2]; dis=[]
        for x in X:
            d=dist(v,x)
            if d>=3: dis.append(And([sl(x)<(d-1)*P[k][v[k]] for k in range(m)]+[sl(x)<(d-1)*sl(y) for y in Y2]))
        return Or(dis) if dis else BoolVal(False)
    base=[]
    for k in range(m): base+=[Sum(P[k])==1]+[P[k][i]>0 for i in range(sizes[k])]
    base+=[sl(y)>0 for y in X]
    for x0 in X:
        nbs=[(k,g) for k in range(m) for g in range(sizes[k]) if g!=x0[k]]
        def nbv(k,g): w=list(x0); w[k]=g; return tuple(w)
        if RULE=='nb':
            S=Solver(); S.add(base); S.add([sl(x0)<=sl(y) for y in X]); S.add([bad(nbv(k,g)) for k,g in nbs]); q+=1
            if S.check()==sat:
                fails+=1; M=S.model(); print('FAIL',X,x0,[[str(M.eval(P[k][i])) for i in range(sizes[k])] for k in range(m)],flush=True); break
        else:
            big=[(k,g) for k,g in nbs if sizes[k]>=3]
            for (k2,g2) in nbs:
                for (k5,g5) in big:
                    S=Solver(); S.add(base); S.add([sl(x0)<=sl(y) for y in X])
                    S.add([P[k2][g2]<=P[k][g] for k,g in nbs]); S.add([P[k5][g5]<=P[k][g] for k,g in big])
                    S.add(bad(nbv(k2,g2))); S.add(bad(nbv(k5,g5))); q+=1
                    if S.check()==sat:
                        fails+=1; M=S.model(); print('FAIL',X,x0,(k2,g2),(k5,g5),[[str(M.eval(P[k][i])) for i in range(sizes[k])] for k in range(m)],flush=True); break
                else: continue
                break
print(sizes,RULE,'codes',ncodes,'queries',q,'FAILS',fails,flush=True)
