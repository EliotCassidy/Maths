# Replay for Theorem 52

[Proof](../../subagents/multistar_REPORT.md) and [recorded output](results.txt). Run here with Python 3.10+ without optimization, Bash, GNU timeout and C++17 with 128-bit integers. Use an absolute path for the scratch directory.

```sh
set -e
w=$(mktemp -d)
timeout 6900 bash replay.sh "$w" > "$w/output52"
timeout 5 diff -u results.txt "$w/output52"
```

This includes the [Theorems 31–32 replay](../forest/README.md) and its prerequisites. To check just the three new induction steps from a fresh scratch directory, use

```sh
set -e
w=$(mktemp -d)
timeout 755 bash replay.sh "$w" --local > "$w/output52"
timeout 5 diff -u results.txt "$w/output52"
```

## Verification

* [check.py](check.py) enumerates matched edges, label classes, the complete second group and the exact tight parts of the other matched labels. In masks, ground points use bits 0 through n−1. Bit n is the value of g for a column. The pairing table uses a missing entry for a trace needing more than one exception, zero for exactly one exception and a positive count for perfect matchings. A count of one forces a relaxed trace when the graph is exact.
* [propose.cpp](propose.cpp) uses the simplex routine at the start of [search.cpp](../onenode/search.cpp). The script copies that prefix to a temporary header. For every separation Python checks the multipliers against independently reconstructed affine forms on **all** current columns with unbounded integers. A missing certificate only leads to more tests. A remaining unproved graph, malformed certificate, failed assertion or proposer failure stops the replay.
* The `lists` and `systems` counts are before and after selecting witnesses. The latter include `refined` systems requiring subgraph enumeration. Counts for `components` and `transfer` refer to exact graph cases within those systems. The `certificates` total also includes the subgraph and transfer tests. Zero counts are omitted.
* [audit.py](audit.py) constructs every full group independently by pairing or skipping the first free point. It checks all possible tight parts at the normalized base and their exact sets of completions. It also checks extension from a single prescribed row of each size without prescribing tightness.

The local runs do not build a census of SBO matroids on ten or eleven elements. They rule out all necessary configurations of a failed induction step using the lemmas in the report. The mathematical reduction is shared. These are computer-assisted internal checks.
