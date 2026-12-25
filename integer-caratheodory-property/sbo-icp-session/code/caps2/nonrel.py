"""Non-relevant specs: check  (A''' system feasible)  <=>  (configuration exceptional), and count labelled exceptional configs."""
import sys
from verify_proof import *
for sp in sys.argv[1:]:
    spec = [tuple(map(int, t.split(':'))) for t in sp.split(',')]
    st = {}; lab_exc = lab = 0
    for cf in configs_A(spec):
        ok, exc, worst = certA(cf); feas = lps.feasible(spec, cf, 'full')[0]
        k = ('exc' if exc else 'nonexc', 'FEAS' if feas else 'infeas', 'cert' if ok else 'nocert'); st[k] = st.get(k, 0) + 1
        lab += mult(spec, cf); lab_exc += mult(spec, cf) if exc else 0
    stB = {}
    for cf in configs_B(spec):
        k = ('cert' if certB(cf) else 'nocert', 'FEAS' if lpsB.feasB(spec, cf) else 'infeas'); stB[k] = stB.get(k, 0) + 1
    print(sp, 'A', st, 'labelled', lab, 'exceptional labelled', lab_exc, '| B', stB, flush=True)
