# Replay for non-gammoid cuts

[Proof](../../subagents/defects_REPORT.md) · [Recorded output](results.txt)

Use Python 3.10+, Bash, GNU timeout and C++17 with signed 128-bit integers. Run here with assertions enabled and a fresh absolute scratch directory. The generated inputs stay outside Git.

```sh
set -e
w=$(mktemp -d)
timeout 910 bash replay.sh "$w" > "$w/output"
timeout 5 diff -u results.txt "$w/output"
```

The optional arithmetic audit on the same inputs is

```sh
timeout 60 c++ -std=c++17 -O2 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all prove.cpp -o "$w/safe"
timeout 360 "$w/safe" 536 < "$w/rounded"
timeout 360 "$w/safe" 238 < "$w/paired"
```

- `audit.py` checks both systems of 153 bases, all cut ranks and product levels, the two P7 restrictions, uniqueness of the maximizing flats and the explicit degree-100 certificate. It compares the [permutation test](../pavingnode/check.py) and [C++ matching search](../ngam/sbo.cpp) on both matroids and both halves of each possible split. It also checks the count identities and the propagation of excess in (8) on a quarter-grid for all 16 labelled three-element matroids.
- `cells.py` generates the two lists from all subset ranks. The header records the cell ID, two maximizing flats, row count and vertex count. Row s,b encodes sign(s) times the sum on the low ten bits of abs(s) minus the sum on its high ten bits, with the sign applied to the entire difference, bounded above by b. The final line contains all binary solutions. Cyclic flats and cell counts are also printed to standard error.
- `prove.cpp` uses the [JA rational dictionary](../adaptive/cover.cpp) and the [recursive face method](../sync/prove.cpp) adapted to ten bits and signed rows. It reconstructs the solutions of every input, checks the specified number of cells, and uses no precomputed low-dimensional cover table. Every failure count must be zero. The first list certifies Theorem 61's local cells. The second directly certifies the different single-count slabs of Theorem 60.
- The script repeats the [paired checks](../transfer/README.md) with full output in the scratch directory and the [nine-point replay](../nine/point.py) for the controls.

These are finite checks for the ten-point pair and consistency tests for the algebra. Theorems 60–61 are hand proofs. The earlier finite classifications cited in the corollaries are separate dependencies and are not regenerated here.
