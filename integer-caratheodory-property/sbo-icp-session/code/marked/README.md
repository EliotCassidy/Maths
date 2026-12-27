# Marked elements in split-rigid pairs

[Proof and results](../../subagents/marked_REPORT.md). Run both parts from this directory. Use Python 3.10+ with assertions, a C++17 compiler and the repository's `ngam` tools. No solver or external Python package is required.

```sh
work=$(mktemp -d)
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$work/sbo"
timeout 20 python3 -B check.py --bases > "$work/bases"
timeout 60 "$work/sbo" < "$work/bases"
timeout 90 python3 -B check.py
```

The first check must give 14 lines in input order, each with `matroid 1 SBO 1` and `bad 0`. It checks exchange and searches for strong orderings on every unordered pair of distinct bases. The Python check assumes this result. It checks all further hypotheses and outputs the table statistics, including minimum hitting sizes 3, 3, 4, 4, 3, 3, 9. The last case tests the obstruction only.

Each entry in `seeds.json` is `[n, rank, marked_mask, first, second]`, with zero marks for the obstruction. A matroid record is `[base_count, rank_bounds, contract, retain]`. Take all sets of the given rank satisfying each bound `[mask, upper]`. Bit i denotes element i. The last two lists give labels to contract and retain for the non-gammoid test. Delete the remaining labels.

`halves.txt` contains one section per matroid in the same order. Each starts with the number of candidate splits. Each following row gives a cut mask, level, half (0 for at most, 1 for at least), and two base masks of that half admitting no strong ordering. The witnesses were extracted using the failed basis pairs from the search in `onesided/split.cpp`. The Python checker enumerates all candidate levels from the reconstructed bases and verifies the witnesses directly, independently of the search.

The all-degree conclusions use the hand proof of JF after the exact finite checks. No use is made of earlier cover-prover output.
