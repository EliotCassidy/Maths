"""Dual (vertex-side) types of all bad faces of the 11 minimal obstructions on <= 8 vertices."""
import numpy as np
from special_lib import *
ALL8 = [l.split()[0][7:] for l in open("../data/census_8.txt") if l.startswith("graph6")]
types = {}
for s in [SUN, COSUN_DOM] + ALL8:
    st = Stab(g6(s)); bad = st.bad_faces()
    print("%-8s #bad faces %d" % (s, len(bad)))
    for f in bad:
        P, mult, can = face_type(st, f)
        D = (P[1:] - P[0])
        print("   dim %d rank %d #vertices %d minors %s  type(mod compl.) %s" % (f["dim"], f["rank"], len(f["vertices"]), f["minors"], ["".join(map(str, t)) for t in can]))
        print("      stable sets:", [st.S[i] for i in f["vertices"]], " multiplicities:", {"".join(map(str, k)): v for k, v in mult.items()})
        types.setdefault(can, []).append(s)
print("\ndistinct bad-face types:")
for t, L in types.items(): print(["".join(map(str, x)) for x in t], "occurs in", sorted(set(L)))
