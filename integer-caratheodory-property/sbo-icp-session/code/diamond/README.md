# Exact checks for the pair equation without an annihilated base

[Proof](../../subagents/diamond_REPORT.md) · [Expected output](results.txt) · [Four-exception criteria](../fourplane/README.md)

Run in this directory with Python 3.10 or later, assertions enabled, a C++17 compiler and GNU timeout.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 200 sh run.sh > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

* [classify.cpp](classify.cpp) is **part of the proof** of Lemma 1. It enumerates, up to integral shears, every independent triple of integral vectors with total degree increment at most six. A width test discards triples whose slices cannot fit in a diamond. The report bounds the entries of the survivors by 12, and the program searches to 40. For each parity class occurring at an interior degree it decides exactly whether the smallest region with integer affine bounds misses the class, then asserts one of the three shapes. It uses integers only.
* [successor.cpp](successor.cpp) is supplementary. It tests Lemma 5 in a bounded range. It starts from every tube with entries at most four and compares it with every successor in a box. The only surviving successors start from a tube with degree increments 0, ±1, ±1 and have an axis of degree ±1, as the lemma allows. These starting states also have a second kind of missing class, covered by pattern 2 of Lemma 1.
* [replay.py](replay.py) is supplementary. It checks the allocation in Lemma 3 for all primitive differences with entries at most 20, in all four directions and both signs. The exceptions are the four opposite diagonals treated separately in the proof.
* The same script rebuilds two pairs of strongly base orderable matroids from a single cap and a [transversal presentation](data.py). It computes all ranks and all restrictions of slack at most three, checks that no common base annihilates them, and shows that both further pair splits are needed in the rank description. It then verifies an independent decomposition by rational elimination. Example B has degree 14.

The opposite-pair control without IDP and the C10P control without a matroid chart are replayed in [fourplane](../fourplane/README.md). Neither satisfies the hypotheses here.
