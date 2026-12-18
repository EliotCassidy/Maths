import itertools, time, sys
from boxperfect import box_perfect, minimally_non_box_perfect
from mntu import build_extension, column_graph, is_perfect
from constructions import construct_cycle, construct_cycle_II, construct_heavy, construct_wm1
from families import F2, F3
sun = {(0,1),(1,2),(0,2),(0,3),(1,3),(1,4),(2,4),(0,5),(2,5)}
co = set(itertools.combinations(range(6), 2)) - sun
print("co-3-sun + dominating vertex:", box_perfect(7, co | {(v, 6) for v in range(6)}))
cases = []
for m in (5, 7):
    A, R, H = construct_cycle(m) if m == 5 else construct_cycle_II(m); cases.append(("C%d (r=3)" % m, A, R, H))
for name, A in (("F2(3)", F2(3)), ("F3(2)", F3(2)), ("F2(5)", F2(5)), ("F3(3)", F3(3))):
    w = max(map(sum, A)); R, H = construct_heavy(A) if w == len(A) else construct_wm1(A); cases.append((name, A, R, H))
for name, A, R, H in cases:
    t = time.time(); M, nG, EG = build_extension(A, R, H)
    print(name, "|V(G)|=%d" % nG, "perfect:", is_perfect(nG, EG), "->", minimally_non_box_perfect(nG, EG), "[%.0fs]" % (time.time() - t), flush=True)
