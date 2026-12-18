"""Graffiti-style conjecture generation for r+(A): compute invariants on every class
(m <= 8) and test candidate formulas of the form max(3, invariant + c) for exact fit."""
import itertools, json
from collections import Counter
from multiprocessing import Pool
from mntu import parse_line
from exact_recheck import exact
def invariants(A):
    m = len(A); w = max(map(sum, A))
    rows = [frozenset(j for j in range(m) if A[i][j]) for i in range(m)]
    heavy = [r for r in rows if len(r) == w]
    pairs_heavy = max([len(a | b) for a, b in itertools.combinations(heavy, 2)] or [w])
    pairs_any = max(len(a | b) for a, b in itertools.combinations(rows, 2))
    # union of all heavy rows
    uh = len(frozenset().union(*heavy))
    cols = [sum(A[i][j] for i in range(m)) for j in range(m)]
    return dict(m=m, w=w, nheavy=len(heavy), u2h=pairs_heavy, u2=pairs_any, uh=uh, cmax=max(cols))
def job(line):
    A = [list(r) for r in parse_line(line)]
    w, r0, rp, _ = exact(line)
    d = invariants(A); d["rplus"] = rp; return d
if __name__ == "__main__":
    lines = []
    for m in (4, 5, 6, 7):
        lines += open("../data/mntu_dlex_%d.txt" % m).read().splitlines()
    lines += open("../data/mntu_dlex_8_classes.txt").read().splitlines()
    lines = [l for l in lines if max(sum(map(int, r)) for r in l.split()[1:]) > 2]
    with Pool(4) as p: data = p.map(job, lines)
    data = [d for d in data if d["w"] > 2]          # odd cycles (w=2) are settled: r = 3
    keys = ["w", "u2h", "u2", "uh", "nheavy", "cmax", "m"]
    found = []
    for k1, k2 in itertools.combinations_with_replacement(keys, 2):
        for c1 in range(-4, 2):
            for c2 in range(-4, 2):
                if all(d["rplus"] == max(3, d[k1] + c1, d[k2] + c2) for d in data):
                    found.append("r+ = max(3, %s%+d, %s%+d)" % (k1, c1, k2, c2))
    print("fitting formulas:", found[:20] or "none")
    tab = Counter((d["m"], d["w"], d["nheavy"], d["u2h"], d["uh"], d["rplus"]) for d in data)
    print("(m, w, #heavy, max|Ji∪Jj| heavy, |∪heavy|, r+) : count")
    for k, v in sorted(tab.items()): print(k, v)
