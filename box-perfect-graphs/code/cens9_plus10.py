"""Verify the 5 predicted 10-vertex minimal obstructions (co-H)^+ (H a 9-vertex minimal obstruction with box-perfect
complement): perfect (complement of perfect + universal vertex), non-box-perfect (bad face found by the fast tester,
which is sound for perfect graphs), and every deletion box-perfect: G-u = co-H (box-perfect, cens9_complement.py) and
G-v = (co-H - v)^+ is a connected perfect 9-vertex graph, box-perfect iff it is a census candidate and not flagged."""
from cens9_lib import *
from special_fastbp import bad_clique_faces
from cens9_analyze import bad_faces, extension_search
M9 = set(open("../data/cens9_minimal9.txt").read().split())
C9 = set(open("../data/cens9_candidates.txt").read().split())
for s in ["H@MQW~^", "H@h]^vv", "HAGX|Z^", "HAJe|~z", "HCXHg}~"]:
    n, adj = g6_decode(s)
    co = [(~adj[i]) & ((1 << n) - 1) & ~(1 << i) for i in range(n)]
    P = [a | (1 << n) for a in co] + [(1 << n) - 1]
    m = n + 1
    dels = canon([g6_encode(*delete(m, P, v)) for v in range(n)])
    ok = all(c in C9 and c not in M9 for c in dels)
    BF = bad_faces(m, P)
    f = BF[0]; e = extension_search(m, f)
    print(s, "->", canon([g6_encode(m, P)])[0], "deletions G-v (v != u) box-perfect:", ok, "#bad faces:", len(BF),
          "rank=%d dim=%d nverts=%d minors=%s minW=%s units=%d Wweights=%s" % (f["rank"], f["dim"], f["nverts"], f["minors"], e["minW"], len(e.get("units", [])), e.get("W_weights")), flush=True)
