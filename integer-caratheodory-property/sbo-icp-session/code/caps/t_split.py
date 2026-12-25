"""Split behaviour per element for sparse paving x partition with capacities.
For every non-constant e: #full-dim split joins at e, #bad; if bad joins exist, z3: is some interior point
uncovered by the good joins at e (=> e fails there)?   Output per instance: element classes and status.
usage: t_split.py spec seed N"""
import sys, time
sys.path.insert(0, '/Users/cassidy/Documents/Maths/sbo-icp-session/code/general')
from lib13 import *
from gpoly import Poly, full_joins, join_facets, uncovered
from confs import planes
spec = [tuple(map(int, t.split(':'))) for t in sys.argv[1].split(',')]
rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3])
SBOONLY = int(os.environ.get("SBOONLY", "0"))
stat = {}
t0 = time.time()
for it in range(N):
    X = greedy_code(spec, rng) if rng.random() < 0.5 else random_code(spec, rng, tries=rng.randint(3, 60))
    if rng.random() < 0.3: X = [x for x in X if rng.random() < 0.8]
    inst = Inst(spec, X)
    if not X or not inst.fulldim(): continue
    sb = inst_sbo(inst)
    if SBOONLY and sb != 'SBO': continue
    V = [[(v >> e) & 1 for e in range(inst.n)] for v in inst.V]
    Q = Poly(V); J = full_joins(Q)
    blk = {e: j for j, b in enumerate(inst.blocks) for e in range(inst.n) if b >> e & 1}
    incw = {e: sum(1 for x in X if x >> e & 1) for e in range(inst.n)}
    line = []
    for e in range(inst.n):
        A = [(G0, G1, ix) for G0, G1, ix in J for (a, b) in ((G0, G1), (G1, G0))
             if all(V[i][e] == 0 for i in a) and all(V[i][e] == 1 for i in b) for G0, G1 in [(a, b)]]
        bad = [j for j in A if j[2] > 1]
        s, c = spec[blk[e]]
        typ = 'simp' if c in (1, s - 1) else 'hyp'
        if not bad: status = 'cert'
        else:
            good = [join_facets(Q, G0, G1) for G0, G1, ix in A if ix == 1]
            r, y, eps = uncovered(Q, good, timeout_ms=600000)
            status = 'FAIL' if r == 'sat' else ('works' if r == 'unsat' else 'unk')
        key = (typ, status); stat[key] = stat.get(key, 0) + 1
        line.append('%d:%s:%s:%d/%d:w%d' % (e, typ, status, len(bad), len(A), incw[e]))
    def pasch_thru(e):
        out = []
        for C, L in planes(X, inst.r).items():
            for Qd in itertools.combinations(L, 4):
                U = Qd[0] | Qd[1] | Qd[2] | Qd[3]
                if pc(U) == 6 and all(pc(a & b) == 1 for a, b in itertools.combinations(Qd, 2)) and U >> e & 1: out.append((C, Qd))
        return out
    line = [l + (':P%d' % len(pasch_thru(int(l.split(':')[0])))) for l in line]
    allfail = all(':FAIL:' in l for l in line)
    print(sb, 'X=', X, ' '.join(line), 'ALLFAIL' if allfail else '', flush=True)
print(spec, stat, 'time', int(time.time() - t0), flush=True)
