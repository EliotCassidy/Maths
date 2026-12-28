# Exact checks for KA and KB

[Statements, proofs and limitations](../../subagents/portsplit_REPORT.md). Run from this directory with Python 3.10+ and assertions enabled. Earlier SBO and cover checks use a C++17 compiler with signed 128-bit arithmetic.

```sh
set -e
work=$(mktemp -d)
for t in literals example cuts
do
    timeout 45 python3 -B "$t.py" > "$work/$t"
    timeout 5 diff -u "$t.txt" "$work/$t"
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

- [literals.py](literals.py) constructs binary witnesses for all 27 forbidden-type choices on a seven-node graph and tests both comparisons with integer mixtures. It also checks the two branches of the ordinary path replacement. [Counts](literals.txt).
- [cuts.py](cuts.py) enumerates allowed cuts, deleting dominated sums of nonnegative terms. It computes the attainable double masses and one single cell independently by enumerating all multisets of orientations. At fixed margins that cell determines the whole single table. Each internal hub ranges over all nonnegative integer cap triples bounded by S with sum 2S. The last two graphs use the first and last nodes as the two boundary nodes. In the output, "flexible" means more than one integer single table at the maximum, "strict" means below the four lane bounds, and "needs hub" means that every minimum cut divides a hub. [Counts](cuts.txt).
- [example.py](example.py) builds the degree-32 target, checks the 45-bit common bases against both direct sums, computes all 97 facets of the 198-column tagged system, verifies the caps by exact substitution and tests support saturation by gcd elimination. It checks active ranks and the cut bound on all 15 binary flows. The final calculation changes an omission only in the abstract model. [Full target and certificate](example.txt).
