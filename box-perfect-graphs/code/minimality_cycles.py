import time, sys
from boxperfect import minimally_non_box_perfect
from mntu import build_extension, is_perfect
from constructions import construct_cycle_II
for m in map(int, sys.argv[1:]):
    t = time.time(); A, R, H = construct_cycle_II(m); M, nG, EG = build_extension(A, R, H)
    print("C%d chord+3 ears" % m, "|V(G)|=%d" % nG, "perfect:", is_perfect(nG, EG), "->", minimally_non_box_perfect(nG, EG), "[%.0fs]" % (time.time() - t), flush=True)
