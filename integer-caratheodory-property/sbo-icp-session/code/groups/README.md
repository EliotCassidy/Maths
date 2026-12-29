# Replay for Theorem 29

[Proof](../../subagents/groups_REPORT.md) and [recorded output](results.txt). Use Python 3.10+ with assertions, C++17 and GNU timeout. Run from this directory.

```sh
set -e
w=$(mktemp -d)
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$w/sbo"
timeout 60 python3 -B audit.py "$w/sbo" > "$w/out"
timeout 5 diff -u results.txt "$w/out"
```

The rank-five arguments are by hand. The script audits the following local implications with finite sets and integers.

* For the fixed three switches, try every B group and each partition of the switches into labels of multiplicity at most two. Count common eligible witnesses or opposite choices, allowing all rows that pass the height bound. These are counts of local possibilities, without requiring global realizability.
* In §5 test the two forced violations from one source against the possible A groups at the last triple.
* In §6 derive the two violation groups from the forbidden singles, doubles and triples, naming the switches by the two exceptions. Recover A from the mate changes and take representatives under swapping the last two unused points at eleven.
* Test all 24 permutations using only the two bases and six nonbases of the rank-four obstruction, treating every unspecified four-set as available. Check the six nonbases in each contraction.
* Check that X and Y survive all compatible additional groups. For each of the three patterns, test the 24 permutations between their differences on both sides, recording the smallest failing subset size. Independently run the [C++ checker](../ngam/sbo.cpp) on **all** distinct base pairs for just the seven mandatory rows, also checking basis exchange. The eight failing pairs in each such matroid include the exhibited obstruction. The proof for completions uses the exhibited pair alone.

The computer-assisted part through nine elements is the [Theorems 23–24 replay](../clusters/README.md). To include it, continue with the same scratch variable.

```sh
timeout 5 mkdir "$w/prior"
(cd ../clusters && timeout 3200 bash replay.sh "$w/prior") > "$w/old"
timeout 5 diff -u ../clusters/results.txt "$w/old"
```
