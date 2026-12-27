# Rank test for a gammoid partner

See [Theorem H1](../../subagents/onechoice_REPORT.md). Run from here with Python 3.10 or later and assertions enabled. Both scripts use only the standard library and local routines.

```sh
timeout 30 python3 -B star.py
timeout 60 python3 -B hall.py
```

The first checks the affine plane, enumerates the partition example and tests 100 sampled targets by exact integer arithmetic. Expect 96 reduced matchings and 1,190 common bases of dimension 16. The second checks all 32,768 small graphs and the nonpartition example with 13,848 common bases of dimension 20. H1 is a hand proof.
