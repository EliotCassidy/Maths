# Exact checks for two annihilated bases in one decomposition

[Proof](../../subagents/twobase_REPORT.md) · [Expected output](results.txt) · [Previous step](../onebase/README.md)

Run in this directory with Python 3.10 or later, assertions enabled, a C++17 compiler and GNU timeout.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 600 sh run.sh > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

* [cone.cpp](cone.cpp) is **part of the proof** of Lemma 3. It lists the rigid shapes with degrees 1, 1, 2 and bounds their entries. It then enumerates the states with two groups and two annihilated bases of total degree at most six. The report proves that entries are at most five, and the program searches to six.
* [audit.py](audit.py) repeats the second enumeration in cone.cpp with a different membership test and no shared code. It takes about a minute on four cores.
* [planar.cpp](planar.cpp) is supplementary. It tests Lemma 4 and the third-base test of Lemma 5 in a bounded range.
* [successor.cpp](successor.cpp) is supplementary. It takes every parity step from every full-dimensional state in a box and lists the possible next states with two annihilated bases and, if all rows are replaced, one group. The planar ones listed all contain a forbidden triple, by Lemma 2.
* [replay.py](replay.py) verifies a pair of transversal matroids in degree 10 where two annihilated bases occur in one decomposition and no three copies fit.

The C++ programs share the membership test in [region.h](region.h). The opposite-pair control without IDP and the C10P control without a matroid chart are replayed in [fourplane](../fourplane/README.md).
