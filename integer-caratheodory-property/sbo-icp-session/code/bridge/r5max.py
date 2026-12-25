"""For each SBO-realised dim-5 rainbow mask: independent strict SBO check of N, then exact maxsim (z3 Optimize) of
(N, pairs).  usage: r5max.py logfile"""
import sys, json, itertools
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from mops import sbo, is_matroid
import maxsim as MS
k = 5; n = 10
PAIRS = [sum(1 << (i + k * s) for i, s in enumerate(ch)) for ch in itertools.product([0, 1], repeat=k)]
seen = set()
for L in open(sys.argv[1]):
    r = json.loads(L)
    if r['result'] != 'sat' or r['mask'] in seen: continue
    seen.add(r['mask']); B = r['bases']
    ok = is_matroid(B, n) and sbo(B, n)
    m = MS.maxsim(n, B, PAIRS, tmo=300)
    print(json.dumps(dict(mask=r['mask'], sbo=ok, nbases=len(B), **m)), flush=True)
