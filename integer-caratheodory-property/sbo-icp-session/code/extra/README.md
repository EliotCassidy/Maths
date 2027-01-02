# One extra base

For the [report](../../subagents/extra_REPORT.md). Run from this directory:

* `python3 -B extra.py | diff - extra.txt` takes a few seconds. It is exact and uses only the standard library and the [code on primes](../prime/README.md).

`follow` finds the facet, the height and a saturated simplex for a point and a vertex. `job` lets every point of height one enter and checks the predicted index. `deep` writes a demand with at most one extra base.
