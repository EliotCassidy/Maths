import json, glob, sys, collections
rows = collections.OrderedDict()
def add(fam, key, v=1):
    rows.setdefault(fam, collections.Counter())[key] += v
def mx(fam, key, v):
    c = rows.setdefault(fam, collections.Counter()); c[key] = max(c.get(key, -99), v)
for fn in sorted(glob.glob('out/*.jsonl')):
    if '/ann' in fn or '/cert' in fn or '/z' in fn: continue
    for L in open(fn):
        r = json.loads(L)
        if r.get('status') == 'summary':
            for k, v in r['skipped'].items(): add(r['fam'], 'skip_' + k, v)
            continue
        fam = r['fam']
        if r['status'] == 'notSBO': add(fam, 'notSBO'); continue
        add(fam, 'inst'); add(fam, 'd%d' % r['d'])
        nb = sum(v for k, v in r['hist'].items() if int(k) > 1)
        if nb: add(fam, 'inst_badjoins')
        mx(fam, 'max_index', max(int(k) for k in r['hist']))
        add(fam, 'splitjoins', sum(r['hist'].values())); add(fam, 'badjoins', nb)
        for where, agg in [('P', r['P'])] + [('F', t['res']) for t in r['facetests']]:
            add(fam, where + '_pts', agg.get('n', 0))
            if where == 'F': add(fam, 'F_tests'); add(fam, 'F_badj', 1 if sum(v for k, v in t['hist'].items() if int(k) > 1) else 0) if False else None
            for k in ('fail_SS', 'fail_PY', 'fail_R2any', 'fail_R2all', 'zero'):
                add(fam, where + '_' + k, agg.get(k, 0))
            mx(fam, where + '_maxfail', agg.get('maxfail', 0))
        for t in r['facetests']:
            add(fam, 'F_tests')
            if sum(v for k, v in t['hist'].items() if int(k) > 1): add(fam, 'F_withbad')
keys = ['inst', 'notSBO', 'd6', 'd7', 'd8', 'd9', 'inst_badjoins', 'max_index', 'splitjoins', 'badjoins', 'P_pts', 'P_fail_SS', 'P_fail_PY', 'P_fail_R2any',
        'P_fail_R2all', 'P_zero', 'P_maxfail', 'F_tests', 'F_withbad', 'F_pts', 'F_fail_SS', 'F_fail_PY', 'F_fail_R2any', 'F_fail_R2all', 'F_zero', 'F_maxfail']
print('| fam | ' + ' | '.join(keys) + ' |')
for fam, c in rows.items():
    print('| %s | ' % fam + ' | '.join(str(c.get(k, 0)) for k in keys) + ' |')
for fam, c in rows.items():
    print(fam, {k: v for k, v in c.items() if k.startswith('skip_')})
