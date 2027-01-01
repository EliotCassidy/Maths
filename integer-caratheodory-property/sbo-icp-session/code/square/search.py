"""Search for the case proofs of square_REPORT.md.  Usage: python3 search.py certificates.txt
Points are relative to J=(W-R)/3 in coordinates (d;x,y).  The output is verified by check.cpp, so an error here
cannot create a false proof.  A slack l*d+fx*x+fy*y+const is stored by its charges and least possible value at J."""
import sys
from itertools import combinations_with_replacement as cwr, product
from multiprocessing import Pool
import numpy as np

CORNER = [(1, 0, 0), (1, 1, 0), (1, 0, 1), (1, 1, 1)]
FACES = ["03", "01", "012", "0123"]
L = 120
F = np.array([(l, a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) for l in range(L + 1)])
BOX = list(product(range(-2, 4), range(-3, 4), range(-3, 4)))
sub = lambda *p: tuple(p[0][i] - sum(q[i] for q in p[1:]) for i in range(3))


class State:
    def __init__(s, av, W, low, out): s.av, s.W, s.low, s.out = av, W, low, out
    def g(s, p): return s.F @ np.array(p)
    def isin(s, p): return bool((s.low + s.g(p) >= 0).all())
    def witnesses(s, o): return s.low + s.g(o) < 0
    def isout(s, p):
        for o in s.out:
            w = s.witnesses(o)
            if (s.g(p)[w] <= s.g(o)[w]).all(): return o
        return None
    def new(s, low, out):
        t = State(s.av, s.W, low, out); t.F = s.F; t.cm = s.cm; return t
    def put(s, ps):
        low = s.low
        for p in ps: low = np.maximum(low, -s.g(p))
        return s.new(low, s.out)
    def omit(s, p): return s.new(s.low, s.out + [p])


def rules(s):
    P = [p for p in BOX if s.isin(p)]
    k = len(s.av)
    for U in P:
        D = sub(s.W, U, U, U); gD = s.g(D)
        for n, z in s.cm:
            if max(n) > 1 or (any(n) and not s.isin(sub(U, z))): continue
            B = gD + 3 * s.g(z) < 0
            if not B.any(): yield ("B", U, n), []; return
            if (gD >= -2).all() and B.sum() == 1:
                ch = [int(s.F[B][0] @ np.array(q)) for q in s.av]
                for n2, z2 in s.cm:
                    V = sub(s.W, U, U, z2)
                    if any(n2[i] and ch[i] for i in range(k)) or not s.isin(V): continue
                    yield ("F", U, n, n2), [[sub(V, s.av[i])] for i in range(k) if ch[i]]
    for U in P:
        for n, z in s.cm:
            V = sub(s.W, U, U, z)
            used = [i for i in range(k) if n[i]]
            if len(used) > 1 or not s.isin(V): continue
            if used: alts = [[sub(Y, s.av[j])] for j in range(k) if j != used[0] for Y in (U, V)]
            else: alts = [a for i in range(k) for j in range(k) if i != j for a in
                          ([sub(U, s.av[i], s.av[j])], [sub(V, s.av[i], s.av[j])], [sub(U, s.av[i]), sub(V, s.av[j])])]
            yield ("T", U, n), alts


def txt(why): return " ".join([why[0]] + [str(x) for t in why[1:] for x in t])


def solve(s, depth):
    """list of certificate lines, or None"""
    lines = []
    while True:
        for o in s.out:
            if s.isin(o): return lines + ["X"]
        best, prog = None, False
        for why, alts in rules(s):
            if any(all(s.isin(p) for p in a) for a in alts): continue
            u = []
            for a in alts:
                if any(s.isout(p) for p in a): continue
                a = sorted({p for p in a if not s.isin(p)})
                if a not in u: u.append(a)
            if not u: return lines + ["0 " + txt(why)]
            if len(u) == 1:
                lines.append("1 " + txt(why)); s = s.put(u[0]); prog = True; break
            if best is None or len(u) < len(best): best = u
        if not prog: break
    if depth == 0: return None
    cand = [p for a in best or [] for p in a] + [(0, 0, 0)] + [sub(z, y) for z in s.av for y in s.av if z != y]
    cand += list(s.av) + [sub((0, 0, 0), z) for z in s.av]
    for p in list(dict.fromkeys(cand))[:10]:
        if s.isin(p) or s.isout(p): continue
        for first, other in ((s.omit(p), s.put([p])), (s.put([p]), s.omit(p))):
            a = solve(first, depth - 1)
            if a is None: continue
            b = solve(other, depth)
            if b is None: return None
            if first.out == s.out: a, b = b, a
            return lines + ["S %d %d %d" % p] + a + b      # first the case p not in C, then p in C
    return None


def run(job):
    face, r, T = job
    av = [CORNER[int(c)] for c in face]
    W = tuple(sum(r[i] * CORNER[i][j] for i in range(3)) for j in range(3))
    ch = F @ np.array(av).T
    keep = (ch >= 0).all(1) & (F != 0).any(1)
    f, ch = F[keep], ch[keep]
    m = ch.min(1)
    gT = ch[:, list(T)].sum(1)
    least = np.maximum(4, 3 * m + ((ch == m[:, None]).sum(1) == 1) * (m > 0))
    least = np.maximum(least, gT + ((len(set(T)) == 1) & (gT > 0)))
    s = State(av, W, -((f @ np.array(W) - least) // 3), [])
    s.F = f
    s.cm = [(n, tuple(sum(n[i] * av[i][j] for i in range(len(av))) for j in range(3)))
            for n in product(range(5), repeat=len(av)) if sum(n) <= 4]
    for depth in range(4):
        c = solve(s, depth)
        if c: return ["C %s %d %d %d %d %d %d" % ((face,) + r + T)] + c
    return ["FAILED", str(job)]


if __name__ == "__main__":
    jobs = [(f, r, T) for f in FACES for r in product(range(3), repeat=3) for T in cwr(range(len(f)), 3)]
    with Pool(4) as pool, open(sys.argv[1], "w") as out:
        n = bad = 0
        for c in pool.imap(run, jobs, chunksize=1):
            n += 1; bad += c[0] == "FAILED"
            if c[0] == "FAILED": print(c)
            out.write("\n".join(c) + "\n")
    print("cases", n, "failed", bad)
