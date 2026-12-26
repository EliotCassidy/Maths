# code/peel: scripts for subagents/peel_REPORT.md

Python needs numpy and scipy; `cegar.py`, `cegar7.py` also z3. Compile C++ with `c++ -O3 -std=c++17`. Logs are in `out/`.

| file | purpose |
|---|---|
| `refute.py [nongammoid or gammoid] [--full]` | main exact check of the counterexample to Conjecture Peel (n = 15); `--full` tests Rule 2 directly in the sum |
| `glue.py` | the same with one or two elements swapped (no common separator); Rule 2* at these points; controls |
| `free_product.py 0`, `1`, `check`; `sbochk.cpp` | connected version. `free_product.py 0` prints a matroid for `sbochk 0 1` (exhaustive strict SBO test) |
| `single9.py` | n = 9, r = 4 connected pair without a single removable base |
| `rule2g.py` | exhaustive search for the general two-base rule (Rule 2*) at one point |
| `cegar.py`, `cegar7.py`, `pt.py` | z3 proof over all relatively interior points for the nine 7-element pairs; exact pointwise rules |
| `grid.cpp`, `grid_control.py` | Rules 1' and 2* in direct sums of many components; inputs `out/grid_seed*.in.gz` |
| `crit.py` | random test of Theorem C1 and Proposition C3 |
| `gam.py`, `gam_check.py` | Mason's criterion (strict gammoid, transversal), applied to the quoted matroids |
| `anneal.cpp` | search program (floating point, proposes instances only) |
| `pairs1267.txt`, `check_pairs.py FILE part` | hard pairs given to `../ag23/peel.cpp` (node cap 3000000; results in `out/peel_pairs1267.txt`), and their strict SBO and connectivity test; needs a compiled `sbochk` in the current folder |
