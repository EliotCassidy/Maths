"""Pool of strictly SBO, (mostly) non-gammoid matroids from Examples A, D, cf11, cf13a/b, cand15 and their duals/minors/truncations."""
import sys; sys.path.insert(0, '/private/tmp/claude-501/s/818939804822/scratchpad/w14')
from mops import *
import ex, pickle, os
def build():
    base = []
    for k in ['A', 'D', 'cf11', 'cf13a', 'cf13b', 'c15']:
        n, B1, B2 = ex.ALL[k]()
        base.append((k + '.1', n, B1)); base.append((k + '.2', n, B2))
    out = {}
    def add(name, n, B):
        r = popc(B[0])
        if r < 2 or n - r < 2: return
        key = (n, r); fs = frozenset(B)
        L = out.setdefault(key, [])
        if all(fs != frozenset(x[1]) for x in L): L.append((name, B))
    for name, n, B in base:
        if name == 'A.2': continue
        add(name, n, B); add(name + '*', n, dual(B, n))
        for e in range(n):
            D = delete(B, n, e); C = contract(B, n, e)
            if popc(D[0]) == popc(B[0]): add(name + '\\%d' % e, n - 1, D)
            if any(b >> e & 1 for b in B) and not all(b >> e & 1 for b in B): add(name + '/%d' % e, n - 1, C)
        T = truncate(B, n)
        if sbo(T, n): add(name + 'T', n, T)
    return out
if __name__ == '__main__':
    P = build(); pickle.dump(P, open('pool.pkl', 'wb'))
    for k in sorted(P): print(k, len(P[k]))
