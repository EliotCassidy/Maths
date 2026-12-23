import json, glob, sys
recs=[]
for fn in sorted(glob.glob('out/*.jsonl')):
    if any(x in fn for x in ('/ann','/cert','/z')): continue
    if len(sys.argv) > 5 and sys.argv[5] not in fn: continue
    for L in open(fn):
        r=json.loads(L)
        if r.get('status')!='ok' or not r.get('B1'): continue
        nb=sum(v for k,v in r['hist'].items() if int(k)>1); tot=sum(r['hist'].values())
        if nb==0 or r['d']>int(sys.argv[2]) or r['nV']>int(sys.argv[3]): continue
        r['badfrac']=nb/tot; recs.append(r)
recs.sort(key=lambda r:-r['badfrac'])
with open(sys.argv[1],'w') as f:
    for r in recs[:int(sys.argv[4])]: f.write(json.dumps(r)+'\n')
print(len(recs), [ (r['fam'], r['d'], r['nV'], round(r['badfrac'],3)) for r in recs[:int(sys.argv[4])]])
