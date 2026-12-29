# A sparse paving node next to a paving node: checks

Report: [mixedpaving_REPORT.md](../../subagents/mixedpaving_REPORT.md). Needs a C++17 compiler and Python 3.10+, no packages.

```bash
sh run.sh
```

This takes under a minute with seven processes.

| run | what it does |
|---|---|
| `facts.py sat` | **EXACT.** Facts (C), (D), (E) on forbidden traces of a paving node by a complete search, with the control that four exchanges may have all pairs forbidden. Ends with `OK`. |
| `facts.py count` | **EXACT.** The case distinction and constants of Lemma 50 and section 3. Expected for `c0=4`: 19 halves, D = 24, contradiction from height 60. Ends with `OK`. |
| `nodes.cpp line` | **SAMPLING.** The lines used in Lemma 50 on random matroids. Arguments: seed, number of pairs. Expected: `failures 0`. |
| `nodes.cpp pairs`, `hard` | **SAMPLING.** Fact (E) on random paving matroids, and on ones built so that many pairs of exchanges are forbidden. Expected: `failures 0`. |

The two programs share no code. The proofs in the report do not depend on them.
