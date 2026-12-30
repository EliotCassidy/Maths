"""Certify the KF-P factors, the proper cuts, and the direct transfers."""
from fractions import Fraction as F
from itertools import product
import subprocess
import sys
from cells import E, M, L, masks, pc, tables


def sbo(B):
    data = ' '.join(map(str, (9, len(B), *B)))
    answer = subprocess.run([sys.argv[1]], input=data+'\n', text=True,
                            capture_output=True, check=True, timeout=30)
    assert len(set(B)) == len(B) == 90 and all(pc(b)==4 for b in B)
    assert answer.stdout.strip() == 'n 9 bases 90 matroid 1 SBO 1 pairs 4005 bad 0'
    r, cyc = tables(B)
    for s in cyc:
        if s in (0,E):
            continue
        assert r[E]-r[s] <= 2
        k = pc(s)-r[s]
        assert k <= 3
        if k == 3:
            # In rank three present the dual of the restriction transversally.
            target = {s ^ v for v in masks if not v & ~s and pc(v)==r[v]==r[s]}
            triples = {v for v in masks if not v & ~s and pc(v)==3}
            slots = [s ^ t for t in sorted(triples-target)]
            assert len(slots)==3
            W = {0}
            for a in slots:
                W = {v | (1 << i) for v in W for i in range(9) if (a & ~v)>>i & 1}
            assert target == W
            print('rank-three transversal', s, 'slots', *slots)
    print('SBO 4005 pairs, proper cyclic cuts', len(cyc)-2)
    return r


R, H = sbo(M), sbo(L)
p = [F(x,24) for x in (10,10,11,10,10,11,12,11,11)]
A, B, U, W = 75, 113, 166, 174
assert {A,B,U} <= set(M) & set(L)
assert W == U | 8 and R[W]==H[W]==4
assert [v&1 for v in (A,B,U,W)] == [1,1,0,0]
assert [3-pc(v&420) for v in (A,B,U,W)] == [3,2,0,0]
assert H[420]==3


def subtotal(x,t):
    return sum(a for i,a in enumerate(x) if t>>i & 1)


def residual_simplex(y):
    # Solve both endpoint systems by unit pivots on the same integral columns.
    V = [166,172,300,356,432,404,390]
    assert set(V) <= set(M) & set(L)
    assert all(v&1 == 0 and pc(v&420)==3 for v in V)
    rows = [[1 if i==0 else v>>(i-1)&1 for v in V]+[a] for i,a in enumerate(y)]
    for j in range(len(V)):
        pivot = next(i for i in range(j,len(y)) if rows[i][j])
        rows[pivot],rows[j] = rows[j],rows[pivot]
        assert abs(rows[j][j])==1
        rows[j] = [c*rows[j][j] for c in rows[j]]
        for k,r in enumerate(rows):
            if k!=j and r[j]:
                rows[k] = [c-r[j]*b for c,b in zip(r,rows[j])]
    assert all(r[-1]>=0 for r in rows) and not any(any(r) for r in rows[len(V):])
    return ' '.join(str(r[-1]) for r in rows[:len(V)])


def transfer(paired, eps):
    x = [(1-eps)*a+eps*(F(1,2) if paired else F(4,9)) for a in p]
    delta = F(1,1000 if paired else 2000)
    s = x[0]
    assert min(min(a,1-a) for a in x) == s
    assert s <= (1-eps)*F(5,12)+eps/2 and s+delta <= F(1,2)
    alpha = 3-subtotal(x,420)-2*s
    beta = s-alpha
    q = eps/2 if paired else F(0)
    assert min(alpha,beta,delta-q)>0
    rem = 1-s-delta
    weights = [(A,alpha),(B,beta),(U,delta-q),(W,q)]
    y = [a-sum(w for v,w in weights if v>>i & 1) for i,a in enumerate(x)]
    assert y[0]==0 and subtotal(y,420)==3*rem
    assert sum(y)==4*rem and min(y)>=0 and max(y)<=rem
    for t in masks:
        assert subtotal(y,t)<=min(R[t],H[t])*rem
    print('paired' if paired else 'direct','epsilon',eps,'alpha',alpha,'beta',beta,
          'residual',rem,'all subset bounds pass')
    print('  unit-pivot residual weights',residual_simplex([rem]+y))


for paired in [False,True]:
    for eps in [F(0),F(1,10000 if paired else 20000)]:
        transfer(paired,eps)

# Gluing with <=3 ports. Check all supports for 1, 2 and 3 varying bits.
states = 0
for n in [1,2,3]:
    for d in range(n+1):
        choices = [x for x in product([0,1],repeat=n) if sum(x)==d]
        assert len(choices)<=n
        for j,c in enumerate(choices):
            assert len(choices)==1 or any(all(int(i==j)==(x[k]^bit)
                for i,x in enumerate(choices)) for k,bit in product(range(n),[0,1]))
        states += len(choices)
print('unit count states checked',states)
