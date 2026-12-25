"""exact per-element AV-closed on instances; classify failing e by sidedness and cap distances.
usage: avx_pe.py out.jsonl dmax files..."""
import sys, os, json, signal, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import avx, ssc
def popc(x): return bin(x).count('1')
class TO(Exception): pass
def h(s, f): raise TO()
signal.signal(signal.SIGALRM, h)
fo = open(sys.argv[1], 'a'); dmax = int(sys.argv[2])
for fn in sys.argv[3:]:
    for i, L in enumerate(open(fn)):
        f = json.loads(L)
        if f.get('status') != 'ok' or f['d'] > dmax: continue
        n = f['n']; X = ssc.caps_of(f['B1'], f['B2'], n); r = popc(f['B2'][0])
        signal.alarm(1200)
        try: res = avx.run(n, f['B2'], X, tmo=300, per_e=True); signal.alarm(0)
        except TO: continue
        pe = res['per_e']; info = {}
        for e, v in pe.items():
            e = int(e); n1 = sum(1 for H in X if H >> e & 1); n0 = len(X) - n1
            info[e] = dict(st=v, n0=n0, n1=n1)
        mind = min((popc(a & b) for a, b in itertools.combinations(X, 2)), default=None)
        maxd = max((popc(a & b) for a, b in itertools.combinations(X, 2)), default=None)
        rec = dict(src=fn, line=i, n=n, r=r, d=res['d'], ncaps=len(X), AVclosed=res['AVclosed'], per_e=info, maxint=maxd, minint=mind)
        fo.write(json.dumps(rec) + '\n'); fo.flush()
