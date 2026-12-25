"""SS-conn falsification driver. usage: runss.py seed count m1kind m2kind n r [faceprob] [tmo]
writes JSON lines to out/ss_<m1>_<m2>_<n>_<r>_<seed>.jsonl"""
import sys, os, random, json, time, signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sgen, ssc, mops, t_core
seed, count, k1, k2, n, r = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
fp = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5; tmo = int(sys.argv[8]) if len(sys.argv) > 8 else 600
dmin = int(sys.argv[9]) if len(sys.argv) > 9 else 3; dmax = int(sys.argv[10]) if len(sys.argv) > 10 else 7
rng = random.Random(seed); os.makedirs('out', exist_ok=True)
fn = 'out/ss_%s_%s_%d_%d_%d.jsonl' % (k1, k2, n, r, seed); fo = open(fn, 'a')
class TO(Exception): pass
def h(s, f): raise TO()
signal.signal(signal.SIGALRM, h)
done = 0; tries = 0; M1cache = []
while done < count and tries < 100000:
    tries += 1
    if not M1cache or rng.random() < 0.3:
        if k1 in ('v8x', 'v8xd'):
            PL = json.load(open('out/pool_v8x_%d.json' % n)); B = rng.choice(PL)
            x = (n, mops.dual(B, n) if k1 == 'v8xd' else B)
        else: x = sgen.M1_v8(rng) if k1 == 'v8' else sgen.M1_rsp(rng, n, r)
        if not x: continue
        M1cache.append(x[1]); M1cache = M1cache[-10:]
    B1 = rng.choice(M1cache); r1 = bin(B1[0]).count('1')
    if k2 in ('pool', 'poold'):
        PL = json.load(open('out/pool_v8x_%d.json' % n)); B2 = mops.relabel(rng.choice(PL), sgen.rand_perm(rng, n))
        if k2 == 'poold': B2 = mops.dual(B2, n)
        if bin(B2[0]).count('1') != r1: continue
    else: B2 = sgen.M2_of(rng, n, r1, k2)
    if not B2 or not mops.sbo(B2, n, timeout=300): continue
    N = sgen.face(rng, B2, n) if rng.random() < fp else B2
    X = ssc.caps_of(B1, N, n)
    if len(X) < 2: continue
    V = sorted(set(B1) & set(N))
    if len(V) < 4: continue
    dN = t_core.dimV(N, n); dV = t_core.dimV(V, n)
    if dN != dV or dV < dmin or dV > dmax: continue
    signal.alarm(3 * tmo)
    try: res = ssc.run(n, B1, N, X, tmo=tmo, per_e=False); signal.alarm(0)
    except TO: res = dict(status='timeout'); os.system('pkill -P %d' % os.getpid())
    except Exception as ex: signal.alarm(0); res = dict(status='error', err=str(ex)[:200])
    res.update(k1=k1, k2=k2, n=n, B1=B1, B2=N, face=N != B2)
    fo.write(json.dumps(res) + '\n'); fo.flush(); done += 1
    if res.get('SSconn') == 'sat': print('SSCONN FAIL', json.dumps(res), flush=True)
    if res.get('SS') == 'sat': print('!!! LEMMA SS FAIL', json.dumps(res), flush=True)
print('done', done, flush=True)
