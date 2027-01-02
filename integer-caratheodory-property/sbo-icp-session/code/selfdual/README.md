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

For Section 7: `python3 -B far.py | diff - far.txt` is exact, about thirty-five seconds on four cores. The folder `hunt` has the enumeration and the searches in C++. Run them there.

```sh
g++ -O3 -std=c++17 -pthread types.cpp -o types && ./types
g++ -O3 -std=c++17 -pthread small.cpp -o small && ./small t4.txt 4 10 && ./small t5.txt 5 70
g++ -O3 -std=c++17 -pthread far.cpp -o far && ./far five.txt 5 50
g++ -O3 -std=c++17 glue.cpp -o glue && ./glue 1 80 6 6 0
```

`types` writes `t4.txt` and `t5.txt`, where a type is a bit mask over all subsets. The other runs of `glue` were `2 80 7 8 0`, `3 80 6 7 0` and `4 80 8 8 1`. Searches use floating point and stop by time, so counts vary.

For the [report on swaps](../../subagents/swaps_REPORT.md): `python3 -B swaps.py | diff - swaps.txt` is exact, about ten seconds. In `hunt`, compile with `g++ -O3 -std=c++17 -pthread` and run

* `swapall t4.txt 4 6`, `swapall t5.txt 5 25`, `swapbig s6.txt 6 30`, `swapbig s7.txt 7 60` for the numbers of swaps,
* `hyp t4.txt 4 5`, `hyp t5.txt 5 40`, `hyp s6.txt 6 25`, `hyp s7.txt 7 25` for the hypothesis of the lemma,
* `wall t4.txt 4 10`, `wall t5.txt 5 40` for the flip rule.

`s6.txt` and `s7.txt` list delta-matroids by their sets as bit masks. They are sampling runs and stop by time.

For the [report on cells](../../subagents/cellface_REPORT.md): `python3 -B cells.py | diff - cells.txt` is exact, a few seconds. `cells_in.txt` has the cells, written by `hunt/dump.cpp`. In `hunt`, `cell t4.txt 4 5 1`, `cell t5.txt 5 35 1` and `cell s6.txt 6 40 1` are the sampling runs on coverage, and `heights.py` with a file from `dump` gives the table of heights. It needs NumPy.
