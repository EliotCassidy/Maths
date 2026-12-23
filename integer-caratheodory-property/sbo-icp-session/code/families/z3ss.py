"""EXACT z3 coverage queries on one instance (gpoly machinery, Edmonds facets):
  SS : is int Q covered by the good full-dim split joins (all e)?   (unsat = Lemma SS holds on all of int Q)
  R2s: for every facet Phi, is {p in int Q : Phi of minimal lattice slack} covered by good split joins with a side in Phi?
  PY : pyramids over lattice-distance-1 facets.
usage: z3ss.py esc_or_out_json_line_file line_no [menus]"""
import sys, json, time
TMO = 300000
from gpoly import Poly, full_joins, join_facets, uncovered, Chart
from famlib import candidate_ineqs, facets_from_ineqs
from rules import rule_query
def mkpoly(V, ine):
    Q = Poly.__new__(Poly); Q.ch = Chart(V); Q.V = Q.ch.V; Q.Y = Q.ch.Y; Q.d = Q.ch.d
    Q.fac = dict(facets_from_ineqs(Q.V, ine, Q.ch)); Q.faces = None; return Q
def split_tag(Q, G0, G1):
    n = len(Q.V[0])
    for e in range(n):
        a = {Q.V[i][e] for i in G0}; b = {Q.V[i][e] for i in G1}
        if len(a) == 1 and len(b) == 1 and a != b: return True
    return False
def run(V, ine, menus=('SS', 'R2s', 'PY'), label=''):
    t = time.time(); Q = mkpoly(V, ine); fl = Q.face_lattice()
    J = full_joins(Q, only=lambda A, B: split_tag(Q, A, B))
    good = [(G0, G1) for G0, G1, ix in J if ix == 1]
    out = dict(label=label, d=Q.d, nV=len(V), facets=len(Q.fac), faces=len(fl), splitjoins=len(J), good=len(good))
    if 'SS' in menus:
        r, y, eps = uncovered(Q, [join_facets(Q, G0, G1) for G0, G1 in good], timeout_ms=TMO)
        out['SS'] = r; out['SS_witness'] = [str(c) for c in Q.ch.from_chart(y)] if y else None
    if 'R2s' in menus:
        tot = {}
        for Phi in Q.fac:
            sel = [join_facets(Q, G0, G1) for G0, G1 in good if G0 <= Phi or G1 <= Phi]
            r, y = rule_query(Q, sel, Phi, timeout_ms=TMO); tot[r] = tot.get(r, 0) + 1
            if r == 'sat': out.setdefault('R2s_witness', []).append([str(c) for c in Q.ch.from_chart(y)])
        out['R2s'] = tot
    if 'PY' in menus:
        Jp = full_joins(Q, only=lambda A, B: len(A) == 1 and B in Q.fac)
        sel = [join_facets(Q, G0, G1) for G0, G1, ix in Jp if ix == 1 and ((len(G0) == 1 and G1 in Q.fac) or (len(G1) == 1 and G0 in Q.fac))]
        r, y, eps = uncovered(Q, sel, timeout_ms=TMO); out['PY'] = r; out['PY_witness'] = [str(c) for c in Q.ch.from_chart(y)] if y else None
    out['time'] = round(time.time() - t, 1)
    return out
if __name__ == '__main__':
    fn = sys.argv[1]; menus = tuple(sys.argv[3].split(',')) if len(sys.argv) > 3 else ('SS', 'R2s', 'PY')
    sel = [int(x) for x in sys.argv[2].split(',')]
    for i, L in enumerate(open(fn)):
        if i not in sel: continue
        r = json.loads(L); n = r['n']; B1, B2 = r['B1'], r['B2']
        C = sorted(set(B1) & set(B2)); V = [tuple((b >> j) & 1 for j in range(n)) for b in C]
        print(json.dumps(run(V, candidate_ineqs(B1, B2, n), menus, label='%s line %d' % (fn, i))), flush=True)

def staged(V, ine, label='', want_r2s=True, want_py=False, maxe=None):
    """EXACT. Stage 1: for coordinates e in order of increasing #bad split joins, z3: is int Q covered by the good
    split joins at e alone?  First unsat => Lemma SS holds on all of int Q (certificate e).  Sat witnesses are exact
    points where that e fails.  Stage 2 (only if every e is sat): the full SS query over all e.
    Optionally R2s per facet region and PY."""
    t = time.time(); Q = mkpoly(V, ine); fl = Q.face_lattice(); n = len(V[0])
    J = full_joins(Q, only=lambda A, B: split_tag(Q, A, B))
    bye = {}
    for G0, G1, ix in J:
        for e in range(n):
            a = {Q.V[i][e] for i in G0}; b = {Q.V[i][e] for i in G1}
            if len(a) == 1 and len(b) == 1 and a != b: bye.setdefault(e, []).append((G0, G1, ix))
    stats = {e: (len(L), sum(1 for x in L if x[2] > 1)) for e, L in bye.items()}
    out = dict(label=label, d=Q.d, nV=len(V), facets=len(Q.fac), faces=len(fl), splitjoins=len(J), per_e=stats, e_results={})
    order = sorted(bye, key=lambda e: stats[e][1])
    cert = None
    for e in order[:maxe] if maxe else order:
        if stats[e][1] == 0: out['e_results'][e] = 'unsat(no bad joins)'; cert = e; break
        r, y, eps = uncovered(Q, [join_facets(Q, G0, G1) for G0, G1, ix in bye[e] if ix == 1], timeout_ms=TMO)
        out['e_results'][e] = r if r != 'sat' else ('sat', [str(c) for c in Q.ch.from_chart(y)])
        if r == 'unsat': cert = e; break
    out['cert_e'] = cert
    if cert is None:
        good = [(G0, G1) for G0, G1, ix in J if ix == 1]
        r, y, eps = uncovered(Q, [join_facets(Q, G0, G1) for G0, G1 in good], timeout_ms=TMO)
        out['SS_all'] = r; out['SS_witness'] = [str(c) for c in Q.ch.from_chart(y)] if y else None
    if want_r2s:
        good = [(G0, G1) for G0, G1, ix in J if ix == 1]; tot = {}
        for Phi in Q.fac:
            sel = [join_facets(Q, G0, G1) for G0, G1 in good if G0 <= Phi or G1 <= Phi]
            r, y = rule_query(Q, sel, Phi, timeout_ms=TMO); tot[r] = tot.get(r, 0) + 1
            if r == 'sat': out.setdefault('R2s_witness', []).append([str(c) for c in Q.ch.from_chart(y)])
        out['R2s'] = tot
    if want_py:
        Jp = full_joins(Q, only=lambda A, B: len(A) == 1 and B in Q.fac)
        sel = [join_facets(Q, G0, G1) for G0, G1, ix in Jp if ix == 1 and ((len(G0) == 1 and G1 in Q.fac) or (len(G1) == 1 and G0 in Q.fac))]
        r, y, eps = uncovered(Q, sel, timeout_ms=TMO); out['PY'] = r; out['PY_witness'] = [str(c) for c in Q.ch.from_chart(y)] if y else None
    out['time'] = round(time.time() - t, 1)
    return out
