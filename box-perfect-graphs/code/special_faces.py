"""Task 1b: ALL non-equimodular faces of STAB(G) for the special graphs (and, for comparison,
the other 5 minimal 8-vertex obstructions).  For a minimal obstruction every bad face has no
x_v = 0 equality (otherwise it would be a bad face of STAB(G-v)); this is re-checked."""
import sys, itertools, numpy as np, networkx as nx
from special_lib import *

def orbit_key(face_vertices, st, auts):
    keys = []
    for a in auts:
        img = sorted(tuple(sorted(a[v] for v in st.S[i])) for i in face_vertices)
        keys.append(tuple(img))
    return min(keys)

def analyse(s, verbose=True):
    G = g6(s); st = Stab(G); auts = automorphisms(G)
    allbad = st.bad_faces(zero_free_only=False)
    bad = [f for f in allbad if not f["zero"]]
    print("=" * 70)
    print(s, "n=%d e=%d  #faces=%d  #maximal cliques=%d  |Aut|=%d" % (st.n, G.number_of_edges(), len(st.faces()), len(st.cliques), len(auts)))
    print("maximal cliques:", st.cliques)
    print("#bad faces: %d (with x_v=0 equalities: %d)" % (len(bad), len(allbad) - len(bad)))
    orbits = {}
    for f in bad:
        orbits.setdefault(orbit_key(f["vertices"], st, auts), []).append(f)
    print("#orbits of bad faces under Aut(G):", len(orbits))
    for k, (key, fs) in enumerate(orbits.items()):
        f = fs[0]; d = describe_face(st, f)
        print("-- orbit %d: size %d; dim %d, rank %d, #tight cliques %d, max-minor |values| %s" % (k, len(fs), f["dim"], f["rank"], len(f["tight"]), f["minors"]))
        print("   tight cliques:", d["cliques"])
        print("   stable sets (face vertices):", d["stable_sets"])
        print("   column sums of tight-clique matrix:", d["colsum"])
        M = st.Cm[f["tight"]]
        print("   tight-clique matrix (rows=cliques, cols=vertices 0..%d):" % (st.n - 1))
        for r in M: print("      ", "".join(map(str, r)))
        dec = mntu_decompositions(st, f)
        if dec:
            summ = {}
            for R, C, types in dec:
                key2 = tuple(sorted(types.values()))
                summ.setdefault(key2, []).append((R, C, types))
            for key2, L in summ.items():
                R, C, types = L[0]
                print("   mnTU block decomposition: %d ways with rest-column types %s; e.g. rows %s cols %s rest %s"
                      % (len(L), key2, [st.cliques[i] for i in R], C, types))
                A = st.Cm[R][:, C]
                print("      A =", ["".join(map(str, r)) for r in A], "det", det_int(A))
        else:
            print("   no full-size (rank x rank) mnTU column block in any tight-clique row basis")
    return st, bad, orbits

if __name__ == "__main__":
    names = sys.argv[1:] or SPECIAL
    for s in names:
        analyse(s)
