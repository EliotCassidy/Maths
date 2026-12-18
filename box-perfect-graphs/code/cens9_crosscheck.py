"""Cross-check the fast tester against the original exact tester boxperfect.box_perfect (all faces, incl.
x_v=0 ones) on the 27 flagged graphs and a random sample of non-flagged 9-vertex candidates; also re-check
minimality of the 27 directly (every G-v box-perfect by boxperfect.box_perfect)."""
import random, time, sys
from cens9_lib import g6_decode, edges_of, delete
from boxperfect import box_perfect
F = open("../data/cens9_minimal9.txt").read().split()
C = [s for s in open("../data/cens9_candidates.txt").read().split() if s not in set(F)]
random.seed(2026); S = random.sample(C, int(sys.argv[1]))
t = time.time()
for s in (F if len(sys.argv) < 3 else []):
    n, adj = g6_decode(s)
    bp = box_perfect(n, set(edges_of(n, adj)))
    dels = [box_perfect(*(lambda m, a: (m, set(edges_of(m, a))))(*delete(n, adj, v))) for v in range(n)]
    print("flagged", s, "box_perfect=", bp, "all deletions box-perfect=", all(dels), "%.0fs" % (time.time() - t), flush=True)
bad = 0
for i, s in enumerate(S):
    n, adj = g6_decode(s)
    if not box_perfect(n, set(edges_of(n, adj))):
        bad += 1; print("DISAGREEMENT", s, flush=True)
print("sample of %d non-flagged candidates: disagreements=%d  %.0fs" % (len(S), bad, time.time() - t), flush=True)
