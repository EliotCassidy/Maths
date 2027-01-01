# Counterexample to laminar rounding, and the cube theorem

For the [report](../../subagents/onefamily_REPORT.md).

```
sh run.sh | diff - results.txt
```

This takes about ten seconds and needs Python 3.10+ and g++.

- `refute.py` refutes Conjecture 2 at $x=(3/7)^7$ by two routes without shared code. The second uses `../rounding`.
- `bb.cpp` with `dp.h` refutes the one-family form by branch and bound in integers. Its `test` mode compares it with a separate recursion on random instances.
- `onefamily.py` does the same with its own search in Python. It takes about half a minute, so `run.sh` leaves it out. It should end with `one laminar family suffices: False`.
- `check.py` checks the base cases of Theorem 2 and replays its proof, with integers and fractions.
