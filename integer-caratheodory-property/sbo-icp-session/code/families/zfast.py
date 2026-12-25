"""EXACT z3 coverage queries with join H-descriptions computed exactly in C++ (fam2 zdump; integer cross products).
Per element e: is int Q covered by the good split joins at e?  Full SS (all e), R2s per facet region, PY.
usage (lib): analyse(V, ineqs, ...) ; CLI: zfast.py jsonl first last [TMO_s]"""
import sys, json, time, subprocess, os
import z3
from fractions import Fraction as Fr
from famlib import Inst, candidate_ineqs, FastPoly
HERE = os.path.dirname(os.path.abspath(__file__))
def zdump(V, ineqs):
    Q = FastPoly(V, ineqs); n = len(V[0]); d = Q.d; fac = list(Q.fac.items())
    lines = ['%d %d %d' % (n, d, len(V))]
    for v, y in zip(Q.V, Q.Y): lines.append(' '.join(map(str, v)) + ' ' + ' '.join(map(str, y)))
    lines.append(str(len(fac)))
    for F, (a, b) in fac: lines.append(' '.join(map(str, a)) + ' %d' % b)
    out = subprocess.run([os.path.join(HERE, 'fam2'), 'zdump'], input='\n'.join(lines) + '\n', capture_output=True, text=True).stdout.split('\n')
    i = 0; E = {}; PY = []; stats = {}
    def readjoin(i):
        w = out[i].split(); k, m = int(w[1]), int(w[2]); phis = list(map(int, w[3:3 + m])); H = []
        for t in range(k):
            z = list(map(int, out[i + 1 + t].split())); H.append((z[:-1], z[-1]))
        return i + 1 + k, (H, phis)
    while i < len(out):
        L = out[i]
        if L.startswith('ZEND'): break
        if L.startswith('ZE '):
            _, e, ng, nb = L.split(); e = int(e); stats[e] = (int(ng), int(nb)); E[e] = []; i += 1
            for _ in range(int(ng)): i, J = readjoin(i); E[e].append(J)
        elif L.startswith('ZP'):
            k = int(L.split()[1]); i += 1
            for _ in range(k): i, J = readjoin(i); PY.append(J)
        else: i += 1
    return Q, fac, E, PY, stats
def query(Q, fac, joins, extra=None, tmo=None):
    d = Q.d; Yv = [z3.Real('y%d' % i) for i in range(d)]; eps = z3.Real('eps'); s = z3.Solver()
    if tmo: s.set('timeout', int(tmo * 1000))
    lin = lambda a: z3.Sum([a[i] * Yv[i] for i in range(d) if a[i]] + [z3.RealVal(0)])
    s.add(eps > 0)
    for F, (a, b) in fac: s.add(lin(a) <= b - eps)
    if extra: extra(s, lin)
    for H in joins: s.add(z3.Or([lin(a) >= b + eps for a, b in H]))
    r = s.check()
    if r == z3.sat:
        m = s.model(); y = [Fr(str(m.eval(v, model_completion=True).as_fraction())) for v in Yv]
        return 'sat', y
    return str(r), None
def analyse(V, ineqs, label='', tmo=300, all_e=True, r2s=True, py=True):
    t = time.time(); Q, fac, E, PYJ, stats = zdump(V, ineqs); n = len(V[0])
    res = dict(label=label, d=Q.d, nV=len(V), facets=len(fac), per_e_counts=stats, per_e={}, witnesses={})
    I = Inst(V, args=(), ineqs=ineqs)
    order = sorted([e for e in E if stats[e][0] + stats[e][1] > 0], key=lambda e: stats[e][1])
    for e in order:
        if stats[e][1] == 0: res['per_e'][e] = 'nobad'
        else:
            r, y = query(Q, fac, [H for H, ph in E[e]], tmo=tmo); res['per_e'][e] = r
            if y:
                x = Q.ch.from_chart(y); fr = I.test_yx([([float(c) for c in y], [float(c) for c in x])])[0]
                res['witnesses'][e] = dict(x=[str(c) for c in x], fam_status=fr['st'])
        if not all_e and res['per_e'][e] in ('unsat', 'nobad'): break
    vals = list(res['per_e'].values())
    res['cert'] = any(v in ('unsat', 'nobad') for v in vals)
    res['nfail_e'] = sum(1 for v in vals if v == 'sat'); res['nonconst_e'] = sum(1 for e in E if stats[e][0] + stats[e][1] > 0)
    if not res['cert']:
        allj = [H for e in E for H, ph in E[e]]
        r, y = query(Q, fac, allj, tmo=tmo * 4); res['SS_all'] = r
        if y: res['SS_witness'] = [str(c) for c in Q.ch.from_chart(y)]
    if r2s:
        tot = {}
        for qi, (F, (a0, b0)) in enumerate(fac):
            sel = [H for e in E for H, ph in E[e] if qi in ph]
            def ex(s, lin, a0=a0, b0=b0):
                for F2, (a, b) in fac:
                    if F2 != F: s.add(b0 - lin(a0) <= b - lin(a))
            r, y = query(Q, fac, sel, extra=ex, tmo=tmo); tot[r] = tot.get(r, 0) + 1
            if y: res.setdefault('R2s_witness', []).append([str(c) for c in Q.ch.from_chart(y)])
        res['R2s'] = tot
    if py:
        r, y = query(Q, fac, [H for H, ph in PYJ], tmo=tmo); res['PY'] = r
        if y: res['PY_witness'] = [str(c) for c in Q.ch.from_chart(y)]
    I.close(); res['time'] = round(time.time() - t, 1)
    return res
if __name__ == '__main__':
    fn = sys.argv[1]; a, b = int(sys.argv[2]), int(sys.argv[3]); tmo = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    for i, L in enumerate(open(fn)):
        if not (a <= i < b): continue
        r = json.loads(L)
        if r.get('status') != 'ok' or not r.get('B1'): continue
        n = r['n']; C = sorted(set(r['B1']) & set(r['B2'])); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]
        out = analyse(V, candidate_ineqs(r['B1'], r['B2'], n), label='%s line %d %s' % (fn, i, r.get('fam')), tmo=tmo)
        out['sbo'] = r.get('sbo'); print(json.dumps(out), flush=True)
