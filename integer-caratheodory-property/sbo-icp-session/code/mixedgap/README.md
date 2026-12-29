# Theorem 21 replay

[Proof](../../subagents/mixedgap_REPORT.md) and [recorded standard output](results.txt). Run from this directory with Python 3.10+ and C++17 with 128-bit integers. Keep assertions enabled. Use a fresh scratch directory.

```sh
w=$(mktemp -d)
timeout 1200 bash replay.sh "$w" > "$w/results"
timeout 5 diff -u results.txt "$w/results"
```

**Required finite part.** The script regenerates the connected SBO types with the [eight-element enumerator](../../../matroids/eight/enumerate.cpp). For each size and rank it streams proof trees from [search.cpp](../onenode/search.cpp) to the independent [check.cpp](../onenode/check.cpp) and checks the accepted type count. See [the tree format and arithmetic](../onenode/README.md). These are the only computer-assisted cases in the proof. Progress counts on standard error also include types outside the connected lists.

**Local checks.** Run `timeout 30 python3 -B check.py` separately. It checks translated cube labels, the vertex cover estimate for distances through four, the integer budgets and selected finite instances of the affine inequalities. It builds the balanced-choice IDP obstruction for b = 4,6,8, tests the four special row incidences for b = 4,6,8,10, and checks all 49 possible extra edge graphs and the distinct prime violations at b = 4. In the cube check the two bottom colors are 0 and 1. A third color is 2. A new violation at a translated diagonal is L. The two translated singles are tested against S,T by their count changes. Any allowed singles sharing a new color suffice for this test since comparisons only with the bottom colors are needed. The balanced examples fail pair IDP and hence are excluded from SBO. The finite checks supplement the general arguments in the report.

**Regression checks.** The last commands run the earlier [paving checks](../pavingnode/README.md), including two SBO tests on the ten-element mixed example, [paired examples](../nodecube/README.md), the M(K₄) control and [KF-P and C10P checks](../nine/point.py). Scratch files include the generated lists, executables and certificates. No nine-element census or external solver is needed.
