# Exact checks for three exceptional elements

[Hand proof](../../subagents/threefree_REPORT.md) · [Expected output](results.txt) · [Earlier reduction](../uniformtail/README.md)

Run here with Python 3.10 or later and a C++17 compiler. Leave assertions enabled.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$d/sbo"
timeout 60 python3 -B replay.py "$d/sbo" > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

[replay.py](replay.py) supplements the argument. Its inequalities use integer variables without search cutoffs. The proof does not depend on these checks.

* Each implication is tested by adjoining the integer negation of its conclusion. The checker uses nonnegative combinations of inequalities and rounds by dividing the variable coefficients by their positive gcd and flooring the constant. It succeeds only upon deriving a negative constant required to be nonnegative. Failure to derive a contradiction stops the replay. This suffices for the stated implications without requiring a complete integer feasibility algorithm.
* The 70 charge and rounding checks include upper and lower bounds on negative charges before enumeration, the slack inequalities for the three roundings, and the witnesses to infeasible subtractions. The 552 group and interpolation checks use all 24 choices of alternatives in (5) and (6) for each value of the parameter. They test (7) and the coordinatewise interval tests for redistributing the double partitions. The script compares coefficients in the partition identities separately.
* Three explicit decompositions have the exceptional residues and zero-copy maxima in the reduction. Masks use the first h bits for H, the next h bits for J and the last three bits for x, y, t in that order. The first two support lists use the first mask twice. The last example is cyclic. The replay verifies both cap tests, demand, zero bases, maximum multiplicity by slack and homogeneous independence by integer elimination. [Section 6 of the proof](../../subagents/threefree_REPORT.md#6-checks-scope-and-dependencies) gives the strong ordering for every pair of bases.
* The [shared routines](../seven/check.py) and [C++ verifier](../ngam/sbo.cpp) rerun the opposite-pair and C10P controls. Only the former uses the C++ verifier.
