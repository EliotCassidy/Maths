"""z3 test of an explicit apex rule for paving x capacity-1 partition.
K0 = X[i0] forced min-slack.  Rule candidates enumerated as (w, selection-condition).  Query: exists interior p, rule picks w
and w weakly captured.  usage: test_rule.py spec seed ncodes rule"""
import sys, random, os
from plib import *
TRIES = int(os.environ.get("TRIES", "400")); PSING = float(os.environ.get("PSING", "0.8"))
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); rule = sys.argv[4]

def elems(b, inst): return [e for e in range(inst.n) if b >> e & 1]

def candidates(inst, K0, P):
    """yield (w, cond) pairs; the union of conds must cover all p (rule well-defined)."""
    B = inst.blocks
    T0 = [b & K0 for b in B]
    big = [j for j, b in enumerate(B) if pc(b & ~K0) >= 2]
    out = []
    if rule == 'R1':
        # mu = min off-K0 entry within K0-big blocks; w_j = argmax on T0_j; if no big block: fallback all neighbours (report)
        if not big: return None
        offs = [(j, g) for j in big for g in elems(B[j] & ~K0, inst)]
        for (k, g) in offs:
            c1 = [P[g] <= P[h] for (j, h) in offs]
            # other blocks: argmax in T0_j
            choices = []
            for j, b in enumerate(B):
                if j == k: choices.append([None]); continue
                choices.append(elems(T0[j], inst))
            for ch in itertools.product(*choices):
                w = 1 << g
                c2 = []
                for j, a in enumerate(ch):
                    if a is None: continue
                    w |= 1 << a
                    c2 += [P[a] >= P[h] for h in elems(T0[j], inst)]
                out.append((w, z3.And(c1 + c2)))
        return out
    if rule in ('R2a', 'R2b'):
        allb = [j for j in range(len(B)) if B[j] & ~K0]
        ks = allb if rule == 'R2a' else (big if big else allb)
        offs = [(j, g) for j in ks for g in elems(B[j] & ~K0, inst)]
        for (k, g) in offs:
            c1 = [P[g] <= P[h] for (j, h) in offs]
            choices = [[None] if j == k else elems(T0[j], inst) for j in range(len(B))]
            for ch in itertools.product(*choices):
                w = 1 << g; c2 = []
                for j, a in enumerate(ch):
                    if a is None: continue
                    w |= 1 << a; c2 += [P[a] <= P[h] for h in elems(T0[j], inst)]
                out.append((w, z3.And(c1 + c2)))
        return out
    if rule == 'R0':
        # mu = min off-K0 entry over ALL blocks; w_j argmax on T0_j
        offs = [(j, g) for j in range(len(B)) for g in elems(B[j] & ~K0, inst)]
        for (k, g) in offs:
            c1 = [P[g] <= P[h] for (j, h) in offs]
            choices = [[None] if j == k else elems(T0[j], inst) for j in range(len(B))]
            for ch in itertools.product(*choices):
                w = 1 << g; c2 = []
                for j, a in enumerate(ch):
                    if a is None: continue
                    w |= 1 << a; c2 += [P[a] >= P[h] for h in elems(T0[j], inst)]
                out.append((w, z3.And(c1 + c2)))
        return out

tot = sat = nobig = 0
for it in range(N):
    X = random_family(spec, rng, tries=rng.randint(3, TRIES), bias=(lambda r, s, c: c if r.random() < PSING else r.randint(c, s)))
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    for i0 in range(min(len(X), 3)):
        K0 = X[i0]
        P = zvars(inst)
        cands = candidates(inst, K0, P)
        if cands is None: nobig += 1; continue
        tot += 1
        s = z3.Solver(); s.set('timeout', 600000)
        s.add(zinterior(P, inst)); s.add([zslack(P, K0, inst) <= zslack(P, H, inst) for H in X])
        s.add(z3.Or([z3.And(c, zweakcapt(P, w, inst)) for w, c in cands]))
        r = s.check()
        if r == z3.sat:
            sat += 1; p = getp(s.model(), P)
            print('SAT K0=', K0, 'X=', X, 'p=', [str(x) for x in p], flush=True)
        elif r != z3.unsat: print('UNKNOWN', flush=True)
print(spec, rule, 'queries', tot, 'sat', sat, 'nobig', nobig, flush=True)
