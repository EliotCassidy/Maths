"""EXACT per-coordinate z3 analysis of selected instances: for EVERY e with bad split joins, is int Q covered by the
good split joins at e?  (sat = e fails on an open set; witness re-tested by fam).  Then full SS query if all e fail,
R2s per facet region, PY.  usage: zall.py jsonl first last"""
import sys, json, time
TMO = 300000
from famlib import candidate_ineqs, Inst
from z3ss import mkpoly, split_tag, full_joins, join_facets, uncovered, rule_query
from fractions import Fraction as Fr
fn = sys.argv[1]; a, b = int(sys.argv[2]), int(sys.argv[3])
for i, L in enumerate(open(fn)):
    if not (a <= i < b): continue
    r = json.loads(L)
    if r.get('status') != 'ok' or not r.get('B1'): continue
    n = r['n']; C = sorted(set(r['B1']) & set(r['B2'])); V = [tuple((x >> j) & 1 for j in range(n)) for x in C]
    if len(V) > 60: continue
    t = time.time(); ine = candidate_ineqs(r['B1'], r['B2'], n); Q = mkpoly(V, ine); fl = Q.face_lattice()
    J = full_joins(Q, only=lambda A, B: split_tag(Q, A, B)); bye = {}
    for G0, G1, ix in J:
        for e in range(n):
            s0 = {Q.V[k][e] for k in G0}; s1 = {Q.V[k][e] for k in G1}
            if len(s0) == 1 and len(s1) == 1 and s0 != s1: bye.setdefault(e, []).append((G0, G1, ix))
    res = dict(src=fn, line=i, fam=r.get('fam'), d=Q.d, nV=len(V), facets=len(Q.fac), sbo=r.get('sbo'), per_e={}, witnesses={})
    I = Inst(V, args=(), ineqs=ine)
    for e, Lj in sorted(bye.items()):
        nb = sum(1 for x in Lj if x[2] > 1)
        if nb == 0: res['per_e'][e] = 'nobad'; continue
        rr, y, eps = uncovered(Q, [join_facets(Q, G0, G1) for G0, G1, ix in Lj if ix == 1], timeout_ms=TMO)
        res['per_e'][e] = rr
        if rr == 'sat':
            x = Q.ch.from_chart(y); fr = I.test_yx([([float(c) for c in y], [float(c) for c in x])])[0]
            res['witnesses'][e] = dict(x=[str(c) for c in x], fam=fr)
    nfail = sum(1 for v in res['per_e'].values() if v == 'sat'); nonconst = len(bye)
    res['nfail_e'] = nfail; res['nonconst_e'] = nonconst
    if nfail == nonconst:
        good = [join_facets(Q, G0, G1) for G0, G1, ix in J if ix == 1]
        rr, y, eps = uncovered(Q, good, timeout_ms=TMO); res['SS_all'] = rr
        if y: res['SS_witness'] = [str(c) for c in Q.ch.from_chart(y)]
    good = [(G0, G1) for G0, G1, ix in J if ix == 1]; tot = {}
    for Phi in Q.fac:
        sel = [join_facets(Q, G0, G1) for G0, G1 in good if G0 <= Phi or G1 <= Phi]
        rr, y = rule_query(Q, sel, Phi, timeout_ms=TMO); tot[rr] = tot.get(rr, 0) + 1
        if rr == 'sat': res.setdefault('R2s_witness', []).append([str(c) for c in Q.ch.from_chart(y)])
    res['R2s'] = tot
    Jp = full_joins(Q, only=lambda A, B: len(A) == 1 and B in Q.fac)
    sel = [join_facets(Q, G0, G1) for G0, G1, ix in Jp if ix == 1 and ((len(G0) == 1 and G1 in Q.fac) or (len(G1) == 1 and G0 in Q.fac))]
    rr, y, eps = uncovered(Q, sel, timeout_ms=TMO); res['PY'] = rr
    if y: res['PY_witness'] = [str(c) for c in Q.ch.from_chart(y)]
    I.close(); res['time'] = round(time.time() - t, 1)
    print(json.dumps(res), flush=True)
