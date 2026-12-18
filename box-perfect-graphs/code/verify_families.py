import time
from families import F2, F3, fast_mntu
from constructions import construct_heavy, construct_wm1, check
from mntu import is_perfect, column_graph
for name, fam, args in (("F2", F2, (3, 5, 7, 9)), ("F3", F3, (2, 3, 4, 5))):
    for a in args:
        A = fam(a); m = len(A); t = time.time()
        mn = fast_mntu(A) if m <= 10 else "skipped"
        w = max(map(sum, A))
        R, H = (construct_heavy(A) if w == m else construct_wm1(A))
        ok = check(A, R, H) if m + len(R) <= 18 else "skipped"
        allones_col = any(all(A[i][j] for i in range(m)) for j in range(m))
        print(f"{name}({a}): m={m} mnTU={mn} wmax={w} all-ones column={allones_col} |R|={len(R)} face&perfect={ok} [{time.time()-t:.0f}s]", flush=True)
