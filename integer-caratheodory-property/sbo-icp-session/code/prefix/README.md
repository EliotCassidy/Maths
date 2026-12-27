# Adaptive coordinate obstruction

[Theorems JP, JP+ and JL](../../subagents/prefix_REPORT.md). Run from this directory with Python 3.10+ and a C++17 compiler. Assertions must be enabled. No external package or optimizer is used.

```sh
work=$(mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$work/sbo"
timeout 20 python3 -B check.py --bases > "$work/lists"
timeout 60 "$work/sbo" < "$work/lists" > "$work/sbo.log"
timeout 30 python3 -B check.py > "$work/check.log"
timeout 20 python3 -B replay.py > "$work/replay.log"
cat "$work/sbo.log" "$work/check.log" "$work/replay.log" > "$work/out"
diff -u expected.txt "$work/out"
```

The SBO lines cover the affine plane, the 16-symbol slot matroid T and the pair partition at d = 3. All must pass basis exchange and strong ordering on every unordered pair. For the larger matroids the report proves preservation under the construction. The all-d proof uses the plane test, the plane simplex index and the finite cut table on at most two attachments. No extrapolation of the d = 3 search is needed.

`check.py` uses the repository's integer matroid library. It enumerates slots, forms the first matroid by principal extensions, checks the second by spanning, and verifies the bounds and support at degree 736. `replay.py` uses no repository imports. It independently generates the 25-element common bases from the matching lift using augmenting paths and port allocations, checks explicit rows and verifies a unit determinant. Its scope is the interior example, not the general proof or the finite cut table.

A failed test here would invalidate a certificate. No test searches for an ICP counterexample.
