import sys, json, time
from solver import *
m = int(sys.argv[1])
seen = {}
for line in open(sys.argv[2] if len(sys.argv)>2 else f"../data/mntu_raw_{m}.txt"):
    A = parse_line(line)
    c = canon(A)
    seen.setdefault(c, A)
print(f"m={m}: {len(seen)} classes up to row/col permutation", flush=True)
out = []
for c, A in seen.items():
    A = [list(r) for r in c]
    Ainv = inverse_frac(A)
    half = all(abs(x) == Fraction(1, 2) for row in Ainv for x in row)
    colev = all(sum(A[i][j] for i in range(m)) % 2 == 0 for j in range(m))
    t = time.time()
    r = r_values(A)
    ver = verify_result(A, r["free_R"], r["free_H"]) if r["r_free"] is not None else None
    ex = sum(A[i][j] for i in range(m) for j in range(m))
    rec = {"A": ["".join(map(str, row)) for row in A], "det": det_int(A), "inv_half": half,
           "cols_even": colev, "sum_mod4": ex % 4, "GA_perfect": r["GA_perfect"],
           "r_strict": r["r_strict"], "r_free": r["r_free"], "free_R": r.get("free_R"),
           "free_H": r.get("free_H"), "verified": ver[:1] + ver[2:] if ver else None,
           "transpose_canon_same": canon([list(x) for x in zip(*A)]) == c}
    out.append(rec)
    print(rec["A"], "det", rec["det"], "half", half, "GApf", r["GA_perfect"], "r_strict", r["r_strict"],
          "r_free", r["r_free"], "verified(face&perfect, equimodular)", rec["verified"], f"{time.time()-t:.1f}s", flush=True)
json.dump(out, open(f"../data/results_{m}.json", "w"), indent=1, default=int)
