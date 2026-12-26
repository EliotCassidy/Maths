# code/alln: weak unimodular covers in dimension <= 6, and all-N experiments

Everything is exact integer arithmetic, except `annt6` runs (floating point, proposals only). No file here imports another one.
Report: `subagents/alln_REPORT.md`.

| file | purpose | use |
|---|---|---|
| `covt.cpp` | PROVER for the finite statement behind Theorem D6 (IDP splits + projected-hyperplane move + cover rule) | `c++ -O3 -march=native -std=c++17 -DD=6 covt.cpp -o covt6; ./covt6 timelimit cert USEF threads` (USEF=1 with, 0 without the hyperplane move) |
| `chk.cpp` | CHECKER, shares no code with the prover | `c++ -O3 -std=c++17 -DD=6 chk.cpp -o chk6; ./chk6 cert part parts` (all parts must say ACCEPTED) |
| `covess.cpp` | finds which hyperplane uses are essential (IDP-only fixpoint, then one class at a time) | `./covess6 time /dev/null 2 threads` |
| `cov.cpp`, `covh.cpp` | first single-thread version; hash-table version meant for D = 7 (D = 7 was NOT run) | |
| `show.py` | prints a certificate summary | `show.py cert` |
| `mkfaces.py`, `wt.cpp` | numerical test of Theorem D6 on faces (dim 4-6) of the 144 hard pairs, with the controls C10P and M(K4) | `mkfaces.py seed per > f; ./wt points seed < f` |
| `k4test.py` | check of the <= 4 bases theorem (all row-type patterns) | `k4test.py` |
| `bal.py`, `balh.py`, `bdE.py`, `prop.py` | tests of Theorem BD (balanced decompositions; fails for C10P) and of unequal splits. `balh.py`, `prop.py` need `bal.py` one folder up and `f1.txt` = `logs/faces_input.txt` | `bal.py` |
| `nst.cpp`, `nst2.cpp`, `pns.cpp` | N = 7 search in unbounded dimension (depth-first; with the balanced move of Theorem BD; proof-number search). None of them closed N = 7 | `./nst N time moves maxcols verbose drop maxrows axiom` |
| `cert/` | certificates: `d2..d5.txt`, `d6.txt.gz` (gunzip first), `c4.txt` (IDP only, D=4), `c5nf.txt` (IDP only, D=5, incomplete on purpose) | |
| `logs/` | run logs | |

Certificate format: `C index mask treesize`, then one line per tree node:
`type W [g h1..hD | a0 a1..aD] nchildren (newpoints child)*`; type 0 = leaf (covered), 1 = IDP split, 2 = hyperplane. W and mask are
bit sets of cube points (point x = integer with bit j = coordinate j). The root is the last node; the order of the classes is the order of the proof.
