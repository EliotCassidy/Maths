"""Independent re-check of a Target-B record: strict SBO by the pure-Python checker (code/sbo_strict.py), and the exact
per-element split status at the witness point by exactchk.Exact (gpoly faces, Fractions; independent of fam.cpp/z3)."""
import sys, json, time
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14'); sys.path.insert(1, '/Users/cassidy/Documents/Maths/sbo-icp-session/code')
from fractions import Fraction as Fr
from sbo_strict import is_sbo, is_matroid
from exactchk import Exact
import ev
def check(n, B1, B2, xs, sbo=True):
    out = {}
    if sbo:
        t = time.time(); out['M1_matroid'] = is_matroid(B1, n); out['M1_sbo'] = is_sbo(B1, n)
        out['M2_matroid'] = is_matroid(B2, n); out['M2_sbo'] = is_sbo(B2, n); out['t_sbo'] = round(time.time() - t, 1)
    C = sorted(set(B1) & set(B2)); V = [tuple((c >> j) & 1 for j in range(n)) for c in C]
    X = Exact(V); x = [Fr(s) for s in xs]; y = X.Q.ch.to_chart(x)
    st, r2 = X.status(y, x); G = ev.groups_of(V, n)
    out['status'] = ''.join(st[e] for e in range(n)); out['failing_groups'] = [gi for gi, g in enumerate(G) if st[g[0]] in 'B0']
    out['ngroups'] = len(G)
    return out
if __name__ == '__main__':
    fn, step = sys.argv[1], int(sys.argv[2])
    rec = [json.loads(L) for L in open(fn) if json.loads(L)['step'] == step][0]; r = rec['r']
    print(json.dumps(check(r['n'], rec['B1'], rec['B2'], r['maxsim_x'])), flush=True)
