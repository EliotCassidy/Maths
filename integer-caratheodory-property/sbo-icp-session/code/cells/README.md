# Points in no proper cell

For the [report](../../subagents/cells_REPORT.md).

```
sh run.sh | diff - results.txt
```

This takes about half a minute on three cores. It needs Python 3.10+ and `python-sat`.

- `check.py` checks each record of `witnesses.jsonl` (7 and 8 elements) and `witnesses9.jsonl` (9 elements, `type` is the index in the sorted rigid list of [nine](../nine/README.md)). It checks the matroid, SBO and the point in integers. A SAT model then shows that no proper SBO cell contains the point. The unsatisfiability answers rely on the solver. No proof trace is checked.
- `search9.py` found the nine-element records. Not replayed.
- `primitive.cpp` finds the records on at most eight elements by listing all labelled cells. `cat.cpp N K` lists the types, one per line with two flags: matroid is SBO, and it has no loop or coloop. Usage: `primitive N K types targets points`.
