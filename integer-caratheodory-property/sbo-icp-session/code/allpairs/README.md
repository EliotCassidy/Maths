# One point against all pairs of matroids

[Report](../../subagents/allpairs_REPORT.md) · [Expected output](results.txt)

Needs Python 3 and `python-sat`. The replay takes about 15 seconds.

```sh
sh run.sh
```

* [examples.py](examples.py) checks the examples of the report from the definitions in rational arithmetic. Both matroids, all strong orderings and all common bases are checked. The pairs for examples 2 and 3 are in [nopivot.json](nopivot.json) and [notwo.json](notwo.json), with sets written as bit masks.
* [check.py](check.py) checks [certificates.jsonl](certificates.jsonl), a selection of 42 of the 952 certificates from the recorded runs. It shares no code with the search.
* [certificates36.jsonl](certificates36.jsonl) covers the 36 points first left undecided. It is checked in the [next package](../level/README.md).
* [tamper.py](tamper.py) confirms that the checker rejects altered certificates.
* [three.py](three.py) checks the statement in §2 on bases that differ in three elements, over all matroids of rank three on six elements with two fixed complementary bases.

[pairs.py](pairs.py) and [walk.cpp](walk.cpp) are the search. They use floating-point arithmetic and are **not part of any verification**. They also need `numpy`, and `scipy` with `PyNormaliz` for the splitting hypothesis. Results depend on the time limits.

```sh
g++ -O2 -shared -fPIC -std=c++17 walk.cpp -o /tmp/walk.so
export WALK=/tmp/walk.so OMP_NUM_THREADS=1
python3 pairs.py 8 4 k4 33 20 20
python3 pairs.py 9 4 sbo 101 60 20 /tmp/log
python3 check.py /tmp/log
pivot=2 python3 pairs.py 8 4 sbo 41 50 20
```

The first search is the control and finds uncovered points. The recorded certificates came from seeds 101 and 102 (`9 4 sbo`), 103 (`9 4 split`) and 104 (`8 4 split`), each with 60 seconds and 20 seconds per target.
