# Points far from small faces

For the [report](../../subagents/deep_REPORT.md). It needs Python 3.10+ and a C++17 compiler.

```
sh run.sh | diff - results.txt
```

This takes about 15 seconds.

- `bound.py` tests Theorem 1 in rational arithmetic, with the rank rows of all subsets. It asserts both bounds at every point where no single base can be removed.
- `steps.py` decides in integers whether one or two bases can be removed. It skips the 176 random points on a proper face.
- `blocked.jsonl`, `random.jsonl` and `control.jsonl` hold the points. The last is $M(K_4)$ with opposite pairs.
- `peel.cpp` is the search. It uses floating point and only proposes points. At 24 random instances its counts of single bases and of pairs agreed with `steps.py`. For example `g++ -O3 -std=c++17 peel.cpp -o peel && ./peel 1 60 0 20000 nodes.txt:P7 nodes.txt:P7d`. The arguments are seed, seconds, whether the two nodes are matched, steps, and nodes.
- `sweep.txt` is the recorded output of the sweep. It stops by time, so it is not reproducible point by point. The node lists of the nine-element and transversal matroids are not included.
