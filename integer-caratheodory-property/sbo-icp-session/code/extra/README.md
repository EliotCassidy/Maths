# One extra base

For the [report](../../subagents/extra_REPORT.md). Run from this directory:

* `python3 -B extra.py | diff - extra.txt` takes a few seconds. It is exact and uses only the standard library and the [code on primes](../prime/README.md).

`follow` finds the facet, the height and a saturated simplex for a point and a vertex. `job` lets every point of height one enter and checks the predicted index. `deep` writes a demand with at most one extra base.

For the [report on the slab](../../subagents/slab_REPORT.md):

* `python3 -B slab.py | diff - slab.txt` is exact and takes about ten seconds.
* `cases.cpp` counts the cases. Compile with `g++ -O3 -std=c++17 -DD=7 cases.cpp`. The output is in `cases5.txt`, `cases6.txt` and `cases7.txt`, apart from times. Dimension seven takes about five minutes.
* `slab.cpp` is a prover that is **too weak**. Compile with `-pthread -DD=5` and run `./slab 4 30 3 1000 0 1`, or with `-DD=6` and `./slab 4 60 2 300 0 1`.
* `rule.cpp` and `canon.cpp` sample the rules, with arguments file, rank, seconds, seed and largest number of bases. Runs: `../prime/sbo5.txt 5 45 1 22`, `../prime/sbo6.txt 6 45 2 18`, `../prime/transversal5.txt 5 45 3 24`, `../prime/c10p.txt 5 5 4 24`, with 40 seconds for `canon.cpp`.
