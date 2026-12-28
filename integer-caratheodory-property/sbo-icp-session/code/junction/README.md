# Exact checks for JU and JU+

[Proof and scope](../../subagents/junction_REPORT.md). Run from this directory with Python 3.10+ and a C++17 compiler supporting signed 128-bit arithmetic for the JR checks. Keep assertions enabled. No solver is required.

```sh
set -e
work=$(mktemp -d)
(cd ../routing && timeout 880 sh run.sh) > "$work/stars"
timeout 5 diff -u ../routing/cover.txt "$work/stars"
timeout 20 python3 -B ../routing/verify.py > "$work/seeds"
timeout 5 diff -u ../routing/expected.txt "$work/seeds"
timeout 850 sh run.sh > "$work/cover"
timeout 5 diff -u cover.txt "$work/cover"
timeout 20 python3 -B bypass.py > "$work/bypass"
timeout 5 diff -u bypass.txt "$work/bypass"
timeout 15 python3 -B rounding.py > "$work/rounding"
timeout 5 diff -u rounding.txt "$work/rounding"
timeout 120 python3 -B split.py > "$work/split"
timeout 5 diff -u split.txt "$work/split"
```

All diffs should be empty. Compiler outputs go to temporary directories.

- The [JR checks](../routing/README.md) verify the rank-four seeds including SBO, non-gammoid minors and the hypotheses of the cycle lemma, and the two star covers.
- [hubdata.py](hubdata.py) checks all six lists by two descriptions, enumerates tagged facets and verifies the unit differences. [run.sh](run.sh) uses the [JT cone checker](../lanes/cover.cpp) in two orders and runs the two negative controls. The input consists of dimension, column count and facet count followed by columns and inward normals. [Expected log](cover.txt).
- [bypass.py](bypass.py) checks the eleven-block example from the two physical systems, using the [JS transfer enumeration](../switch/verify.py). It compares the reachable real-symbol sets against the star and hub diagrams. [Expected counts](bypass.txt).
- [split.py](split.py) exhausts integer end totals from orientation multisets and cap triples satisfying the deficit inequality on two small graphs in the stated degree ranges. It recomputes feasible integer splits and tests the final support by gcd elimination, including runs where one tight row is unavailable. The extra rows are the state bits at pairs containing the first terminal. The test removes duplicates before checking independence and saturation. The `needs rows` count records failure on the same support after dropping every extra row. [Expected counts](split.txt). The proof for real masses is in §§2–3 of the report.
- [rounding.py](rounding.py) evaluates the original JT facets at the two targets of JU-I and checks the rounding inequality for all triples with one half-integral cap in the final position through free mass 29. [Expected log](rounding.txt).
