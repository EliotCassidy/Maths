# Exact case proofs for the pair equation

[Proof](../../subagents/square_REPORT.md) · [Expected output](results.txt) · [Previous step](../adjacent/README.md)

Run in this directory with Python 3.10 or later, NumPy, assertions enabled, a C++17 compiler and GNU timeout.

```sh
set -eu
d=$(timeout 5 mktemp -d)
timeout 900 sh run.sh > "$d/test"
timeout 5 diff -u results.txt "$d/test"
```

* [certificates.txt](certificates.txt) holds a short proof for each of the 1,026 cases.
* [check.cpp](check.cpp) verifies them and is **part of the proof**. It uses integers only and needs no other file here. It checks that all cases are present and that its finite range of slacks is sufficient.
* [search.py](search.py) finds the certificates. Nothing depends on it being correct. It shares no code with the checker.
* [mutate.py](mutate.py) damages the certificates at random and counts how many the checker rejects. Dropping a redundant step leaves a valid proof, so not every damaged file is rejected.
* [audit.py](audit.py) is a second checker without shared code. It also removes every single line in turn and compares its verdict with that of check.cpp. It takes about a minute on four cores.
* [replay.py](replay.py) verifies a pair of transversal matroids in degree 14 with exactly two annihilated bases, an opposite pair. It uses the standard library only.

A case starts with a line `C face r0 r1 r2 t0 t1 t2`. The corners are numbered 0 to 3 for $(1;0,0),(1;1,0),(1;0,1),(1;1,1)$, and the demand is $3J+r_0z_0+r_1z_1+r_2z_2$. The last three numbers index the three copies that fit. Then `S p` splits on whether $J+p$ is in the cone, with the case outside first. A line starting with `1` adds the only alternative left by a rule, `0` means a rule leaves none, and `X` means that an excluded point is in the cone. The rules `T`, `B`, `F` are those of §2 of the report.

The opposite-pair control without IDP and the C10P control without a matroid chart are replayed in [fourplane](../fourplane/README.md).
