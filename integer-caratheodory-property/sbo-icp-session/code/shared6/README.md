# Exact replay for four shared elements

**COMPUTER-ASSISTED.** This is the finite part of [Lemma 11.2 of the companion](../../../theory/shared6.tex). Read the [proof report](../../subagents/shared6_REPORT.md) for why all private ranks are covered. The output counts bases of tight equations in a quotient. They are unrelated to counts of common bases of a particular instance.

Run from this directory with Python 3.10+, C++17 with unsigned 128-bit masks and the GCC/Clang trailing-zero primitive, and GNU timeout. Leave assertions enabled.

```sh
set -e
timeout 960 sh run.sh > /tmp/shared6-replay.txt
timeout 5 diff -u results.txt /tmp/shared6-replay.txt
```

[run.sh](run.sh) prints the temporary directory to standard error. It keeps generated inputs, lists and binaries there for inspection. The [expected output](results.txt) has 171,983 positive bases across four runs with 2,166,012 directed bounded pivots. There are 3,159 nonunit bases and 3,889 compatible side assignments on these bases. The sufficient test succeeds at depth one for 3,860 assignments and at depth two for the other 29.

A [standalone Python calculation](../companion/README.md) checks the same four cases without importing these programs or reading their output.

## Independent checks

- [flags.py](flags.py) obtains the 68 labelled matroids by [basis enumeration and rank submodularity](../overlap/criterion.py). It propagates chains through nine decreasing levels, prunes by inclusion and compresses the forms modulo mass and five degrees. Symbols 0 to 3 are shared. Symbols 4 and 5 record the private counts. States are ordered by increasing integer mask. For size two the representative matching has class mask 5 on the left and 5 or 3 on the right. For size three the corresponding masks are 6 and 6 or 5.
- [rebuild.py](rebuild.py) recreates the rank functions via simplification. On at most four points a simple matroid is uniform or a triangle plus a coloop, since two distinct triangles on four simple points would force rank two. It works backwards through ten levels using every inclusion, checks equivalence modulo affine functions by all exchanges with symbol 0, checks the entire maximal chain lists, and writes full-coordinate forms. Matching the coordinate vectors verifies the compressed chart, whose unit columns are also checked.
- [enumerate.cpp](enumerate.cpp) generates positive bases in that chart by exact inverse updates. The list records only sets of column indices. Its starting pivot heuristic and its traversal need no completeness assumption.
- [check.cpp](check.cpp) uses the full matrices from the independent rebuild. It checks dimensions, distinctness, existence of a coordinate start, all signs, side compatibility and closure under every bounded entering pivot. Positivity is strict at the first nonzero coefficient in increasing exponent order. For nonunit determinants it tests every compatible assignment to sides and requires one release that succeeds against **every** possible blocking column, with at most two successive releases. A derivative of minus one gives a unit child immediately. For other negative derivatives in the second-depth test it rebuilds the child matrix and checks the determinant identity. No random inputs or floating-point solvers enter this proof.

All verifier forms have entries between 0 and 5. The fraction-free elimination checks exact division and bounds entries below 100 million before reuse, so even differences of products fit signed 64 bits. The scaled inverse is bounded entrywise below 10,000 in absolute value and checked by multiplication. Each derivative has absolute value at most 20 × 10,000 × 5. The producer uses dimension at most 14, input magnitudes at most 10 and scaled inverse magnitudes below 10,000, so its pivot products and ratio comparisons also fit. Both programs use 128-bit masks for fewer than 90 columns. Python uses arbitrary precision integers.

For the half-triangle witness and the separate negative controls, see the [overlap replay](../overlap/README.md) and [line replay](../line/README.md). To typeset the paper with Tectonic run

```sh
timeout 5 mkdir -p /tmp/six-proof
timeout 90 tectonic --outdir /tmp/six-proof ../../../theory/overlap.tex
```
