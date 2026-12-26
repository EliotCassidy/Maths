# Three crossing blocks

See [oct_REPORT.md](../../subagents/oct_REPORT.md). Run from this directory with assertions enabled.

`timeout 15 python3 -B state.py` uses only the standard library. It checks exchange and SBO for AG(2,3), exhausts saturated state distributions at the specified point on each side and verifies a global saturated simplex.

## Theorem O and Corollary O2

`local.py` and `cases.py` use the standard library. The demand checker uses Python 3, z3-solver and optionally cvc5. The recorded run used z3-solver 5.5.0.0 and cvc5 1.5.0. Use a separate environment for these packages.

```sh
timeout 30 python3 -B local.py
timeout 15 python3 -B cases.py
timeout 600 python3 -B demands.py
```

The first command checks the small-core classification and the count grid. The second reconstructs MS-AG 4, 5 and 10 and compares their dimensions and counts with the archive. The third must return UNSAT for all six jobs. To repeat the second-engine check as well, run each job in a fresh process.

```sh
for job in left right 00 02 20 22
do
    OCT_CVC5=1 timeout 600 python3 -B demands.py "$job" || exit 1
done
```

The case names denote which side contains the selected element when only one side has several critical triples, or the two intersection types when both do. Solver versions and model order can change the number of rounds. A timeout gives no result. Both engines consume the same encoding. Neither searches over a bounded range of denominators.
