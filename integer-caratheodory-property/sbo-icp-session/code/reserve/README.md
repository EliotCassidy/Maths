# Reserving one layer

[Hand proof](../../subagents/reserve_REPORT.md) · [Expected output](results.txt)

Use Python 3.10+ without optimization and a C++17 compiler. Run here.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$d/sbo"
timeout 180 python3 -B replay.py "$d/sbo" > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

[The replay](replay.py) is supplementary. The all-degree result does not rely on these finite ranges.

* Enumerate the interior integer sums on boxes with three side lengths between one and eight. Record the parity classes attained on each slice.
* Use degree increments from zero through two in sorted order, two exceptional rows in the signed unit cube, and sum slopes zero and one. For each independent triple, compute the strongest possible integer affine bounds in the degree variable that hold on the entire parallelepiped, separately for each exceptional coordinate. For a slope the tight intercept is the minimum over the eight corners. Slopes outside the tested interval cannot improve the bound, since all nonvertical ratios have absolute value at most four and the slice degree is between the degree endpoints. Upper bounds follow by negation. Enumerate the integer points of these enlarged slices and check the necessary condition of Lemma 3 on every missing class.
* Eliminate the second allocation in two scaled boxes with coordinates from zero to six and all integer aggregate totals. Enumerate vertices by fixing two bounds, retaining repeats. Check the rounding identities and independence modulo two whenever neither allocation is divisible by three.
* Check the corrections from pairing zero columns for multiplicities and insertions from zero to nineteen, including a change in the identity of the zero column.
* Reconstruct pair G from the two lists of rank inequalities in [seeds.json](../marked/seeds.json). The [C++ verifier](../ngam/sbo.cpp) checks base exchange and seeks a strong ordering for every unordered pair of bases, testing all subsets in both directions. The integer tests check every proper nonempty rank inequality for strictness, the full face dimension, the low rows, the zero bases and explicit independent decompositions. Degree 26 uses Theorem 1 and degree 33 uses Theorem 4. Element indices start at zero and the printed supports use decimal bit masks.
* [The shared routines](../seven/check.py) provide integer rank, the verifier wrapper and the opposite-pair and C10P controls. No numerical feasibility decisions are used.
