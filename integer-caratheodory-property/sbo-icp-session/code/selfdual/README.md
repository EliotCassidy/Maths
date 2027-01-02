# Self-dual matroids against pairs

Checks for the [report](../../subagents/selfdual_REPORT.md).

Exact replay, standard library only, about two seconds:

```sh
python3 -B exact.py | diff - exact.txt
```

Sampling, with NumPy and SciPy, not part of the replay. All stop by time.

* `split.py seed seconds sizes` tests random points. Runs: `1 85 4,5`, `2 85 5`, `3 85 6`, `4 85 6,7`.
* `adv.py seed seconds sizes` tests centres of cells of index above one. Runs: `11 50 5,6`, `12 50 6`, `13 50 7`, `14 50 8`, `21 40 4,5`, `22 40 5`, `23 40 4`, `1 40 5`.
* `anneal.py seed seconds size` tries to make all coordinates fail. Size 4 uses $D_4$ only. Runs: `1 50 4`, `2 50 4`, `3 50 5`, `4 50 6`.

Counts depend on the speed of the machine.

For Section 6 of the report: `python3 -B coordinate.py | diff - coordinate.txt` is exact, about fifteen seconds. `near.py seed seconds size` and `loopless.py seed seconds size` are sampling. Runs: `near.py` with `1 55 4`, `2 55 5`, `3 55 6`, `4 55 7`, and `loopless.py` with `1 45 4`, `2 45 5`, `3 45 6`, `4 45 6`. `segment.py seed seconds 5` is the test of $D_4$ times a segment, with seeds 1 to 3 and 40 seconds.
