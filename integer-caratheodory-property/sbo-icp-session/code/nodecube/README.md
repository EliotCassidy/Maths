# Replay for Theorems 15 and 16

See the [report](../../subagents/nodecube_REPORT.md). Run from this directory. Use Python 3.10+ and C++17 with 128-bit integers and assertions enabled.

## Finite part of Theorem 16

```sh
set -e
w=$(mktemp -d)
timeout 500 bash replay.sh "$w"
```

The script generates the loopless SBO types via [single-element extensions](../../../matroids/eight/enumerate.cpp). Every prefix beginning with a basis is a rank-preserving restriction, hence loopless and SBO. The census argument is in [KF §1](../../subagents/nine_REPORT.md). The filter keeps precisely the families in which distinct missing r-sets meet in at most r−2 points. All retained types are connected at these sizes. The script runs the [one-node search and independent proof checker](../onenode/README.md) on every retained row and compares the number checked to the input length. The generator and checker use different strong-ordering checks. The case-tree search may use floating point. Its output must pass the integer checker.

| n | rank | loopless input | sparse paving checked | proof nodes here |
|---|---|---|---|---|
| 6 | 3 | 24 | 5 | 11 |
| 7 | 3 | 64 | 10 | 142 |
| 8 | 4 | 543 | 123 | 54,497 |

The last column can depend on numerical choices. The script prints the first, second and fourth columns. Expected rows are `6 3 5`, `7 3 10`, `8 4 123`. The finite statement is the absence of the bad combinations of §1 of Theorem 12 for these types. No rank-four nine-point search is needed.

## Extra checks

```sh
timeout 30 python3 -B check.py > "$w/results"
timeout 5 diff -u results.txt "$w/results"
timeout 20 python3 -B ../nine/point.py
```

The checks below are separate from the proof for arbitrary sizes.

- Both parity choices give the non-SBO K₄ control. Enumerate the 256 binary patterns on the cube, the three-flip count vectors in §4 and the common neighbors of a diagonal in ranks four through eight in §5.
- For P7 use all ordered pairs of traces missing a given line, including equal traces. Search directly for the partition in §6, test the base inclusions, strong orderability and all excesses. The gammoid construction is proved by R3.
- Exercise the planar proof on an integer mesh with s in units of 6, b from 3 to 9, positive integral deficits summing to at most 6 and all allowed thresholds on the mesh of step 1/b. The 1,269,793 checks include zero weights, where an active axis stands for dropping that variable. This finite mesh is a regression test.
- Build a padded twelve-element example by actual basis extensions, starting with a parallel pair, a loop and a coloop. Test every subset against the formula, connectivity and strict density, then check the recovered minor.
- Recheck [R14](../convt/instances/r14.json) from transversal bases and all rank inequalities. The existing KF-P program checks the degree-24 obstruction and saturated representation, K₄ and the C10P facet. Neither the R14 nor the KF-P obstruction refutes WUC.
