# Two-component descent

[Theorem 68, Corollary 69 and Proposition 70](../../subagents/descent_REPORT.md) are hand proofs. This directory verifies examples and tests the plane arithmetic. From here use Python 3.10+ without optimization and a C++17 compiler.

```sh
set -e
w=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$w/sbo"
timeout 90 python3 -B verify.py "$w/sbo" > "$w/results.txt"
timeout 5 diff -u results.txt "$w/results.txt"
```

[verify.py](verify.py) uses integers and rational arithmetic. It imports the rank routines, controls and verifier wrapper from [seven/check.py](../seven/check.py). The [C++ verifier](../ngam/sbo.cpp) checks base exchange and seeks a strong ordering on every unordered base pair by backtracking, testing both directions on every subset. The input for G is the last named pair in [marked/seeds.json](../marked/seeds.json). Both families are reconstructed. The script checks the scaled rank inequalities on all proper nonempty sets, the slack kernel, absence of a common zero and a ten-column certificate. It also checks the deletion minors, row incidences and decompositions in the merger example.

For the plane calculation, set u = p/d and v = q/d for 1 ≤ d ≤ 12, −2d ≤ p ≤ 4d and 1 ≤ q ≤ 5d. Keep t ≥ 2 and s ≤ 1/2. Test all seven possible patterns of nonempty intersections with no empty row or column. Cases are counted by parameter tuple, including unreduced fractions. These are arithmetic checks of identities and inequalities, even for parameters that may not be realized by a polytope. The proof does not depend on these bounds.

Compare with [results.txt](results.txt). The negative controls are K₄ and C10P. No counterexample is claimed.
