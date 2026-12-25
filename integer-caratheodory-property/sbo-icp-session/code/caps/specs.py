"""Normalised specs (c <= s/2, 0<c, s>=2) with n <= NMAX that are NOT settled by other results, i.e.
m >= 2, some c >= 2, and not (m == 2 and some block has c == 1).  Also face-spec computation."""
import itertools, sys
def norm(spec):
    out = []
    for s, c in spec:
        if c <= 0 or c >= s: continue
        out.append((s, min(c, s - c)))
    return tuple(sorted(out, reverse=True))
def needs_ap(spec):
    m = len(spec)
    return m >= 2 and any(c >= 2 for s, c in spec) and not (m == 2 and any(c == 1 for s, c in spec))
def all_specs(nmax):
    blocks = [(s, c) for s in range(2, nmax + 1) for c in range(1, s // 2 + 1)]
    res = set()
    def rec(cur, n, start):
        if cur: res.add(tuple(cur))
        for i in range(start, len(blocks)):
            s, c = blocks[i]
            if n + s <= nmax: rec(cur + [blocks[i]], n + s, i)
    rec([], 0, 0)
    return sorted({norm(sp) for sp in res})
def face_specs(spec):
    opts = [[(s - k - l, c - k) for k in range(0, c + 1) for l in range(0, s - c + 1)] for s, c in spec]
    return {norm(t) for t in itertools.product(*opts)}
if __name__ == '__main__':
    nmax = int(sys.argv[1])
    L = [sp for sp in all_specs(nmax) if needs_ap(sp)]
    for sp in L: print(','.join('%d:%d' % b for b in sp))
