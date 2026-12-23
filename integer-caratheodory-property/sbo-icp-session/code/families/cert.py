"""EXACT whole-polytope certificate attempt.  For an instance P (from out/*.jsonl), for every face G of dimension >= 5
(including P): compute all full-dimensional split joins of G at every element e (fam, exact integer indices).
If some e has NO bad full-dim split join, then e works at every point of relint G with fractional x_e (closedness,
ssproof Prop. 4), and x_e is fractional on relint G because e is non-constant on G; so Lemma SS holds on relint G.
If every face of dim >= 5 passes, Lemma SS holds on every face (dim <= 4: dim4_REPORT), hence P has a WUC
(Theorem 1) and the affine ICP in every degree.  Faces that do not pass are listed ('open').
usage: cert.py OUTFILE jsonl [jsonl ...]  (only status-ok records with stored bases)"""
import sys, json, time
from famlib import Inst, candidate_ineqs
out = open(sys.argv[1], 'a')
for fn in sys.argv[2:]:
    for L in open(fn):
        r = json.loads(L)
        if r.get('status') != 'ok' or not r.get('B1'): continue
        t0 = time.time(); n = r['n']; C = sorted(set(r['B1']) & set(r['B2'])); V = [tuple((b >> i) & 1 for i in range(n)) for b in C]
        ine = candidate_ineqs(r['B1'], r['B2'], n); I = Inst(V, args=('faces', '5'), ineqs=ine); faces = [(I.d, list(range(len(V))))] + [f for f in I.faces]
        res = dict(fam=r['fam'], seed=r['seed'], n=n, d=r['d'], nV=len(V), nfaces=len(faces), passed=0, open=[], allgood_P=None)
        sjP = I.hdr['sj']; res['allgood_P'] = [e for e, (t, b) in enumerate(sjP) if t > 0 and b == 0]; I.close()
        if res['allgood_P']: res['passed'] += 1
        else: res['open'].append((I.d, len(V)))
        for fd, vid in faces[1:]:
            J = Inst([V[i] for i in vid], args=(), ineqs=ine); sj = J.hdr['sj']; J.close()
            ag = [e for e, (t, b) in enumerate(sj) if t > 0 and b == 0]
            if ag: res['passed'] += 1
            else: res['open'].append((fd, len(vid), vid))
        res['time'] = round(time.time() - t0, 1)
        out.write(json.dumps(res) + '\n'); out.flush()
        print(res['fam'], res['d'], res['nV'], 'faces>=5:', res['nfaces'], 'passed', res['passed'], 'open', [(o[0], o[1]) for o in res['open']], res['time'], 's', flush=True)
