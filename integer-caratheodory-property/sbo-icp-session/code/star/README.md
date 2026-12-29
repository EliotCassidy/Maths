# Replay for Theorem 30

[Proof](../../subagents/star_REPORT.md) and [recorded output](results.txt). Use Python 3.10+ with assertions, C++17 with 128-bit integers, Bash and GNU timeout. Run from this directory with a fresh scratch directory.

```sh
set -e
w=$(mktemp -d)
timeout 4800 bash replay.sh "$w" > "$w/output30"
timeout 5 diff -u results.txt "$w/output30"
```

The script includes the [Theorems 23–24 replay](../clusters/README.md) for all sizes through eight, rank three on nine points, the negative controls and the rank-four census. To reuse an already verified scratch directory from that replay, run the following additional steps.

```sh
timeout 30 python3 -B filter.py < "$w/all94" > "$w/star94"
timeout 5 wc -l "$w/star94"
timeout 1500 bash ../onenode/run.sh "$w" 9 4 "$w/star94" 0 1
timeout 90 python3 -B audit.py "$w/sbo"
```

* The [filter](filter.py) reconstructs the star in either orientation, as justified in §6, and checks all gaps involving ordinary rows. Both the selected and the checked type counts must be 1,610. Numerical proposals can change proof-tree sizes across builds. The [independent checker](../onenode/README.md) uses exact integer arithmetic and checks SBO.
* The [local audit](audit.py) checks the height bounds through rank and corank 30 and the two-pair calculation on four positions. The proof covers all sizes analytically from ten onwards.
* For the ten-point example the Python permutation test and separate C++ backtracking test check SBO on every pair of distinct bases. Both also test every candidate half at an interior product level. A failed half needs just one obstructing pair. The C++ program verifies basis exchange. The remaining checks use exact counts, ranks and exchange differences on the special facets.
