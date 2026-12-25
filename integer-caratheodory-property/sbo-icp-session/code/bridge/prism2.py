"""prism over the best dim-6 state (rainbow N on 12 elements, pairs): N' = N (+) U(1,2) on 14 elements; evaluate maxsim."""
import sys, json, itertools, time
sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from mops import sbo, is_matroid
import ev, maxsim as MS
fn, st = sys.argv[1], int(sys.argv[2])
rec = [json.loads(L) for L in open(fn) if json.loads(L)['step'] == st][0]
B = rec['B1']; k = 6
def mp(b): return sum(1 << (i if i < k else i + 1) for i in range(2 * k) if b >> i & 1)
N = sorted([mp(b) | (1 << k) for b in B] + [mp(b) | (1 << (2 * k + 1)) for b in B])
P = [sum(1 << (i + (k + 1) * s) for i, s in enumerate(ch)) for ch in itertools.product([0, 1], repeat=k + 1)]
t = time.time(); print('sbo', sbo(N, 14, timeout=1200), round(time.time() - t, 1), flush=True)
t = time.time(); r = ev.evaluate(14, N, P, tmo=120, maxV=80, full=False); print(json.dumps({a: r.get(a) for a in ('d', 'nV', 'nfail', 'ngroups', 'per_group')}), round(time.time() - t, 1), flush=True)
t = time.time(); m = MS.maxsim(14, N, P, tmo=900); print(json.dumps(m), round(time.time() - t, 1), flush=True)
json.dump(dict(n=14, B1=N, B2=P), open('out/prism2_seed.json', 'w'))
