"""For abstract Lemma A''' configurations: check the 'direct certificate' condition
   max(0,a-1-|A&u|) + max(0,b-1-|A&w|) <= |A&R| + delta - 2,
a = |w & (x'-x)|, b = |u & (x-x')|, A = x&x', R = E-(w|u), delta = |x-x'|; compare with exact z3 feasibility.
usage: t_cert.py spec"""
import sys
from lib13 import *
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
inst = Inst(spec, []); B = inst.M2B; n = inst.n; P = zvars(inst); E = inst.E
def capt(v, x):
    d = pc(v & ~x); sx = zslack(P, x, inst)
    return z3.And([sx < (d - 1) * t for t in zterms(P, v, inst)])
base = []
for b, (s, c) in zip(inst.blocks, spec):
    el = [e for e in range(n) if b >> e & 1]
    base.append(z3.Sum([P[e] for e in el]) == c); base += [z3.And(P[e] > 0, P[e] < 1) for e in el]
x = B[0]; st = {}
for xp in B:
    if pc(x ^ xp) < 4: continue
    for w in B:
        if w in (x, xp) or pc(w & ~x) < 3: continue
        for u in B:
            if u & w or u in (x, xp) or pc(u & ~xp) < 3: continue
            A = x & xp; R = E & ~(w | u); delta = pc(x & ~xp)
            a = pc(w & xp & ~x); b = pc(u & x & ~xp)
            direct = max(0, a - 1 - pc(A & u)) + max(0, b - 1 - pc(A & w)) <= pc(A & R) + delta - 2
            s = z3.Solver(); s.add(base); s.add(zslack(P, x, inst) > 0, zslack(P, xp, inst) > 0); s.add(capt(w, x), capt(u, xp))
            feas = s.check() == z3.sat
            key = ('direct' if direct else 'nodirect', 'FEAS' if feas else 'infeas')
            st[key] = st.get(key, 0) + 1
            if direct and feas: print('BUG direct but feasible', bin(x), bin(xp), bin(w), bin(u))
            if not direct and not feas and st[key] <= 3:
                print('nodirect-infeas: a=%d b=%d delta=%d |A&w|=%d |A&u|=%d |A&R|=%d' % (a, b, delta, pc(A & w), pc(A & u), pc(A & R)),
                      'blocks', [(pc(x & bb & ~xp), pc(w & xp & ~x & bb), pc(u & x & ~xp & bb)) for bb in inst.blocks], flush=True)
print(spec, st, flush=True)
