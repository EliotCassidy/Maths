"""EXACT test of Conjecture SS-conn (closed form) on a caps-class polytope Q = conv(B(N) \\ X).
Joins: famc (exact integer face lattice, all full-dimensional split joins, exact index, H-rep, and the S2 flag
'every side lying in a cap facet has a connected exchange graph').  Coverage: z3 over Q (as zfast.query).
  SS-conn(closed) on Q  <=>  int Q is covered by the closed conn-good split joins over all e   (z3 unsat).
Also checks Cor S2 (conn-good => index 1) on every join and, if SS-conn fails, Lemma SS (index-1 coverage).
lib: run(n, B1, B2, X) -> dict"""
import sys, os, json, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z3
from fractions import Fraction as Fr
from famlib import FastPoly, candidate_ineqs
HERE = os.path.dirname(os.path.abspath(__file__))
def popc(x): return bin(x).count('1')
def zconn(V, ineqs, X, n):
    Q = FastPoly(V, ineqs); d = Q.d; fac = list(Q.fac.items())
    lines = ['%d %d %d' % (n, d, len(V))]
    for v, y in zip(Q.V, Q.Y): lines.append(' '.join(map(str, v)) + ' ' + ' '.join(map(str, y)))
    lines.append(str(len(fac)))
    for F, (a, b) in fac: lines.append(' '.join(map(str, a)) + ' %d' % b)
    lines.append(str(len(X)))
    for H in X: lines.append(' '.join(str(H >> j & 1) for j in range(n)))
    pr = subprocess.run([os.path.join(HERE, 'famc'), 'zconn'], input='\n'.join(lines) + '\n', capture_output=True, text=True)
    out = pr.stdout.split('\n'); E = {}; i = 0
    while i < len(out):
        L = out[i]
        if L.startswith('ZEND'): break
        if L.startswith('ZE '):
            e = int(L.split()[1]); E[e] = []; i += 1; continue
        if L.startswith('ZJ '):
            head, s0, s1 = L.split(':'); w = head.split(); k = int(w[1]); idx = int(w[2]); c0, c1 = int(w[3]), int(w[4])
            H = []
            for t in range(k):
                z = list(map(int, out[i + 1 + t].split())); H.append((z[:-1], z[-1]))
            E[e].append(dict(H=H, idx=idx, conn=c0 and c1, g0=list(map(int, s0.split())), g1=list(map(int, s1.split()))))
            i += 1 + k; continue
        i += 1
    if 'ZEND' not in out: raise RuntimeError('famc failed: ' + pr.stdout[:300] + pr.stderr[:300])
    return Q, fac, E
def query(Q, fac, joins, tmo=None, extra=None):
    d = Q.d; Yv = [z3.Real('y%d' % i) for i in range(d)]; eps = z3.Real('eps'); s = z3.Solver()
    if tmo: s.set('timeout', int(tmo * 1000))
    lin = lambda a: z3.Sum([a[i] * Yv[i] for i in range(d) if a[i]] + [z3.RealVal(0)])
    s.add(eps > 0)
    for F, (a, b) in fac: s.add(lin(a) <= b - eps)
    if extra: extra(s, Yv)
    for H in joins: s.add(z3.Or([lin(a) >= b + eps for a, b in H]))
    r = s.check()
    if r == z3.sat:
        m = s.model(); y = [Fr(str(m.eval(v, model_completion=True).as_fraction())) for v in Yv]
        return 'sat', y
    return str(r), None
def run(n, B1, B2, X, tmo=600, per_e=False, alsoSS=True):
    """B1: bases of the sparse paving M1, B2: bases of N (M2 or a face matroid of it), X = caps (CH(M1) in B2)"""
    t0 = time.time()
    C = sorted(set(B1) & set(B2)); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]
    res = dict(nV=len(V), ncaps=len(X))
    if len(V) < 3: res['status'] = 'small'; return res
    Q, fac, E = zconn(V, candidate_ineqs(B1, B2, n), X, n)
    res['d'] = Q.d; res['facets'] = len(fac)
    nj = sum(len(v) for v in E.values()); ngood = sum(1 for v in E.values() for J in v if J['idx'] == 1)
    nconn = sum(1 for v in E.values() for J in v if J['conn']); s2viol = sum(1 for v in E.values() for J in v if J['conn'] and J['idx'] != 1)
    res.update(joins=nj, good=ngood, conngood=nconn, S2viol=s2viol)
    connj = [J['H'] for v in E.values() for J in v if J['conn']]
    r, y = query(Q, fac, connj, tmo=tmo); res['SSconn'] = r
    if y is not None:
        x = Q.ch.from_chart(y); res['SSconn_witness'] = [str(c) for c in x]
        if alsoSS:
            r2, y2 = query(Q, fac, [J['H'] for v in E.values() for J in v if J['idx'] == 1], tmo=tmo); res['SS'] = r2
            if y2 is not None: res['SS_witness'] = [str(c) for c in Q.ch.from_chart(y2)]
    if per_e:
        pe = {}
        for e, v in E.items():
            if not v: continue
            r, y = query(Q, fac, [J['H'] for J in v if J['conn']], tmo=tmo); pe[e] = r
        res['per_e'] = pe; res['nfail_e'] = sum(1 for z in pe.values() if z == 'sat'); res['nact_e'] = len(pe)
    res['time'] = round(time.time() - t0, 2); res['status'] = 'ok'
    return res
def caps_of(B1, B2, n):
    """circuit-hyperplanes of sparse paving M1 (r-sets not bases) that are bases of B2"""
    r = popc(B1[0]); S1 = set(B1)
    return [b for b in B2 if b not in S1]
