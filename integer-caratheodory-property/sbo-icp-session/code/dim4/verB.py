"""Brute-force verification of the SBO realisation of V_27581 (independent of z3)."""
import itertools, ast
from lib import cube_pts
txt=open('rain_27581.out').read().split('\n')
assert txt[0]=='sat'
B=set(frozenset(b) for b in ast.literal_eval(txt[1]))
k=4; n=8; E=range(n)
name=lambda i: ('a%d'%(i+1)) if i<k else ('b%d'%(i-k+1))
print('bases',len(B))
# basis exchange
for S in B:
    for T in B:
        for x in S-T:
            assert any((S-{x})|{y} in B for y in T-S), (S,T,x)
print('basis exchange OK')
# SBO: bijection sigma: S\T -> T\S with (S-X)|sigma(X) in B for all X subset S\T
def sbo_pair(S,T):
    a=sorted(S-T); c=sorted(T-S)
    for perm in itertools.permutations(c):
        ok=True
        for r in range(len(a)+1):
            for X in itertools.combinations(range(len(a)),r):
                Y=(S-{a[i] for i in X})|{perm[i] for i in X}
                if Y not in B: ok=False; break
            if not ok: break
        if ok: return True
    return False
assert all(sbo_pair(S,T) for S in B for T in B)
print('SBO OK (all ordered pairs)')
# rainbow set
V=sorted(x for x in itertools.product((0,1),repeat=k) if frozenset(i if x[i] else k+i for i in range(k)) in B)
P=cube_pts(4); V27=sorted(P[i] for i in range(16) if 27581>>i&1)
print('common bases', [''.join(map(str,v)) for v in V], V==V27)
nb=[S for S in map(frozenset,itertools.combinations(E,k)) if S not in B]
print('non-bases (%d):'%len(nb), ' '.join(''.join(name(i) for i in sorted(S)) for S in sorted(nb,key=sorted)))
# rank-3 flats with >3 points etc: list circuits of size <= 3
circ=[set(C) for r in (1,2,3) for C in itertools.combinations(E,r) if not any(set(C)<=S for S in B) and all(any(set(C)-{x}<=S for S in B) for x in C)]
print('circuits of size<=3:', [''.join(name(i) for i in sorted(C)) for C in circ])
