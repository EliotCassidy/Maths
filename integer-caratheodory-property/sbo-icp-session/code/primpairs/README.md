# Pairs of primitive types

For [§4 of the report](../../subagents/cells_REPORT.md). It needs Python 3.10+, `python-sat`, NumPy, SciPy and a C++17 compiler.

1. List all maximal proper SBO cells of the 464 types. This takes about eight minutes on two cores. The file is 1.9 MB and is not stored. Its SHA-256 is `f3ab19b93a5c8c15c1bc888aa217e9ce1b3162afc43c3dd1b88d6762557d9cac`.

```
python3 -B maxcells.py 0 2 > c0 & python3 -B maxcells.py 1 2 > c1 & wait; cat c0 c1 > cells9.txt
```

2. Exact checks, about a minute. `exact.py` checks that every cell is proper, that every witness is outside all of them, and that every twentieth cell is SBO. `certify.py` checks the 60 points of `hardest.txt` in rational arithmetic.

```
python3 -B exact.py 0 1; python3 -B certify.py 0 1
```

3. Sampling in floating point. `sweep.txt` has the recorded summaries: three shards of mode 2 with seeds 10, 11, 12, then two climbing runs of mode 0 with seeds 77 and 78. The climbing runs had a time limit, so a repeat gives other counts.

```
g++ -O3 -march=native -std=c++17 pairs.cpp -o pairs; ./pairs cells9.txt 10 900 2 0 0 3
```

4. Control. `planted.cpp` uses a pair with a hidden $M(K_4)$ against opposite pairs, where WUC fails. Its output is `planted.txt`.
