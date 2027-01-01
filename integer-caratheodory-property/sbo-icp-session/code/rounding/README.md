# Joint rounding

Replay for the [report](../../subagents/rounding_REPORT.md). Its Conjecture 2 is [refuted](../onefamily/README.md). Python 3.10+ standard library only, about ten seconds on four cores.

```sh
sh run.sh | diff - results.txt
```

* [certificates.jsonl](certificates.jsonl) has 496 points with two laminar families and a simplex each.
* [check.py](check.py) checks strong base orderability, the families, every joint rounding, the convex combination and saturation in exact arithmetic. It shares no code with the programs below.
* [limits.py](limits.py) tries all pairs of families exhaustively for the controls in [limits.json](limits.json), and rejects shortened certificates.
* [make.py](make.py) turns search output into certificates. It is not a verifier.
* [search.cpp](search.cpp) is the floating-point search, which is sampling. It is not part of the replay. Compile it with `g++ -O3 -std=c++17`.
