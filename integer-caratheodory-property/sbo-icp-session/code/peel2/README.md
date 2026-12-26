# code/peel2: scripts for subagents/peel2_REPORT.md

Python needs numpy, scipy, z3. Compile: `c++ -O3 -std=c++17 -o peelp peelp.cpp`, `c++ -O3 -march=native -std=c++17 -o annt annt.cpp`, `c++ -O3 -std=c++17 -shared -fPIC -o mvlib.so mvlib.cpp`.
Run everything from this folder. `refute.py`, `gam.py`, `pt.py` are in `../peel`, `sbo_strict.py` in `..` (`PYTHONPATH=..:../peel`). Pair files: one pair per line, `n k1 B1.. k2 B2..` (bit masks).

| file | purpose |
|---|---|
| `peelp.cpp` | `../ag23/peel.cpp` with a node cap per stratum and division of strata: `peelp CAP part parts < pair` |
| `allf.py FILE part parts`, `allp.py FILE part parts` | second program: rule LC_f on all faces at once (implies kappa <= 2 and WUC); `allp.py` splits one pair by f |
| `lev.py`, `levf.py`, `sing.py` | rule at level m for relatively interior p: single or odd pair; the same with f(v)=1; singles only |
| `tee.py FILE part parts [f]` | Property T (and T_f), relatively interior p |
| `allt.py FILE part parts` | T and T_f on all faces |
| `levsum.py` | rule at level m in a direct sum, given by its parts |
| `sumpt.py`, `sumver.py` | windows and odd points at P7 + T8; check of the two-base rule there over all subsets |
| `tpoint.py part parts` | second evaluation of T at the blocked points (needs `sg_*.txt` = output of `sing.py` on `../peel/pairs1267.txt`) |
| `critcount.py` | tests of Theorem N and Corollary I4 |
| `rnd.py` | integral w near p/m (hypothesis of Proposition E) |
| `n6lc.py 6 part parts` | all rank-3 pairs on 6 elements |
| `annt.cpp`, `runhard.sh` | joint annealing: mode 12 even split (env TT = share), mode 13 odd triples at level m |
| `mvlib.cpp`, `fan.py` | walk from the failing side; `tann.py`, `kann.py`, `star.py`, `half.py`, `kmax.py`: other searches |
| `nong.py`, `gk.py` | non-gammoid certificates, Mason's criterion for the two pairs |
| `nine.py`, `one.py` | the nine P7-type pairs; one matroid against the uniform matroid |
| `u87.txt`, `u990.txt` | the two pairs settled here (lines 87 and 990 of `pairs1267.txt`) |
| `allfaces_input.txt` | the 168 pairs given to `allf.py` (9 AG, 144 hard, 15 C9; log `out/allfaces_other.txt`) |
| `hard144.txt` | the pairs in which one base does not always suffice at level m, with a start point |

Logs in `out/`: `task1_*` (both programs), `allfaces_other.txt`, `T_*`, `singles_1267`, `anneal_LC_144`, `fan`, `half`, `kann`, `kmax`, `tann`, `n6_all_pairs`, `tpoint`.
