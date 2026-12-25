import itertools, random, sys
sys.path.insert(0,'../w2'); sys.path.insert(0,'../w')
from lib import *
import numpy as np, geo
k=4
A=lambda i:i; Bb=lambda i:k+i
# Example B in symmetric labelling
H=[frozenset(Bb(i) for i in range(k))]+[frozenset([A(j) for j in range(k) if j!=i]+[Bb(i)]) for i in range(k)]
B=set(S for S in map(frozenset,itertools.combinations(range(2*k),k)) if S not in H)
for S in B:
    for T in B:
        for x in S-T: assert any((S-{x})|{y} in B for y in T-S)
def sbo_pair(S,T):
    a=sorted(S-T); c=sorted(T-S)
    for perm in itertools.permutations(c):
        if all(((S-{a[i] for i in X})|{perm[i] for i in X}) in B for r in range(len(a)+1) for X in itertools.combinations(range(len(a)),r)): return True
    return False
assert all(sbo_pair(S,T) for S in B for T in B); print('Example B: matroid + SBO verified;', len(B),'bases')
V=sorted(x for x in itertools.product((0,1),repeat=k) if frozenset(A(i) if x[i] else Bb(i) for i in range(k)) in B)
print('V =',[''.join(map(str,v)) for v in V]); assert all(sum(v) in (1,2,4) for v in V) and len(V)==11
print('IDP', is_idp(V))
for e in range(4): print('e',e,'uncovered by good joins at e alone:', uncovered_point(V,[e])[0])
print('union:', uncovered_point(V,range(4))[0])
FAC={}
def inrel(Pp,p):
    kk=tuple(Pp)
    if kk not in FAC: FAC[kk]=facets(Pp)
    d,eqs,fs=FAC[kk]
    return all(sum(c[i]*p[i] for i in range(4))==b for c,b in eqs) and all(sum(a[i]*p[i] for i in range(4))<b for a,b,_ in fs)
JS={e:joins_at(V,e) for e in range(4)}
rng=random.Random(11); found=None
for t in range(4000):
    w=[Fr(rng.randint(1,12)) for _ in V]; s=sum(w)
    p=[sum(w[j]*V[j][i] for j in range(len(V)))/s for i in range(4)]
    st=[[ix for G0,G1,ix in JS[e] if inrel(G0+G1,p)] for e in range(4)]
    if 1 not in st[0]:
        # also require p generic: not on any proper join's boundary  -> all joins containing p are 4-dim
        dims=[len(aff_data(G0+G1)[1]) for G0,G1,ix in JS[0] if inrel(G0+G1,p)]
        if all(d==4 for d in dims): found=(p,st); break
p,st=found
print('witness p =',[str(x) for x in p])
for e in range(4):
    print(' e=%d (t=%s): vertices of D(p):'%(e,p[e]))
    for G0,G1,ix in JS[e]:
        if inrel(G0+G1,p): print('    G0=',[''.join(map(str,g)) for g in G0],' G1=',[''.join(map(str,g)) for g in G1],' index',ix)
Vn=np.array(V,dtype=float); pf=np.array([float(x) for x in p])
for e in range(4):
    r=[geo.split_vertex(Vn,pf,e,np.array([rng.gauss(0,1) for _ in range(4)])) for _ in range(30)]
    print(' LP check e',e,'indices seen',sorted(set(x[0] for x in r if x)))
