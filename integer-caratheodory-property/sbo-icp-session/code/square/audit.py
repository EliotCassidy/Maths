"""Second checker for certificates.txt, written from section 2 of square_REPORT.md.  Shares no code with check.cpp.
For l = 3t+c every lower bound on the value k at J is an integral affine function p*t+q.  All tests are done exactly for
t <= TMAX, and symbolically for larger t by comparing (slope, constant).  The program records the largest constant that
enters a comparison and asserts that TMAX is past the last possible change of sign.
It also removes each single line in turn and compares its verdict on the damaged case with that of check.cpp.
Usage: python3 audit.py certificates.txt CHECKER"""
import subprocess, sys
from itertools import combinations_with_replacement as cwr, product
from multiprocessing import Pool

SQ = {"0": (1, 0, 0), "1": (1, 1, 0), "2": (1, 0, 1), "3": (1, 1, 1)}
TMAX = 60
big = 0


class Bad(Exception): pass


def dot(v, p): return v[0] * p[0] + v[1] * p[1] + v[2] * p[2]
def add(*ps): return tuple(map(sum, zip(*ps)))
def mul(n, p): return tuple(n * x for x in p)


def nonneg(p, q, t):        # p*t+q >= 0, t None means all t > TMAX
    global big
    big = max(big, abs(q))
    return p * t + q >= 0 if t is not None else p > 0 or (p == 0 and q >= 0)


class Row:                  # the slacks with fixed (a,b), l = 3t+c; one t, or the whole tail
    def __init__(s, a, b, c, t): s.a, s.b, s.c, s.t = a, b, c, t
    def at(s, p): return 3 * p[0], s.c * p[0] + s.a * p[1] + s.b * p[2]          # (slope, constant) of g(p)
    def ge(s, x, y): return nonneg(x[0] - y[0], x[1] - y[1], s.t)
    def mx(s, x, y): return x if s.ge(x, y) else y


def rows_for(av, w, trip):
    R = []
    for a, b, c in product((-1, 0, 1), (-1, 0, 1), range(3)):
        for t in list(range(TMAX + 1)) + [None]:
            r = Row(a, b, c, t)
            ch = [r.at(z) for z in av]
            if any(not r.ge(x, (0, 0)) for x in ch): continue
            if a == b == 0 and c == 0 and t == 0: continue
            s = add(*[ch[i] for i in trip])
            if len(set(trip)) == 1 and r.ge(s, (0, 1)): s = (s[0], s[1] + 1)
            need = r.mx((0, 4), s)
            gw = r.at(w)
            # least k with 3k+g(w) >= need; slopes are divisible by three
            p, q = need[0] - gw[0], need[1] - gw[1]
            assert p % 3 == 0
            r.k = (p // 3, -((-q) // 3)); R.append(r)
    return R


class Ctx:
    def __init__(s, av, w, R, known, out): s.av, s.w, s.R, s.known, s.out = av, w, R, known, out
    def low(s, r):
        k = r.k
        for p in s.known:
            g = r.at(p); k = r.mx(k, (-g[0], -g[1]))
        return k
    def prepare(s): s.K = [(r, s.low(r)) for r in s.R]
    def isin(s, p): return all(r.ge(add(k, r.at(p)), (0, 0)) for r, k in s.K)
    def isout(s, p):
        for o in s.out:
            if all(r.ge(add(k, r.at(o)), (0, 0)) or r.ge(r.at(o), r.at(p)) for r, k in s.K): return True
        return False


def options(c, f):
    q = len(c.av); rule = f[0]; v = list(map(int, f[1:])); U = tuple(v[:3]); n = v[3:3 + q]
    if len(v) != 3 + q * (2 if rule == "F" else 1) or min(v[3:]) < 0: raise Bad("syntax")
    tot = lambda n: add((0, 0, 0), *[mul(x, z) for x, z in zip(n, c.av)])
    minus = lambda p, *z: add(p, *[mul(-1, x) for x in z])
    if not c.isin(U): raise Bad("U")
    if rule == "T":
        V = minus(c.w, U, U, tot(n)); used = {i for i in range(q) if n[i]}
        if len(used) > 1 or not c.isin(V): raise Bad("T")
        # the two decompositions together must contain a set of types that with `used` has at least two members
        need = [(j,) for j in range(q) if j not in used] if used else [(i, j) for i in range(q) for j in range(i)]
        res = []
        for S in need:
            for where in product((0, 1), repeat=len(S)):
                a = [minus(Y, *[c.av[j] for j, h in zip(S, where) if h == side]) for side, Y in ((0, U), (1, V)) if side in where]
                res.append(a)
        return res
    zA = tot(n); D = minus(c.w, U, U, U)
    if not c.isin(minus(U, zA)): raise Bad("U-zA")
    blk = [r for r, _ in c.K if not r.ge(r.at(add(D, mul(3, zA))), (0, 0))]
    if rule == "B":
        if blk: raise Bad("B")
        return []
    if rule != "F": raise Bad("rule")
    if len(blk) != 1 or blk[0].t is None: raise Bad("F block")
    if any(not r.ge(r.at(D), (0, -2)) for r, _ in c.K): raise Bad("F size")
    n2 = v[3 + q:]; V = minus(c.w, U, U, tot(n2)); g = blk[0]
    if not c.isin(V): raise Bad("F V")
    pos = [i for i in range(q) if g.ge(g.at(c.av[i]), (0, 1))]
    if any(n2[i] for i in pos): raise Bad("F n2")
    return [[minus(V, c.av[i])] for i in pos]


def verify(block):
    """verify the lines of one case, raise Bad if they are no proof"""
    _, face, *x = block[0].split(); x = list(map(int, x)); av = [SQ[i] for i in face]
    w = add(*[mul(x[i], SQ[str(i)]) for i in range(3)]); R = rows_for(av, w, x[3:])
    pos = 1

    def go(known, out):
        nonlocal pos
        known = list(known)
        while True:
            if pos >= len(block): raise Bad("end")
            f = block[pos].split(); pos += 1
            c = Ctx(av, w, R, known, out); c.prepare()
            if f[0] == "X":
                if any(c.isin(o) for o in out): return
                raise Bad("X")
            if f[0] == "S":
                p = tuple(map(int, f[1:])); go(known, out + [p]); go(known + [p], out); return
            left = set()
            for alt in options(c, f[1:]):
                if not any(c.isout(p) for p in alt): left.add(frozenset(p for p in alt if not c.isin(p)))
            if f[0] == "0":
                if left: raise Bad("alternatives")
                return
            if f[0] != "1" or len(left) != 1: raise Bad("not one")
            known += list(left)[0]
    go([], [])
    if pos != len(block): raise Bad("extra lines")


def ok(block):
    try: verify(block); return True
    except Bad: return False


def first(block):           # verdict of check.cpp on one case: it accepts all lines, then reports the other cases as missing
    out = subprocess.run([sys.argv[2]], input="\n".join(block) + "\n", capture_output=True, text=True).stdout
    assert out.startswith("REJECTED")
    return "cases missing" in out


def job(block):
    verify(block)
    assert first(block)
    n = [0] * 5
    for i in range(1, len(block)):
        damaged = block[:i] + block[i + 1:]
        a = ok(damaged); k = 0 if block[i][0] == "1" else 2
        n[k] += 1; n[k + 1] += a; n[4] += a != first(damaged)
    return [len(block) - 1] + n + [big]


if __name__ == "__main__":
    L = open(sys.argv[1]).read().split("\n")[:-1]
    heads = [i for i, x in enumerate(L) if x[0] == "C"] + [len(L)]
    blocks = [L[a:b] for a, b in zip(heads, heads[1:])]
    want = {("C %s %d %d %d %d %d %d" % ((f,) + r + T)) for f in ("03", "01", "012", "0123")
            for r in product(range(3), repeat=3) for T in cwr(range(len(f)), 3)}
    assert len(blocks) == len(want) == 1026 and {b[0] for b in blocks} == want
    with Pool(4) as p: res = p.map(job, blocks, chunksize=4)
    s = [sum(c) for c in zip(*res)]; m = max(r[-1] for r in res)
    assert 2 * m < 3 * TMAX          # nonzero slopes are integers, at least 1, so signs are settled for t > m
    assert m < TMAX
    print("second checker:", len(blocks), "cases proved,", s[0], "lines, constants at most", m)
    print("one derived step removed:", s[1], "files,", s[2], "still proofs")
    print("one split or closing line removed:", s[3], "files,", s[4], "still proofs")
    print("verdicts that differ from check.cpp:", s[5])
