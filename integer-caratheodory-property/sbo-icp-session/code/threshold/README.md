# Exact checks for KD

[Statements, proofs and limitations](../../subagents/threshold_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. Earlier SBO and cover checks use a C++17 compiler with signed 128-bit arithmetic.

```sh
set -e
work=$(mktemp -d)
for t in example slopes balanced
do
    timeout 60 python3 -B "$t.py" > "$work/kd$t"
    timeout 5 diff -u "$t.txt" "$work/kd$t"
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

- [example.py](example.py) constructs a degree-42 target and its two groups. It checks all local facets, both direct sums, saturation in the original coordinates and the orientation lattice with the two tight retained rows. [Masks, weights and group totals](example.txt).
- [balanced.py](balanced.py) checks an eight-term solution using the literal in JY §7. It verifies the augmented lattice with only the two tight retained rows supplied. [Tag triples and tables](balanced.txt).
- [slopes.py](slopes.py) enumerates local margins, both choices of demand and constant prices. The steps count transitions starting at positive demand. The thresholds count first contacts starting strictly above price. [Counts](slopes.txt).
