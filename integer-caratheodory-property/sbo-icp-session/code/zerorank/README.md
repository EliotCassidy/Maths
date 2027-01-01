# Checks for zero restriction rank

[Proof](../../subagents/zerorank_REPORT.md) · [Expected output](results.txt) · [Previous step](../square/README.md)

Run in this directory with Python 3.10 or later, assertions enabled, a C++17 compiler and GNU timeout. It takes about a minute on four cores.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 900 sh run.sh > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

* [slices.cpp](slices.cpp) is **part of the proof** of Lemma 2. It lists all regions of width at most seven that miss a parity class, by adding one chamber at a time. With a second argument it writes the list to a file, for the [next step](../shapes/README.md).
* [audit_slices.py](audit_slices.py) tests the lemma on random regions with separate code. **SAMPLING.**
* [groups.cpp](groups.cpp) and [bases.cpp](bases.cpp) look for local obstructions, without and with annihilated bases. **SAMPLING** with exact integer tests, in bounded boxes. No proof uses them. The run of `groups` with seed 9 is a control without the dependence condition, and it does find obstructions.
