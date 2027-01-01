# Lowering the bad level of a simplex

[Report](../../subagents/level_REPORT.md) · [Expected output](results.txt)

Needs Python 3 and `python-sat`. The replay takes about one minute.

```sh
sh run.sh
```

* [lemma.py](lemma.py) checks the finite facts on two to five points that are **used in the hand proof**. It also tests the insertion bound on 300 random instances.
* [obstruct.py](obstruct.py) checks the example where two exchanges are not enough. Both matroids, all strong orderings and all exchanges are checked. The pair is in [two.json](two.json), with sets written as bit masks.
* [c10p.py](c10p.py) finds and checks an uncovered point of C10P.
* [check.py](check.py) checks the 236 recorded [certificates](certificates.jsonl) for three exchanges. It shares no code with the search.
* The last command checks the [36 points](../allpairs/certificates36.jsonl) that an earlier search had left undecided.

All of this uses rational arithmetic, except that logarithms in obstruct.py are compared with 60 digits. [search.py](search.py) and [level.cpp](level.cpp) are the floating-point search and are **not part of any verification**. They also need the [walk library](../allpairs/walk.cpp), `numpy`, `scipy` and `PyNormaliz`.

```sh
g++ -O2 -shared -fPIC -std=c++17 level.cpp -o /tmp/level.so
g++ -O2 -shared -fPIC -std=c++17 ../allpairs/walk.cpp -o /tmp/walk.so
export LEVEL=/tmp/level.so WALK=/tmp/walk.so OMP_NUM_THREADS=1
env fl=1e-4 kind=4 hard=100 sk=2 pivot=3 python3 search.py 8 4 sbo 61 20 20 /tmp/log
python3 check.py /tmp/log
```

The recorded runs use seeds 61 (`8 4 sbo`), 62 (`8 4 split`) and 63 (`9 4 sbo` with `fl=1e-3 hard=10` and 30 seconds).
