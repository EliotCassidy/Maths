"""Systematic search: which of the 9 minimal 8-vertex obstructions are obtained by
  (a) two splits from the 3-sun, (b) one split from co-3-sun+dom (F@d^w),
  (c) one split from ANY perfect non-box-perfect 7-vertex graph,
  (d) one unfolding of the 3-sun (CGR, strict and relaxed),
where split(G,v,X,Y): delete v, add non-adjacent x~X, y~Y, X,Y subsets of N(v) (X = N(v) allowed:
then the operation just adds a 'partial twin' y of v).  For every hit we also test the FACE CONDITION of
the Split Lemma w.r.t. the bad faces of the parent: every tight clique K containing v has K-v in X or in Y,
and some tight K0 containing v has K0-v in X & Y (for some row basis of tight cliques: we test the
weaker 'some tight clique' version and report it)."""
import itertools, networkx as nx
from special_lib import *
from special_ops import *
from boxperfect import box_perfect
from mntu import is_perfect
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
bank = IsoBank()
for s in ALL8: bank.add(g6(s), s)

def face_condition(G, v, X, Y):
    """True if for some bad face F of the parent G the split lemma hypotheses hold for the set of all
    tight cliques of F (all tight cliques used, then a row basis containing K0 can be extracted)."""
    st = Stab(G)
    for f in st.bad_faces():
        T = [set(st.cliques[i]) for i in f["tight"]]
        Tv = [K - {v} for K in T if v in K]
        if not Tv: continue
        if all(K <= X or K <= Y for K in Tv) and any(K <= X & Y for K in Tv):
            return True
    return False

def splits_all(G):
    for v in G:
        N = set(G[v]); subs = list(subsets(N))
        for i, X in enumerate(subs):
            for Y in subs[i:]:
                if X == N and Y == N: continue
                yield v, X, Y, split(G, v, X, Y)

hits = {s: [] for s in ALL8}
sun, cod = g6(SUN), g6(COSUN_DOM)
# (a)
mid = IsoBank()
for v, X, Y, H in splits_all(sun):
    mid.add(H, (v, X, Y, face_condition(sun, v, X, Y)))
print("7-vertex graphs from one split of the 3-sun:", sum(1 for _ in mid.items()))
for H, (v0, X0, Y0, fc0) in mid.items():
    nb = box_perfect(7, edges(H)) if is_perfect(7, edges(H)) else None
    for v, X, Y, H2 in splits_all(H):
        t = bank.find(H2)
        if t: hits[t].append(("2 splits of 3-sun", to_g6(H), "step1 v=%d X=%s Y=%s cond=%s" % (v0, sorted(X0), sorted(Y0), fc0),
                              "step2 v=%d X=%s Y=%s cond=%s" % (v, sorted(X), sorted(Y), face_condition(H, v, X, Y)), "intermediate box-perfect=%s" % nb))
# (b)
for v, X, Y, H in splits_all(cod):
    t = bank.find(H)
    if t: hits[t].append(("1 split of F@d^w", "v=%d X=%s Y=%s cond=%s" % (v, sorted(X), sorted(Y), face_condition(cod, v, X, Y))))
# (d)
for strict in (True, False):
    for v, X, Y, H in all_unfoldings(sun, strict=strict):
        t = bank.find(H)
        if t: hits[t].append(("unfolding of 3-sun (%s)" % ("CGR" if strict else "relaxed"), "v=%d X=%s Y=%s" % (v, sorted(X), sorted(Y))))
for s in ALL8:
    kinds = {}
    for h in hits[s]: kinds.setdefault(h[0], []).append(h)
    print("=" * 60); print(s, {k: len(v) for k, v in kinds.items()})
    for k, L in kinds.items():
        good = [h for h in L if "cond=False" not in " ".join(h)]
        print("  ", k, ": %d realisations, %d with face condition at every step" % (len(L), len(good)))
        for h in (good or L)[:3]: print("      ", h[1:])
