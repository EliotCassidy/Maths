# Y₈ next to a node of rank three

[Report and proofs](../../subagents/y8pair_REPORT.md). Python 3.10+ without optimization, a C++17 compiler with 128-bit integers, assertions enabled. Run from this directory with `w` a scratch directory.

| file | purpose |
|---|---|
| `search.cpp` | finds the proof trees, with integer certificates at all leaves |
| `check.py` | builds the model a second time and checks the trees, no shared code |
| `run.sh` | pipes the first into the second |
| `sample.py` | exact test of the conclusion on real systems (sampling) |
| `y8.txt` | Y₈ as a 0/1 string over the 4-sets in increasing order of masks |

```sh
c++ -O3 -std=c++17 search.cpp -o "$w/search"
for h in -1 0 1 2 3 4 5 6 7; do timeout 60 bash run.sh "$w/search" 1 $h 0 1; done         # case A
for i in 0 1 2 3 4 5; do timeout 110 bash run.sh "$w/search" 2 -1 $i 6 & done; wait       # case C, no H
for h in 0 1 2 3; do timeout 110 bash run.sh "$w/search" 2 $h 0 1 & done; wait            # case C
for h in 4 5 6 7; do timeout 110 bash run.sh "$w/search" 2 $h 0 1 & done; wait
```

Arguments are the case (1 for A, 2 for C), the index of H (−1 for none), a shard and the number of shards. Every line must be followed by the same line with `CHECKED` in place of `PROVED`, with the same numbers. Expected totals: case A 575 cases and 575 systems, case C without H 7,428 and 7,798, case C with H 498 and 142,648. The number of systems depends on floating-point choices and may differ between compilers. The number of cases must not. Each command line takes at most half a minute.

Proof lines are `CASE`, `L` (leaf: pairs of row and weight), `N` (branch on an inequality), `P` (branch on a type). `LIMIT`, `OPEN`, `NOCERT`, `NORAY` or `CYCLE` prove nothing.

Controls:

```sh
NOEXCHANGE=1 timeout 60 "$w/search" 1 -1 0 1 < y8.txt | tail -n 1      # OPEN
NOEXCHANGE=1 timeout 60 "$w/search" 2 0 0 1 < y8.txt | tail -n 1       # OPEN
timeout 60 "$w/search" 1 0 0 1 < y8.txt | sed '2s/.*/L 0 1/' | python3 check.py y8.txt 1 0 0 1   # AssertionError
for s in 1 2; do timeout 90 python3 sample.py $s 50 & done; wait       # the number of targets depends on the time
```
