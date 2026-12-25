# Spot-check of families cert: first certified TP instance; strict SBO of both matroids (my code) and my split_index at
# random interior points: every e listed in allgood_P should give index 1 at every sampled vertex.
import sys, json, glob, random, numpy as np
from collections import Counter
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w')
import splitlat as S, exist as X
from sbo_strict import is_sbo, is_matroid
W='/private/tmp/claude-501/s/818939804822/scratchpad/w10/out/'
want=[json.loads(l) for l in open('/Users/cassidy/Documents/Maths/sbo-icp-session/code/families/results/cert_A.jsonl')][:int(sys.argv[1])]
recs=[json.loads(l) for f in glob.glob(W+'*.jsonl') for l in open(f)]
rng=random.Random(7)
for c in want:
    r=[r for r in recs if r.get('fam')==c['fam'] and r.get('seed')==c['seed'] and r.get('n')==c['n'] and r.get('d')==c['d'] and r.get('B1') and len(set(r['B1'])&set(r['B2']))==c['nV']]
    if not r: print('not found',c['fam'],c['d']); continue
    r=r[0]; n=r['n']; B1,B2=r['B1'],r['B2']
    sb=(is_matroid(B1,n),is_matroid(B2,n),is_sbo(B1,n),is_sbo(B2,n))
    C=sorted(set(B1)&set(B2)); V=np.array([[x>>i&1 for i in range(n)] for x in C],float); r1,r2=S.ranks(B1,n),S.ranks(B2,n)
    cnt=Counter()
    for s in range(8):
        w=np.array([rng.random() for _ in C]); w/=w.sum(); p=(w[:,None]*V).sum(0)
        for e in c['allgood_P']:
            if 1e-6<p[e]<1-1e-6:
                for _ in range(6): cnt[str(X.split_index(n,V,r1,r2,p,e,np.array([rng.gauss(0,1) for _ in range(n)])))]+=1
    print(c['fam'],c['n'],c['d'],c['nV'],'matroid/SBO',sb,dict(cnt),flush=True)
