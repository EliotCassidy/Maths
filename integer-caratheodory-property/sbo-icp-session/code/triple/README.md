# Exact checks for KE

[Statements, proofs and limitations](../../subagents/triple_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. Earlier SBO and cover checks use a C++17 compiler with signed 128-bit arithmetic.

```sh
set -e
work=$(mktemp -d)
for t in edge pins offset plane sweep
do
    timeout 120 python3 -B "$t.py" > "$work/ke$t"
    timeout 5 diff -u "$t.txt" "$work/ke$t"
done
for t in example slopes balanced
do
    timeout 60 python3 -B "../threshold/$t.py" > "$work/kd$t"
    timeout 5 diff -u "../threshold/$t.txt" "$work/kd$t"
done
for t in example local
do
    timeout 30 python3 -B "../residual/$t.py" > "$work/jy$t"
    timeout 5 diff -u "../residual/$t.txt" "$work/jy$t"
done
for t in example choices sections
do
    timeout 45 python3 -B "../barrier/$t.py" > "$work/new$t"
    timeout 5 diff -u "../barrier/$t.txt" "$work/new$t"
done
for t in literals example cuts
do
    timeout 45 python3 -B "../portsplit/$t.py" > "$work/$t"
    timeout 5 diff -u "../portsplit/$t.txt" "$work/$t"
done
for t in gates comparison adjacent
do
    timeout 60 python3 -B "../polygon/$t.py" > "$work/$t"
    timeout 5 diff -u "../polygon/$t.txt" "$work/$t"
done
(cd ../routing && timeout 880 sh run.sh) > "$work/stars"
timeout 5 diff -u ../routing/cover.txt "$work/stars"
timeout 20 python3 -B ../routing/verify.py > "$work/seeds"
timeout 5 diff -u ../routing/expected.txt "$work/seeds"
(cd ../lanes && timeout 850 sh run.sh) > "$work/tags"
timeout 5 diff -u ../lanes/cover.txt "$work/tags"
timeout 30 python3 -B ../lanes/connector.py > "$work/connector"
timeout 5 diff -u ../lanes/connector.txt "$work/connector"
for t in two three
do
    timeout 160 python3 -B "../crossing/$t.py" > "$work/$t"
    timeout 5 diff -u "../crossing/$t.txt" "$work/$t"
done
```

All diffs should be empty. See [JR](../routing/README.md) for seed checks, [JT](../lanes/README.md) for the tagged covers, earlier connector and both negative controls, [JV](../crossing/README.md) and [JZ](../polygon/README.md) for the earlier split tests.

[KC](../barrier/README.md), [KA and KB](../portsplit/README.md) and [JY](../residual/README.md) describe the earlier polygon, cut and split checks.

[KD](../threshold/README.md) covers the earlier first-contact and balanced examples.

- [edge.py](edge.py) constructs a four-gate target with three unsafe intervals, verifies the split and computes lattice indices on the augmented orientations and original common bases. [Target, weights and ranks](edge.txt).
- [pins.py](pins.py) verifies the degree-20 example and enumerates its integral split totals. [Target, weights and counts](pins.txt). Both gate programs order masks from the least significant bit starting at A. Each gate occupies fifteen bits, followed in the first example by the five complementary wire pairs.
- [sweep.py](sweep.py) calls the earlier exact orientation recursion with four omissions on two graphs. Counts include zero caps. [Output](sweep.txt).
- [offset.py](offset.py) checks a third four-gate target where the three first deviations cannot all vanish. [Margins, weighted test and certificate](offset.txt).
- [plane.py](plane.py) checks all four local boundary patterns and a seven-term certificate in the abstract model. [Output](plane.txt).
