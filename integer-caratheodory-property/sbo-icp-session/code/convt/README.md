# convt: attempts to prove or break Conjecture T / LC_f
Report: `subagents/convt_REPORT.md`. Python needs numpy, scipy (only to propose); all decisions are in integers/Fractions.

| file | purpose |
|---|---|
| `f12.py` | **counterexample to T_f / LC_f** (n=12, r=6): self-contained check over all 2^12 subsets; two constructions of M1; lists all feasible pairs; Rule 1' base |
| `f12sum.py` | the same for F12 + (V8,V8), a pair of non-gammoids (n=20, r=10). Imports f12.py; writes v8.in |
| `f12sat.py` | the point lies in a saturated simplex |
| `r1check.py`, `instances/r14.json` | Rule 1' fails at n=14, r=7 for (transversal, partition into pairs); all subsets, integers |
| `nwin.py`, `ncert.py N depth out`, `ncheck.py N cert [nodec]` | proof search, certificate and independent checker for "Np integral => saturated simplex", N=4,5,6 (`instances/c4,c5,c6.json`); `nodec` = control without SBO |
| `nw2.py`, `mk4.py`->`nw4.py`, `cond7.py` | N=7 attempts (open) |
| `i5.py` | N=5 by graphs on 5 vertices (exhaustive) |
| `icheck.py file N samples seed` | numeric test of the N-statement; control `instances/k4c.in` |
| `sprime.py file` | Property S' at given points (exact at each level tried; lower levels sampled) |
| `hardS.py part parts` | S' at a blocked point of each of the 144 hard pairs, with non-gammoid test (needs PYTHONPATH=code/peel2) |
| `audit.py` | counts blocked points in the n = 14 and annealed samples |
| `w2.py step files` | number of pairs with g(u)+g(v) <= ceil(g(p)/m) (task 1a) |
| `sysx.py exact.py win.py cyc.py kappa.py pres.py` | shared tools for log-format lines "... \| n k1 B1.. k2 B2.. p x0 .." (bases as bit masks) |
| `annt3.cpp`, `annt5.cpp`, `annt6.cpp`, `cont*.sh` | annealers (floating point, propose only). Modes: 16 LC_f, 17 LC, 20 task 1a, 21 Rule 1', 24 Property S'. Always run with `</dev/null` when TRV is set |
| `kan3.cpp`, `kan4.cpp`, `sumk.cpp` | annealing of direct sums against Rule 1'/2* |
| `instances/`, `logs/` | inputs and logs |

Several scripts read inputs from the current folder: run them inside a copy of `code/convt` with the files of `instances/` next to them.
