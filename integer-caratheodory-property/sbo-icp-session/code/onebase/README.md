# Exact checks for the pair equation with one annihilated base, and an audit of the previous step

[Proof](../../subagents/onebase_REPORT.md) · [Expected output](results.txt) · [Previous step](../diamond/README.md)

Run in this directory with Python 3.10 or later, assertions enabled, a C++17 compiler and GNU timeout.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 400 sh run.sh > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

* [audit_regions.cpp](audit_regions.cpp) repeats the finite enumeration in [Lemma 1](../../subagents/diamond_REPORT.md#2-regions-that-miss-a-parity-class) without the width test that the [original program](../diamond/classify.cpp) uses, and shares no code with it. It runs over every independent triple with total degree at most six and entries at most 12, the bound proved in the report. It decides membership by looking for an integer slope that separates the point. It finds the same numbers, counted once per degree parity: 357 tubes and 5 rigid shapes. Its assertion on rigid shapes is **part of the proof** of Lemma 4(c) in the new report.
* [audit_tubes.py](audit_tubes.py) checks the two long cases of [Lemma 5](../../subagents/diamond_REPORT.md#4-what-a-tube-can-lead-to). In the first it lists the finitely many possible blocking slacks for each of the four target points and refutes every combination by exact elimination, with unbounded integer parameters. In the second it shows that a target point has no blocking slack, for all values of the remaining parameter.
* [states.cpp](states.cpp) is supplementary. In a bounded range it checks the four state types of the new proof, that no state has unit total spatial difference, and that the stated parity steps use the annihilated base and are odd.
* [cooccur.py](cooccur.py) is supplementary. It tests the shapes with two or three distinct annihilated bases in a bounded range.
* [replay.py](replay.py) with [data.py](data.py) verifies two pairs of strongly base orderable matroids where exactly one common base in the minimal face annihilates the low rows, and both further pair splits are needed.

The opposite-pair control without IDP and the C10P control without a matroid chart are replayed in [fourplane](../fourplane/README.md).
