# Small integral slacks

[Theorems 65–66 and Corollary 67](../../subagents/seven_REPORT.md) are hand proofs. These are exact checks of the local arithmetic, examples and controls. Run here with Python 3.10+ and C++17, with assertions enabled.

```sh
set -e
w=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$w/sbo"
timeout 30 python3 -B check.py "$w/sbo" > "$w/results.txt"
timeout 5 diff -u results.txt "$w/results.txt"
```

[check.py](check.py) uses integer elimination, explicit binary spans and the repository's [exchange and strong-ordering verifier](../ngam/sbo.cpp). It reads [K₄](../peel2/k4.in) and [the nine-point base lists](../nine/small.txt). In the segment recurrence it checks all m,n from 1 to 16, all endpoint counts meeting the parity availability and positive deficit bounds, all new p counts from 0 to 16 and all new q counts compatible with the sign. These are arithmetic tests, even when the integers do not come from an actual polytope. The proof covers unrestricted integers.

The script enumerates all decompositions of the five-vertex switch example, verifies both KF-P certificates, computes the rank-slack test and checks why the negative controls do not enter. It does not claim an exhaustive search over SBO pairs or any counterexample. Compare with [results.txt](results.txt).
