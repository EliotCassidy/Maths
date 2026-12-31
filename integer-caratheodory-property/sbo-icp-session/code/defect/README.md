# Exchange graphs at fixed integer demands

[Hand proof](../../subagents/defect_REPORT.md) · [Expected output](results.txt)

Run in this directory with Python 3.10+ and a C++17 compiler. Assertions must stay enabled.

```sh
set -eu
out=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$out/sbo"
timeout 150 python3 -B replay.py "$out/sbo" > "$out/defect"
timeout 5 diff -u results.txt "$out/defect"
```

[replay.py](replay.py) uses the controls and verifier wrapper from [seven](../seven/check.py). The [C++ verifier](../ngam/sbo.cpp) checks base exchange and the existence of strong orderings, testing all subsets of each candidate used. The Python calculation separately enumerates **all** strong orderings on co-occurring common rows. It compares connected components against the blocks cut out by every tight rank set, computed from the full base lists. Equality of partitions implies equality of the integer lattices by tree elimination. A single failure in the printed counts means one decomposition does not witness both partitions on its own. The theorem uses the union over the entire fibre.

- The first six-element family uses the three forbidden slot patterns. The replay covers all demands of degrees two through eight and separately checks uniqueness and strict rank inequalities at five specified degrees.
- The second six-element family uses the two complementary pairs in §4. The code checks the full table of barred edges and possible strong orderings, the component obstruction, and all multiplicity vectors at five degrees. The proofs cover every degree from two onwards.
- The nine-element pair comes from entry 7 (zero-based) of [small.txt](../nine/small.txt), relabelled as in [seven](../seven/check.py). The test covers every multiset of two or three of its 67 common bases. There are 1,314 and 12,027 distinct demands respectively. For 51 and 379 of them respectively no individual decomposition gives both component partitions. In every case the union gives both.
- The opposite-pair and C10P controls are repeated. The tests are supplementary and make no claim of an ICP counterexample.
