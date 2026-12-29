"""join.py W H0 H1 PATTERN WORKERS : one proof tree, built by continuing unfinished ones. For the few cases marked variant 99 in cases.txt.
A tree is kept as a list of finished text and open branches. An open branch is given by the path to it (SCRIPT in search.cpp) and is
a job of its own. If a job fails with all settings, its unfinished tree is split at its open branches. The state is kept in
W/H0.H1.PATTERN.join, so a run can be continued. The result W/H0.H1.PATTERN.tree is checked by check.cpp like every other tree."""
import json, os, subprocess, sys, threading, time
work, h0, h1, pattern, workers = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
here = os.path.dirname(os.path.abspath(__file__)); name = f'{work}/{h0}.{h1}.{pattern}'; os.makedirs(name + '.join', exist_ok=True)
variants = {int(l.split()[0]): dict(z.split('=') for z in l.split()[1:]) for l in open(here + '/variants.txt')}
plan = [(8, 20), (27, 60), (13, 60), (19, 100), (34, 100), (28, 100), (27, 300)]
def parse(lines, base):
    """Complete part of an unfinished tree, and the paths to its open branches in the order in which their subtrees follow."""
    path = []; notes = []; good = 0; last = None                 # path: [derived sets, branch, child]
    for i, l in enumerate(lines):
        if l[0] in 'CD': notes.append(l)
        elif l[0] in 'NP': path.append([notes, l, 0]); notes = []
        else:
            assert l[0] in 'LX'; notes = []; good = i + 1
            while path and path[-1][2]: path.pop()
            if not path: return lines[:good], []
            path[-1][2] = 1; last = [tuple(z) for z in path]
    if not good: return [], [base]
    side = lambda j, d: 1 if j == d else last[j][2]
    return lines[:good], [base + [x for j in range(d + 1) for x in ['- ' + n for n in last[j][0]] + [f'{side(j, d)} {last[j][1]}']]
                          for d in reversed(range(len(last))) if d == len(last) - 1 or not last[d][2]]
lock = threading.Lock(); count = 0
def item(kind, data):
    global count; count += 1; f = f'{name}.join/{count}.{kind}'; open(f, 'w').write(''.join(l + '\n' for l in data)); return dict(kind=kind, file=f, tries=0, busy=False)
def save(): json.dump([count, tree], open(name + '.join/new', 'w')); os.replace(name + '.join/new', name + '.join/state')
if os.path.exists(name + '.join/state'):
    count, tree = json.load(open(name + '.join/state'))
    for z in tree: z['busy'] = False
else: tree = [item('open', [])]
def run(z, variant, limit):
    e = dict(os.environ, PROBE='16', PP='1', PM='2', CANDW='8', SCORE='3', DL='100', CL='30', SPLIT=f'{h0} {h1}', PATTERN=pattern, SRANGE='0 1 1 1'); e.update(variants[variant])
    if os.path.getsize(z['file']): e['SCRIPT'] = z['file']
    y = here + '/y8.txt'; out = z['file'] + '.run'
    with open(out, 'w') as f:
        try: subprocess.run(['nice', work + '/search', '8', '4', y, '8', '4', y, '40000000', '1'], env=e, stdout=f, stderr=subprocess.DEVNULL, timeout=limit)
        except subprocess.TimeoutExpired: pass
    t = open(out).read(); os.remove(out); t = t[:t.rfind('\n') + 1].split('\n')[:-1]
    if t and t[0].startswith('events'): t[0] = t[0].split(' ', 2)[2].lstrip()
    end = t.pop() if t and t[-1].split()[0] in ('DONE', 'OPEN', 'STOP') else ''; return t, end
def worker():
    while True:
        with lock:
            todo = [z for z in tree if z['kind'] == 'open']; free = [z for z in todo if not z['busy']]
            if not todo: return
            z = min(free, key=lambda z: z['tries']) if free else None
            if z: z['busy'] = True
        if not z: time.sleep(1); continue
        k = z['tries']; t, end = run(z, *plan[k])
        assert not end.startswith('OPEN'), end                  # a system that satisfies all rules: no proof
        with lock:
            i = next(i for i, y in enumerate(tree) if y is z)
            if end.startswith('DONE'): tree[i:i + 1] = [item('text', t)]
            elif k == len(plan) - 1:
                a, b = parse(t, open(z['file']).read().split('\n')[:-1]); tree[i:i + 1] = ([item('text', a)] if a else []) + [item('open', s) for s in b]
            else: z['tries'] += 1; z['busy'] = False
            save()
W = [threading.Thread(target=worker) for _ in range(workers)]
for t in W: t.start()
for t in W: t.join()
if all(z['kind'] == 'text' for z in tree):
    with open(name + '.tree', 'w') as f:
        f.write(f'CASE {h0} {h1} {pattern} 0 1 1 1\n')
        for z in tree: f.write(open(z['file']).read())
        f.write('DONE joined\n')
    print(name + '.tree')
