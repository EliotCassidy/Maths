# Two paving nodes with one critical row each: checks

Report: [widepaving_REPORT.md](../../subagents/widepaving_REPORT.md). Needs a C++17 compiler and Python 3.10+, no packages.

```bash
sh run.sh
```

This takes about one minute with at most eight processes.

| file | what it does |
|---|---|
| `model.cpp` | **EXACT.** Lemma 46 in the exchange model, with one variable per r-set, both side arrangements and all costs. Arguments: most pure A units, pure B units, halves, then `2` for the lemma or `1` for the control with a better constant. Expected: `coverable 0`, and 334 of 1,612 for `2 2 2 1`. |
| `real.cpp` | **SAMPLING.** Lemma 46 on common bases of random systems with paving nodes. Arguments: seed, number of systems. Expected: `violations 0`. |
| `sample.py` | **SAMPLING** in exact integers. Lemma 47 and the existence of a good base at targets where both nodes have a critical row. It stops after 40 seconds, so counts vary. `bad` and `other_blocker` must be 0 and `TWO CRITICAL ROWS` must not appear. With `k4` it runs the M(K₄) control, where `bad` must equal `targets`. |

`real.cpp` and `sample.py` are adapted from the programs for sparse paving nodes. They share no code with `model.cpp`. The proofs in the report do not depend on these programs.
