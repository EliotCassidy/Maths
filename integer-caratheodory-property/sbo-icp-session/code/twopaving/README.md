# Two sparse paving nodes: checks

Report: [twopaving_REPORT.md](../../subagents/twopaving_REPORT.md). Needs a C++17 compiler and Python 3.10+, no packages.

```bash
sh run.sh
```

This takes about one minute with up to eight processes and prints one line per run.

| file | what it does |
|---|---|
| `units.cpp` | **EXACT.** All cost patterns of the exchange model of Lemma 33 with bounded numbers of units. Lemmas 34 and 35 say that `coverable` is 0. Arguments: most pure A units, pure B units, halves, then `1` for Lemma 34, `0` for its control with a better constant, or `central a b` for Lemma 35. |
| `units.py` | The same statement by a separate program with another algorithm. Counts agree with `units.cpp`. |
| `real.cpp` | **SAMPLING.** Lemma 34 on common bases of random systems, for all pairs of rows and thresholds. Arguments: seed, number of systems. The report uses seeds 1–6 with 6000 and 11–16 with 12000. |
| `sample.py` | **SAMPLING.** The definitions of good and blocked bases, at targets where both nodes have a critical row, in exact integers. It stops after 40 seconds, so counts vary. `bad`, `other_blocker` must be 0. With `k4` it runs the M(K₄) control, where `bad` must equal `targets`. |

Expected from `units`: `coverable 0` for `3 3 3 1` (10,910 patterns), `3 2 3 central 3 2` (83,224), `3 2 2 central 4 3` (4,265), `2 2 2 1` (222) and `2 2 2 central 3 2` (3,270). The two controls give 32 of 806 for `2 2 2 0` and 613 of 10,922 for `2 2 2 central 2 2`.

The proofs in the report do not depend on these programs.
