# Exact checks for two adjacent annihilated bases

[Proof](../../subagents/adjacent_REPORT.md) · [Expected output](results.txt) · [Previous step](../twobase/README.md)

Run in this directory with Python 3.10 or later, assertions enabled, and GNU timeout. Only the standard library is used.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 130 sh run.sh > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

* [check.py](check.py) is supplementary. It checks the partition identities, the rounding ranges, the lists of blocking charges and the final contradictions of the report. Charges are below 14 and group differences have entries at most 9. The proof itself has no such bounds.
* [replay.py](replay.py) verifies a pair of transversal matroids in degree 11 with exactly two annihilated bases, which are adjacent. Three copies fit in every mixture, so the previous criteria do not apply.

The opposite-pair control without IDP and the C10P control without a matroid chart are replayed in [fourplane](../fourplane/README.md).
