# Two sparse paving nodes inside the band: checks

Report: [bothband_REPORT.md](../../subagents/bothband_REPORT.md). Needs a C++17 compiler and Python 3.10+, no packages.

```bash
sh run.sh
```

This takes a few seconds and ends with `ALL SIX PARTS OK`.

| run | what it does |
|---|---|
| `finite.py even`, `odd` | **EXACT.** Lemma 43 by a complete DPLL search, and that one unit fewer does not suffice. |
| `finite.py line` | **EXACT.** Largest line without a usable pair in Lemma 44, both nodes odd. Expected 6. |
| `finite.py polygon` | 20,000 random instances of Lemma 42 in rational arithmetic. Expected 0 failures. |
| `points.cpp cube` | **EXACT.** Lemma 43 again, by enumerating all sets of forbidden corners. |
| `points.cpp line` | **EXACT.** The counts (a) and (b) in Lemma 44 on actual point sets for small ranks, and the last inequality of section 4. |

The two programs share no code. The proofs in the report do not depend on them.
