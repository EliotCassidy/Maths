"""(a) Sanity check of the Odd Cycle Face Lemma: box-perfect graphs (census, n<=8 all, n=9 sample) have no clean odd
clique cycle.  (b) Which minimal obstructions (file of g6) have a clean odd clique cycle."""
import sys, random
from pathlib import Path
from k4f_lib import *
from k4f_clean import clean_cycles
DATA = str(Path(__file__).resolve().parents[1] / "data")
mode = sys.argv[1]
if mode == "lemma":
    tot = 0; bad = 0
    for n in range(3, 10):
        good = open("%s/k4f_good_%d.txt" % (DATA, n)).read().split()
        good = [s for s in good if is_connected(*g6_decode(s))]
        if n == 9: random.seed(0); good = random.sample(good, 3000)
        for s in good:
            nn, adj = g6_decode(s)
            M, Q = clique_matrix(nn, adj)
            if is_TU_small(M): continue      # no odd cycle at all
            tot += 1
            if clean_cycles(nn, adj): bad += 1; print("LEMMA VIOLATION", s, flush=True)
        print("n<=%d non-TU box-perfect graphs checked: %d, with clean odd cycle: %d" % (n, tot, bad), flush=True)
else:
    for line in open(mode):
        if not line.strip(): continue
        s = line.split()[0]; n, adj = g6_decode(s)
        r = clean_cycles(n, adj)
        print(s, "CLEAN" if r else "NO-CLEAN-CYCLE", r[0] if r else "", flush=True)
