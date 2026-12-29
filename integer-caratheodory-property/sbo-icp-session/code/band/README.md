# A sparse paving node inside the band: checks

Report: [band_REPORT.md](../../subagents/band_REPORT.md). Needs a C++17 compiler and Python 3.10+, no packages.

```bash
sh run.sh
```

This takes under a minute with at most seven processes.

| run | what it does |
|---|---|
| `bound.py beta` | **EXACT.** Numbers of available units in Lemma 40, decided by a complete search. `closed` means impossible. Ends with `ALL AS EXPECTED`. |
| `bound.py near` | **EXACT.** Lemma 39 in the exchange model, all costs for bounded numbers of units. Expected: `patterns 3185, open 0`. |
| `bound.py numbers` | The final inequalities in rational arithmetic, for r up to 60 on a grid of s, and their failure just below the stated ranks. |
| `near.cpp` | **SAMPLING.** Lemma 39 on common bases of random systems. Arguments: seed, number of systems. The report uses seeds 1–4 with 4000. Expected: `violations 0`. Shares no code with `bound.py`. |

The proofs in the report do not depend on these programs.
