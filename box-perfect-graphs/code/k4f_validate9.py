"""Cross-check: random sample of connected K4-free perfect 9-vertex graphs that the census declared good
(box-perfect) although their clique matrix is not TU; re-test with the brute-force boxperfect.py (all faces)."""
import random, sys
from pathlib import Path
from k4f_lib import *
from boxperfect import box_perfect
good = open(Path(__file__).resolve().parents[1] / "data" / "k4f_goodconn_9.txt").read().split()
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
cnt = 0; agree = 0
for s in random.sample(good, 400):
    n, adj = g6_decode(s); M, Q = clique_matrix(n, adj)
    if is_TU_small(M): continue
    E = [(u, v) for u in range(n) for v in range(u+1, n) if adj[u] >> v & 1]
    r = box_perfect(n, E); cnt += 1; agree += r
    if not r: print("DISAGREE", s, flush=True)
    if cnt >= 40: break
print("non-TU good graphs rechecked:", cnt, "box-perfect by brute force:", agree)
