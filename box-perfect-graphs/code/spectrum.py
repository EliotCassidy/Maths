import sys, json, itertools
from uncovered import *
from solver import r_values
def spectrum(A):
    """sizes r for which SOME R of size r works with H=G(A) (rho-condition)."""
    m = len(A); fam = [U for _, U in packings(A)]; sizes = []
    for r in range(m + 1):
        for R in itertools.combinations(range(m), r):
            Rs = set(R); pts = [[1 if i in U else 0 for i in R] for U in fam if U <= Rs]
            if pts and affine_dim_exact(pts) == r: sizes.append(r); break
    return sizes
if __name__ == "__main__":
    for m in range(3, 8):
        recs = json.load(open(f"../data/results_{m}.json"))
        for rec in recs:
            A = [[int(c) for c in row] for row in rec["A"]]
            allones = any(all(row) for row in A)
            print(m, "GApf", rec["GA_perfect"], "r", rec["r_free"], "spectrum(H=G(A))", spectrum(A), "allones-row", allones,
                  "rowwts", sorted(sum(r) for r in A), "colwts", sorted(sum(c) for c in zip(*A)))
