import json, sys, glob, collections
rows=[]
for fn in sys.argv[1:]:
    for L in open(fn):
        if L.startswith('{'): rows.append(json.loads(L))
c=collections.Counter()
for r in rows:
    c['inst']+=1; c['d%d'%r['d']]+=1
    c['nonconst_e']+=r['nonconst_e']; c['fail_e']+=r['nfail_e']
    c['inst_with_failing_e']+= r['nfail_e']>0
    c['unknown_e']+=sum(1 for v in r['per_e'].values() if v not in ('sat','unsat','nobad'))
    c['cert']+=bool(r['cert']); c['SS_all_'+str(r.get('SS_all'))]+= 'SS_all' in r
    for k,v in (r.get('R2s') or {}).items(): c['R2s_'+k]+=v
    c['PY_'+str(r.get('PY'))]+=1
print(dict(c))
for r in rows:
    if r['nfail_e'] or r.get('PY')!='unsat' or 'sat' in (r.get('R2s') or {}) or not r['cert']:
        print(r['label'], r['d'], r['nV'], 'fail_e', r['nfail_e'], '/', r['nonconst_e'], r['per_e'], 'R2s', r.get('R2s'), 'PY', r.get('PY'), r.get('SS_all'))
