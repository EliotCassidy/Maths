# Exact replay for intact replacements

[Proof and scope](../../subagents/intact_REPORT.md) · [Expected output](results.txt)

Use Python 3.10+ without optimization. The finite proof uses the standard library only. The previous controls use C++17.

```sh
set -e
w=$(timeout 5 mktemp -d)
timeout 180 python3 -B check.py > "$w/results.txt"
timeout 120 python3 -B period.py >> "$w/results.txt"
timeout 5 diff -u results.txt "$w/results.txt"
(
  cd ../line
  timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$w/sbo"
  timeout 90 python3 -B replay.py "$w/sbo" > "$w/controls.txt"
  timeout 5 diff -u results.txt "$w/controls.txt"
)
```

[check.py](check.py) labels partition **sums**, counting them once per group. It enumerates returns rather than fixing coordinates or a period bound. Prefix counts give the number of recursion calls at each depth. Closed lists are the remaining labelled candidates before the last filters. Selection masks use bits 1, 2 and 4.

- The formal vectors retain all realizations under a linear map. The code only prunes on necessary conditions. In particular it allows new labels without requiring their existence in a particular polytope.
- Every rejection by `triple` uses nonnegative coefficients and checks the vector sum after clearing denominators. A successful search suffices. Failure to find a representation leaves the candidate in the calculation.
- For the six five-step lists `lattice_test` checks the parity exclusions and explicitly verifies seven convex witnesses per list. The seven witnesses cover every possible nonzero vector in the kernel of reduction modulo two of the lattice inclusion.
- The four-step lists are rejected by exact elimination of strict inequalities, applied to all displayed options at the first state.

[period.py](period.py) runs the separate eleven-selection test. Stage zero counts words eliminated by the formal construction or independence. Subsequent stages count the first state at which the joint inequalities are infeasible. This script uses the same transition and elimination routines as the main search.

[The control replay](../line/README.md) includes K₄, C10P, a merger and the strong ordering checks on pair G. No new matroid pair is asserted.
