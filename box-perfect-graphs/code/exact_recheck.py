import sys, itertools
from multiprocessing import Pool
from mntu import parse_line, affine_dim_exact, column_graph, is_perfect, is_minimally_nonTU
from uncovered import packings
def exact(line):
    A = [list(r) for r in parse_line(line)]; m = len(A)
    assert is_minimally_nonTU(A)
    n, E = column_graph(A); assert is_perfect(n, E)
    fam = [U for _, U in packings(A)]; sizes = []
    for r in range(m + 1):
        for R in itertools.combinations(range(m), r):
            Rs = set(R); pts = [[1 if i in U else 0 for i in R] for U in fam if U <= Rs]
            if len(pts) > r and affine_dim_exact(pts) == r: sizes.append(r); break
    w = max(map(sum, A)); rplus = min(s for s in sizes if s > 0)
    return (w, 0 in sizes, rplus, rplus != max(3, w - 1))
if __name__ == "__main__":
    lines = open(sys.argv[1]).read().splitlines()
    with Pool(3) as p: res = p.map(exact, lines, chunksize=4)
    from collections import Counter
    for k, v in sorted(Counter(res).items()): print("(wmax, r=0 feasible, r+, violates Conj1) =", k, ":", v)
