# Theorem 22 replay

[Proof](../../subagents/nested_REPORT.md) and [recorded output](results.txt). Run from this directory. Use Python 3.10+ and C++17 with assertions enabled, Bash and GNU timeout.

```sh
set -e
w=$(mktemp -d)
(cd ../mixedgap && timeout 1200 bash replay.sh "$w" > "$w/prior")
timeout 5 diff -u ../mixedgap/results.txt "$w/prior"
timeout 60 python3 -B audit.py "$w/sbo" > "$w/nested"
timeout 5 diff -u results.txt "$w/nested"
```

The [Theorem 21 replay](../mixedgap/README.md) includes the required finite cases through eight elements, both negative controls and compilation of the C++ strong-ordering verifier. To check only the example and local identities, compile it with `timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$w/sbo"` instead of running the first replay.

The Python program reconstructs the ten-point matroid from the rows in §6. It verifies connectivity, the minor, the facet dimensions by exchange differences and all levels of nontrivial cuts. It checks every base pair by the Python permutation test in [pavingnode](../pavingnode/check.py) and independently by the [C++ backtracking test](../ngam/sbo.cpp). For every candidate split it checks both halves with both algorithms. A negative answer to strong orderability only needs one failed pair. The C++ check also tests ordinary basis exchange.

The finite arithmetic checks exercise the height budgets through rank 30, the common row choice on three through nine switches, and the two-deficit polygon on a bounded integer grid. The general statements are proved in §§2–5. No finite sweep replaces those arguments.
