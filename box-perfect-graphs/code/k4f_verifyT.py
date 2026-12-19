"""Exhaustive check of Theorem T on connected K4-free perfect graphs with <= 10 vertices.
Class T: no edge of a hole lies in a triangle.  Claim: for G in T,  box-perfect <=> 3-sun-free <=> B_G TU.
Box-perfection status comes from the census (k4f_good_<n>.txt for n<=9, k4f_c10_*.progress for n=10)."""
import itertools, subprocess, sys, os
from pathlib import Path
from k4f_lib import *
DATA = str(Path(__file__).resolve().parents[1] / "data")


def comp_reach(n, adj, a, b, banned):
    seen = (1 << a); stack = [a]
    while stack:
        u = stack.pop()
        nb = adj[u] & ~seen & ~banned
        if u == a: nb &= ~(1 << b)          # remove edge ab
        if nb >> b & 1 and u != a: return True
        seen |= nb
        while nb:
            x = nb & -nb; stack.append(x.bit_length() - 1); nb ^= x
    return False


def in_T(n, adj):
    for a in range(n):
        for b in range(a + 1, n):
            if not adj[a] >> b & 1: continue
            common = adj[a] & adj[b]
            if not common: continue
            if comp_reach(n, adj, a, b, common): return False   # edge ab in a triangle and on a hole
    return True


def has_3sun(n, adj):
    for S in itertools.combinations(range(n), 6):
        m = sum(1 << v for v in S)
        deg = {v: popcount(adj[v] & m) for v in S}
        if sum(deg.values()) != 18: continue
        two = [v for v in S if deg[v] == 2]; four = [v for v in S if deg[v] == 4]
        if len(two) != 3 or len(four) != 3: continue
        if any(adj[u] >> v & 1 for u, v in itertools.combinations(two, 2)): continue
        if not all(adj[u] >> v & 1 for u, v in itertools.combinations(four, 2)): continue
        pairs = {adj[t] & m for t in two}
        if len(pairs) == 3: return True
    return False


def statuses(n):
    """list of (g6, n, adj, boxperfect)"""
    if n <= 9:
        gs = subprocess.run(["nauty-geng", "-ckPq", str(n)], capture_output=True, text=True).stdout.split()
        good = set(open(os.path.join(DATA, "k4f_good_%d.txt" % n)).read().split())
        cs = canon_batch(gs)
        return [(s, c in good) for s, c in zip(gs, cs)]
    out = []
    for r in (0, 1):
        st = {}
        for l in open(os.path.join(DATA, "k4f_c10_%d.progress" % r)):
            p = l.split()
            if len(p) == 2: st[p[0]] = p[1]
        gs = subprocess.run(["nauty-geng", "-ckPq", "10", "%d/2" % r], capture_output=True, text=True).stdout.split()
        out += [(s, st.get(s) in ("tu", "good")) for s in gs]
    return out


if __name__ == "__main__":
    tot = {}
    for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        cnt = dict(all=0, inT=0, bp=0, sunfree=0, tu=0, viol=0)
        for s, bp in statuses(n):
            cnt["all"] += 1
            nn, adj = g6_decode(s)
            if not in_T(nn, adj): continue
            cnt["inT"] += 1
            M, Q = clique_matrix(nn, adj)
            tu = is_TU_small(M); sf = not has_3sun(nn, adj)
            cnt["bp"] += bp; cnt["sunfree"] += sf; cnt["tu"] += tu
            if not (bp == sf == tu):
                cnt["viol"] += 1; print("VIOLATION", s, bp, sf, tu, flush=True)
        print("n=%d" % n, cnt, flush=True)
