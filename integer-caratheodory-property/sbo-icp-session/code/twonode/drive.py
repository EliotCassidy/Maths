"""drive.py W H0 H1 SECONDS WORKERS : splits the signs of the events of one critical pair until every pattern closes.
The state is kept in W/H0.H1.json, so the run can be continued. Patterns that are images of others under a symmetry are skipped.
Nothing here is trusted: check.cpp tests the trees and the coverage. W/search must exist, see README.md."""
import json, os, re, subprocess, sys, threading, time
from itertools import permutations, product
work, h, end, workers = sys.argv[1], (int(sys.argv[2]), int(sys.argv[3])), time.time() + float(sys.argv[4]), int(sys.argv[5])
here = os.path.dirname(os.path.abspath(__file__)); name = f'{work}/{h[0]}.{h[1]}.json'
masks = [m for m in range(256) if bin(m).count('1') == 4]; word = open(here + '/y8.txt').read().split()[0]
B = [m for m, z in zip(masks, word) if z == '1']; F = [m for m, z in zip(masks, word) if z == '0']
def maps():                                     # automorphisms and dualities as permutations of the facets
    out = [], []
    for p in permutations(range(8)):
        G = [sum(1 << p[e] for e in range(8) if m >> e & 1) for m in F]
        for k in (0, 1):
            I = [g ^ 255 * k for g in G]
            if all(g in F for g in I): out[k].append([F.index(g) for g in I])
    return out
height = lambda v, i: 0 if i < 0 else 3 - bin(v & F[i]).count('1')
event = [(t, i) for i in range(8) for t in (0, 1) if i != h[t] and any(height(v, i) == 3 and height(v, h[t]) <= 1 for v in B)]
group = set()
for kind in maps():
    for m in product(kind, kind):
        for swap in (0, 1):
            f = lambda t, i: (t ^ swap, -1 if i < 0 else m[t][i])
            if {f(0, h[0]), f(1, h[1])} == {(0, h[0]), (1, h[1])}: group.add(tuple(event.index(f(*e)) for e in event))
def image(g, p):
    q = [''] * len(p)
    for i, z in enumerate(p): q[g[i]] = z
    return q
def known(p, L): return any(all(y in ('?', x) for x, y in zip(image(g, p), q)) for g in group for q in L)
def run(p, variant, limit):
    q = subprocess.Popen(['nice', 'bash', here + '/tree.sh', work, str(variant), str(h[0]), str(h[1]), p, '0'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, start_new_session=True)
    try: r = q.communicate(timeout=max(.1, limit))[0]
    except subprocess.TimeoutExpired: os.killpg(q.pid, 9); q.communicate(); return 'TIME', 0
    m = re.search(r'(PROVED|OPEN|STOP) nodes (\d+)', r); return (m[1], int(m[2])) if m else ('ERROR', 0)
state = json.load(open(name)) if os.path.exists(name) else dict(todo=[['?' * len(event), 0]], done=[], open=[])
# variants and time limits for full sign vectors: many short runs first, since running times differ widely between variants
plan = [(0, 20), (1, 20), (8, 60), (13, 60), (19, 60), (27, 100), (29, 100), (27, 600), (34, 600), (29, 600), (19, 600), (35, 600), (27, 2400), (34, 2400), (0, 7200)]
lock = threading.Lock(); busy = []
def save():
    json.dump(dict(state, todo=state['todo'] + busy), open(name + '.new', 'w')); os.replace(name + '.new', name)
def worker():
    while time.time() < end:
        with lock:                              # least tried first, then the most decided
            state['todo'].sort(key=lambda c: (c[1], c[0].count('?'))); c = state['todo'].pop(0) if state['todo'] else None
            if c: busy.append(c)
        if not c:
            if not busy: return
            time.sleep(.1); continue
        p, k = c; part = '?' in p; found = None
        for v, l in ((0, 4), (1, 3)) if part else (plan[min(k, len(plan) - 1)],):
            r, nodes = run(p, v, min(l, end - time.time()))
            if r in ('PROVED', 'OPEN'): found = r, v, nodes; break
        with lock:
            busy.remove(c)
            if found: state['done' if found[0] == 'PROVED' else 'open'].append([p, found[1], found[2]])
            elif time.time() >= end: state['todo'].append(c)
            elif not part: state['todo'].append([p, k + 1])
            else:
                i = p.index('?')
                for z in '+-':
                    q = p[:i] + z + p[i + 1:]
                    if not known(q, [d[0] for d in state['done'] + state['todo'] + busy]): state['todo'].append([q, 0])
            save()
T = [threading.Thread(target=worker) for _ in range(workers)]
for t in T: t.start()
for t in T: t.join()
print(*h, 'events', len(event), 'symmetries', len(group), 'closed', len(state['done']), 'systems', sum(d[2] for d in state['done']), 'todo', len(state['todo']), 'open', len(state['open']))
