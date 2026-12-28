"""runpairs.py EXE CELLS WORKERS [FIRST]: every unordered pair of cell types, all relative
labellings.  Pairs with both indices below FIRST are omitted.  Prints a line per pair
as it is verified and a last line starting 'ALL VERIFIED' only if every pair passed.  Any failure or malformed record raises an exception."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
exe, cells, workers = sys.argv[1], sys.argv[2], int(sys.argv[3])
first = int(sys.argv[4]) if len(sys.argv) > 4 else 0
data = open(cells).read(); n = len(data.split())
keys = ('orbits', 'thin', 'adaptive', 'failed', 'nodes')
def job(p):
    i, j = p
    q = subprocess.run([exe, str(i), str(j)], input=data, text=True, capture_output=True, timeout=1500)
    assert q.returncode == 0, (p, q.stdout[-300:], q.stderr[-300:])
    line, hist = q.stdout.splitlines(); t = line.split()
    assert t[:3] == [str(i), 'x', str(j)]
    v = [int(t[t.index(k) + 1]) for k in keys]
    top = t[t.index('direct') + 1].split('/'); fac = t[t.index('facets') + 1].split('/')
    assert v[0] > 0 and v[3] == 0 and v[0] - v[1] == int(top[1]) == sum(int(x.split('=')[1]) for x in hist.split())
    return i, v + [int(top[0]), int(top[1]), int(fac[0]), int(fac[1])]
work = [(i, j) for i in range(n) for j in range(i, n) if j >= first]
tot = [0] * 9
with ThreadPoolExecutor(workers) as pool:
    for (i, v), (_, j) in zip(pool.map(job, work), work):
        print(i, j, *v, flush=True)
        for a in range(9): tot[a] += v[a]
names = keys + ('direct', 'full', 'direct facets', 'facets')
print('ALL VERIFIED type pairs', len(work), ' '.join(f'{a}={b}' for a, b in zip(names, tot)))
