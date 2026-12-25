import json, glob, collections, sys
tot = collections.Counter(); byd = collections.Counter()
for fn in sorted(glob.glob('out/ss_*.jsonl')):
    c = collections.Counter()
    for L in open(fn):
        r = json.loads(L); c['inst'] += 1; c[r.get('status')] += 1
        if r.get('status') == 'ok':
            c['SSconn_' + r['SSconn']] += 1; c['S2viol'] += r['S2viol']; byd[(r['d'], r['ncaps'], r['SSconn'])] += 1
            if 'SS' in r: c['SS_' + r['SS']] += 1
    print(fn, dict(c)); tot.update(c)
print('TOTAL', dict(tot))
if len(sys.argv) > 1: print(sorted(byd.items()))
