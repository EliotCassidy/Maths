import sys, os, json, signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import avx, ssc
class TO(Exception): pass
def h(s, f): raise TO()
signal.signal(signal.SIGALRM, h)
out = open(sys.argv[1], 'a'); dmax = int(sys.argv[2])
for fn in sys.argv[3:]:
    for i, L in enumerate(open(fn)):
        f = json.loads(L)
        if f.get('status') != 'ok' or f['d'] > dmax: continue
        n = f['n']; X = ssc.caps_of(f['B1'], f['B2'], n)
        signal.alarm(1800)
        try: res = avx.run(n, f['B2'], X, tmo=900); signal.alarm(0)
        except TO: res = dict(AVclosed='timeout')
        res.update(src=fn, line=i, SSconn=f['SSconn'], ncaps=len(X), sbo1=f.get('sbo1', True), sbo2=f.get('sbo2', True), K4X=f.get('K4X'), n=n)
        out.write(json.dumps(res) + '\n'); out.flush()
        if res['AVclosed'] != 'unsat': print(json.dumps(res), flush=True)
