# Two copies of Y₈

[Report and proofs](../../subagents/twonode_REPORT.md). Python 3.10+ without optimization, a C++17 compiler with 128-bit integers, assertions enabled. Run from this directory with `w` a scratch directory.

| file | purpose |
|---|---|
| `search.cpp` | finds the proof trees, with integer certificates at all leaves |
| `check.cpp` | builds the model a second time, checks the trees and the coverage of all cases, no shared code |
| `cases.txt` | the 1,832 closed cases: critical facets of the two copies (−1 for none), signs of the events, settings used, number of systems |
| `variants.txt`, `tree.sh` | settings of the search, and one proof tree for given settings |
| `run.sh` | generates and checks the case in one line of `cases.txt` |
| `join.py` | builds a tree by continuing unfinished ones, for the 11 cases marked 99 |
| `parts.py` | checks one stored tree in parts, in parallel |
| `drive.py`, `cases.py` | find the cases again from nothing, and list them |
| `corrupt.py` | damaged proofs, which must be rejected |
| `sample.py` | exact test of the conclusion on real systems (sampling) |
| `y8.txt`, `k4.txt` | Y₈ and M(K₄) as 0/1 strings over the 4-sets and 3-sets in increasing order of masks |

```sh
c++ -O3 -std=c++17 search.cpp -o "$w/search"; c++ -O3 -std=c++17 check.cpp -o "$w/check"
cut -d' ' -f1-3 cases.txt | sed 's/$/ 0 1 1 1/' | timeout 60 "$w/check" 8 4 y8.txt cover    # COVERED 81 of 81 critical pairs
timeout 60 bash run.sh "$w" 1; cat "$w/out.1"                                               # OK, the case in line 1
awk '$4 != 99 && $5 < 2000 {print NR}' cases.txt | xargs -P 8 -L 1 timeout 600 bash run.sh "$w"     # the 1,625 smaller cases
```

Each of the 207 larger cases:

```sh
set -- $(sed -n "${line}p" cases.txt)
timeout 7200 bash tree.sh "$w" $4 $1 $2 "$3" > "$w/tree"                 # if $4 is not 99
timeout 43200 python3 join.py "$w" $1 $2 "$3" 8; mv "$w/$1.$2.$3.tree" "$w/tree"   # if $4 is 99
python3 parts.py "$w/check" $1 $2 "$3" "$w/tree" 2500 8                  # OK
```

A case is proved if the checker prints `OK` with its three first entries. The number of systems depends on floating-point choices and on time limits, so it may differ between compilers and runs, and for the cases marked 99 it will. The list of cases need not be found again: `cover` proves that it is complete. The search took about eight hours on eight cores, including many abandoned settings. Checking costs about 25 ms per system. The trees are not stored here because of their size.

Lines of a tree: `CASE`, `C` and `D` (a set of types of which one occurs), `N` (branch on an inequality), `P` (branch on a set of types), `L` (leaf: pairs of row and weight), `X` (closed by exchange alone). `OPEN`, `STOP` or a missing `DONE` prove nothing.

Controls:

```sh
S="PROBE=16 PP=1 PM=2 CANDW=8 SCORE=3 DL=100 CL=30 CSP=20"
env $S timeout 60 "$w/search" 6 3 k4.txt 6 3 k4.txt 200000 0 | tail -n 1                             # OPEN, the target with all coordinates 1/2
env $S timeout 60 "$w/search" 6 3 k4.txt 8 4 y8.txt 200000 0 | tail -n 1                             # OPEN
env $S NOEXCHANGE=1 SPLIT="0 0" timeout 60 "$w/search" 8 4 y8.txt 8 4 y8.txt 200000 0 | tail -n 1    # OPEN
timeout 110 python3 corrupt.py "$w" 1                                                                # mostly FAIL, see the file
for s in 1 2; do timeout 90 python3 sample.py $s 60 & done; wait
```
