# The ten hardest instances of the search

For the [report](../../subagents/hunt_REPORT.md). It needs Python 3.10+ and `python-sat`, and takes a few seconds.

```
python3 check.py | diff - results.txt
```

`hunt10.jsonl` gives each pair as nodes with their bases, the element map, the point, and the simplex with its weights. `primitive_x` is the point where the nodes are primitive. Primitivity relies on a SAT solver, as in [cells](../cells/README.md). The rest uses rational arithmetic.
