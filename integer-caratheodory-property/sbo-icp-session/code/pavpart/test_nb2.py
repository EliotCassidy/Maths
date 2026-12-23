"""Can all 'argmax neighbours' of a min-slack box K0 be weakly captured?
argmax neighbour: w_k = g notin T0_k (k in allowed blocks), w_j in argmax_{T0_j} p for j != k.
modes: all (k any block with T0_k != S_k), big (|S_k - T0_k| >= 2), sz3 (s_k >= 3)
usage: test_nb2.py spec seed ncodes mode"""
import sys, random, os
from plib import *
TRIES = int(os.environ.get("TRIES", "400")); PSING = float(os.environ.get("PSING", "0.8"))
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); mode = sys.argv[4]; sel = sys.argv[5] if len(sys.argv) > 5 else 'max'
def elems(b, n): return [e for e in range(n) if b >> e & 1]
tot = sat = skip = 0
for it in range(N):
    X = random_family(spec, rng, tries=rng.randint(3, TRIES), bias=(lambda r, s, c: c if r.random() < PSING else r.randint(c, s)))
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    B = inst.blocks
    for i0 in range(min(len(X), 3)):
        K0 = X[i0]; T0 = [b & K0 for b in B]
        if os.environ.get('POINT') and pc(K0) != len(B): skip += 1; continue
        if os.environ.get('NOFREE') and any(t == b for t, b in zip(T0, B)): skip += 1; continue
        if mode == 'all': ks = [j for j in range(len(B)) if B[j] & ~K0]
        elif mode == 'big': ks = [j for j in range(len(B)) if pc(B[j] & ~K0) >= 2]
        else: ks = [j for j in range(len(B)) if spec[j][0] >= 3 and B[j] & ~K0]
        if not ks: skip += 1; continue
        tot += 1
        P = zvars(inst); s = z3.Solver(); s.set('timeout', 600000)
        s.add(zinterior(P, inst)); s.add([zslack(P, K0, inst) <= zslack(P, H, inst) for H in X])
        for k in ks:
            for g in elems(B[k] & ~K0, inst.n):
                choices = [[None] if j == k else elems(T0[j], inst.n) for j in range(len(B))]
                for ch in itertools.product(*choices):
                    w = 1 << g; c = []
                    for j, a in enumerate(ch):
                        if a is None: continue
                        w |= 1 << a; c += ([P[a] >= P[h] for h in elems(T0[j], inst.n)] if sel == 'max' else [P[a] <= P[h] for h in elems(T0[j], inst.n)] if sel == 'min' else [])
                    s.add(z3.Implies(z3.And(c), zweakcapt(P, w, inst)))
        r = s.check()
        if r == z3.sat:
            sat += 1; p = getp(s.model(), P)
            print('SAT K0=', K0, 'X=', X, 'p=', [str(x) for x in p], flush=True)
        elif r != z3.unsat: print('UNKNOWN', flush=True)
print(spec, mode, sel, 'queries', tot, 'sat', sat, 'skip', skip, flush=True)
