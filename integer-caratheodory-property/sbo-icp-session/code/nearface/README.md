# Points near a face

For the [report](../../subagents/nearface_REPORT.md). It needs Python 3.10+, `python-sat` and a C++17 compiler.

```
sh run.sh | diff - results.txt
```

This takes about two minutes. It runs `cone.cpp` in dimensions 3, 4 and 5, `check.py` in dimensions 3 and 4, both controls and `hard28.py`.

- `cone.cpp` proves Theorem 3 for each basis by branching over sums. All arithmetic is in integers.
- `check.py` shares no code with it. A SAT solver proposes sets of 0/1 vectors. Each is refuted by a point that it does not generate or by an explicit cover. The final unsatisfiability answers rely on the solver. Dimension 5 takes about an hour and a half of processor time, in any number of shards: `python3 -B check.py 5 0 3`. The recorded output is `check5.txt`.
- `hard28.py` checks the 28 points in rational arithmetic.
- An extra argument `x` drops the sum condition. Both programs must then report open cases.
