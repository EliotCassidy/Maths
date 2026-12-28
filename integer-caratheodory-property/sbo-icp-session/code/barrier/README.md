# Exact checks for KC

[Statements, proofs and limitations](../../subagents/barrier_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. Earlier SBO and cover checks use a C++17 compiler with signed 128-bit arithmetic.

```sh
set -e
work=$(mktemp -d)
for t in example choices sections
do
    timeout 45 python3 -B "$t.py" > "$work/new$t"
    timeout 5 diff -u "$t.txt" "$work/new$t"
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

The earlier [KA and KB checks](../portsplit/README.md) include cut enumeration and a degree-32 target.

- [example.py](example.py) builds the degree-44 target and checks common bases, the support lattice, local caps and active ranks. [Target, weights and split](example.txt).
- [choices.py](choices.py) uses the same terminal totals and caps to test all KB choices. Columns give the zero-based hub and type, inside sites, relaxed minimum, actual minimum, cheapest separating relaxed cut, tentative mass and failed conditions numbered as in KB §5. [Costs](choices.txt).
- [sections.py](sections.py) tests two-dimensional sections with the joint zero in their interior. The categories record the first successful method in the order corner, joint pins, boundary. [Output](sections.txt).
