# Exact checks for JZ

[Proofs and scope](../../subagents/polygon_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. The earlier seed and cover checks use C++17 with signed 128-bit arithmetic.

```sh
set -e
work=$(mktemp -d)
for t in gates comparison adjacent
do
    timeout 60 python3 -B "$t.py" > "$work/$t"
    timeout 5 diff -u "$t.txt" "$work/$t"
done
for t in example local
do
    timeout 20 python3 -B "../residual/$t.py" > "$work/$t"
    timeout 5 diff -u "../residual/$t.txt" "$work/$t"
done
(cd ../routing && timeout 880 sh run.sh) > "$work/stars"
timeout 5 diff -u ../routing/cover.txt "$work/stars"
timeout 20 python3 -B ../routing/verify.py > "$work/seeds"
timeout 5 diff -u ../routing/expected.txt "$work/seeds"
(cd ../lanes && timeout 850 sh run.sh) > "$work/tags"
timeout 5 diff -u ../lanes/cover.txt "$work/tags"
for t in two three
do
    timeout 160 python3 -B "../crossing/$t.py" > "$work/$t"
    timeout 5 diff -u "../crossing/$t.txt" "$work/$t"
done
```

All diffs should be empty. See [JR](../routing/README.md) for seed checks, [JT](../lanes/README.md) for the tagged covers and both negative controls, [JV/JW](../crossing/README.md) for the smaller orientation tests and [JY](../residual/README.md) for the two earlier examples.

- [gates.py](gates.py) rebuilds the 198 local columns and 97 facets. It constructs and checks the 65-bit bases of the new degree-24 example against both direct sums, recomputes the caps with rational arithmetic and uses gcd elimination on the support. Active ranks on the polygon use integer elimination in 32 variables. [Target, weights and ranks](gates.txt).
- [comparison.py](comparison.py) imports the JY degree-28 checker and also uses its abstract degree-42 data from the report. It checks boxes, balances and losses at an alternative literal. [Comparison totals](comparison.txt).
- [adjacent.py](adjacent.py) enumerates margins and cap triples on a doubled triangle in the range of §6. The two edges per link have selections measured at A,B,C on AB,BC,CA respectively. Equal link sums are exactly the node balances. For each case the script checks a feasible split and full active rank with at most one first-group equation at C. The finite sweep tests the split step only. [Counts](adjacent.txt).
