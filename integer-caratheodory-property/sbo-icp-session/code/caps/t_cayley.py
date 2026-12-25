"""(PY) on Cayley-type instances: block (7:3) + block (2:1) [+ more], X = {(L,a): L in F_a} u {(L,b): L in F_b}."""
import sys
from lib13 import *
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
F1 = [bm(t) for t in FANO]
def perm_fano(pi): return [bm(tuple(pi[i] for i in t)) for t in FANO]
seen = 0
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 6):
    pi = list(range(7)); rng.shuffle(pi)
    F2 = perm_fano(pi)
    mode = it % 3
    if mode == 0:
        Fa, Fb = F1, [x for x in F2 if x not in F1]     # common lines removed from F_b
    elif mode == 1:
        Fa, Fb = F1, []
    else:
        Fa, Fb = F1, F2[:3]
        Fb = [x for x in Fb if x not in F1]
    spec = [(7, 3), (2, 1)]
    X = [x | (1 << 7) for x in Fa] + [x | (1 << 8) for x in Fb]
    inst = Inst(spec, X)
    assert all(pc(x ^ y) >= 4 for x in X for y in X if x != y)
    fd = inst.fulldim()
    r, p = py_query(inst, strong=False, timeout=600000)
    out = [mode, len(Fa), len(Fb), 'common', len(set(F1) & set(F2)), 'fd', fd, 'weak', r]
    if r == 'sat':
        r2, p2 = py_query(inst, strong=True, timeout=600000)
        out += ['strong', r2]
        if r2 == 'sat':
            ok = interior(p2, inst) and not any(true_good(p2, v, inst) for v in inst.V)
            out += ['verified', ok, [str(x) for x in p2]]
    out += ['SBO', inst_sbo(inst)]
    print(*out, flush=True)
