# Exact checks for JY and JY-P

[Proof and scope](../../subagents/residual_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. Earlier SBO checks use a C++17 compiler with signed 128-bit arithmetic.

```sh
set -e
work=$(mktemp -d)
for t in example local
do
    timeout 20 python3 -B "$t.py" > "$work/$t"
    timeout 5 diff -u "$t.txt" "$work/$t"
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

All diffs should be empty. See [JR](../routing/README.md), [JT](../lanes/README.md) and [JV/JW](../crossing/README.md) for seed properties, tagged covers, the two negative controls and prior orientation tests.

- [example.py](example.py) builds the degree-28 target by summing explicit common bases. It recomputes caps using all tagged facets, checks direct-sum membership on the 81-bit rows, and verifies the lattice by gcd elimination and by two coprime determinants. The exact target and all basis masks are in [example.txt](example.txt). The bit order is three blocks of 15 (nine diagonals, four active gates, two incoming complements), then 15 D centre bits and 21 E centre bits, leaf first. The transportation search returns the lexicographically first feasible integer solution for each specified split. Active ranks are checked by integer elimination on 48 end and centre coordinates. The proof ruling out every real first-group split at the chosen literal is in §4 of the report.
- [local.py](local.py) checks the projected four-state margins and cap arithmetic for the parallel reduction, then verifies the four boundary patterns for the abstract example in §7. [Expected output](local.txt).
