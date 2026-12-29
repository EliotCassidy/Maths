# Replay for the paving-node and mixed-node theorems

[Proof and limitations](../../subagents/pavingnode_REPORT.md). From this directory use Python 3.10+ without optimization, a C++17 compiler with 128-bit integers, assertions enabled, Bash and GNU timeout. No third-party Python packages are needed.

```sh
set -e
w=$(mktemp -d)
timeout 6600 bash replay.sh "$w"
```

The script uses a sequential replay. The recorded run used four concurrent shards for the nine-point proof trees. The generator includes an older file with a renamed main function, which can produce a compiler warning about a missing return in an unused function. All lists, executables and proof streams stay outside Git.

## Proof dependencies

1. Rebuild the [eight-point lists](../../../matroids/eight/enumerate.cpp). Run [Theorem 12's search and independent integer checker](../onenode/README.md) on the connected types. A numerical proposal is accepted only when the integer tree passes.
2. Regenerate the [KF census](../nine/README.md) of 52,092 types for n = 9 and rank four. The completeness argument is in [KF §1](../../subagents/nine_REPORT.md). The script checks the number of input rows, selection count and each shard count. The checker verifies each retained matroid and the proof tree, with no shared search code.
3. In `filter.py` a triple extends to at most two nonbases because a large hyperplane has at most five points in the remaining case. Two extensions determine the five-point hyperplane. Remaining nonbases give four-point hyperplanes. The test seeks K,H with sizes 5 and 4 or 5 and intersection one, the core R and two further hyperplanes of [§6](../../subagents/pavingnode_REPORT.md#6-the-finite-part). It deliberately omits some necessary conditions. Every retained candidate is checked.
4. For Theorem 20, `check.py` rebuilds the mixed example and the 20 one-element minors. A deletion is complemented, so all minor lists have rank four. Run both tree programs on all these lists. Smaller coordinate faces use step 1.

| Case | Checked | Tree nodes in this run |
|---|---:|---:|
| 6, rank 3 | 14 | 20 |
| 7, rank 3 | 46 | 196 |
| 8, rank 3 | 153 | 1,967 |
| 8, rank 4 | 449 | 94,767 |
| 9, rank 4, shard 0 | 533 | 465,539 |
| shard 1 | 533 | 404,431 |
| shard 2 | 533 | 408,717 |
| shard 3 | 532 | 418,970 |
| 10, mixed example | 1 | 11,379 |
| its minors, counted with labels | 20 | 21,958 |

Tree sizes can depend on numerical choices. The checked counts are mandatory. The ten-point example uses its own tree because it has a mixed pair of rows with gap zero.

## Structural checks and controls

For a faster check of the structural claims alone, with a scratch directory as above, run

```sh
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$w/sbo"
timeout 60 python3 -B check.py "$w/sbo" "$w" > "$w/extra"
timeout 5 diff -u results.txt "$w/extra"
timeout 30 python3 -B ../nine/point.py
```

The Python and C++ programs check strong orderability independently on the example and on both halves of all eleven product levels. The Python program additionally checks every cut, rank connectivity, the four-circuit and four-cocircuit, the P7 minor and the paired reduction against a partition. The computation over 65,536 labelled six-point families fixes one square of the cube. It checks which top patterns occur for SBO and illustrates why equal row labels matter. A bounded mesh tests asymmetric height drops. The integer arguments in the report give the general proof.

The K₄ data come from [the opposite-pair control](../peel2/k4.in). The KF-P program checks the single-removal obstruction, its saturated representation and the C10P facet. The latter violates a necessary projection property.
