# Covers by simplices of index prime to p

See the [report](../../subagents/prime_REPORT.md).

* `python3 -B prime.py | diff - prime.txt` is exact and takes about fifteen seconds.
* `binary.cpp` is the test over the field of two elements. Arguments: file, number of coordinates, first line, step, largest number of points, seconds, p. Here p = 0 means unimodular simplices.

```sh
g++ -O3 -std=c++17 binary.cpp -o binary
./binary c10p.txt 5 0 1 32 20 0
./binary c10p.txt 5 0 1 32 20 2
./binary k4.txt 3 0 1 32 20 2
./binary ../selfdual/hunt/t4.txt 4 0 1 16 20 0
./binary ../selfdual/hunt/t5.txt 5 0 3 32 80 0
```

The file `t5.txt` is not stored. It is written by [`types.cpp`](../selfdual/hunt/types.cpp), run in its own folder. The last line is one of three parts. The others start at 1 and 2. A file has one polytope per line, as bit masks of its points or as one mask over all subsets.

For the [report on comparable pairs](../../subagents/comparable_REPORT.md):

* `python3 -B lift.py | diff - lift.txt` is exact and takes a few seconds.
* `hom.cpp` computes homology over the field of two elements. Arguments: file, number of coordinates, first line, step, largest number of points, seconds, and 1 to include links. Runs: `k4.txt 3 0 1 30 5 1`, `c10p.txt 5 0 1 30 5 1`, `../selfdual/hunt/t4.txt 4 0 1 16 30 1`, `transversal5.txt 5 0 1 18 45 1`, `transversal6.txt 6 0 1 16 45 0`, and for `t5.txt` `5 0 3 15 45 0` and `5 1 3 17 45 1`. The last two stop by time.
* `hom.py` is a second program for the same. `python3 hom.py one.txt 5 0 1 30 90` gives the delta-matroid with an extra class.
* `dir.cpp` is the sampling run on directions, for `t5.txt` with `5 0 1 18 60 2`. `trans.py` wrote the files of transversal matroids. It needs NumPy.

For the [report on binary covers](../../subagents/binary_REPORT.md):

* `python3 -B sboclass.py | diff - sboclass.txt` is exact and takes a second. It checks the SBO matroid in `sbo_class.txt`.
* `python3 real.py bad5.txt 5 700 15` and `python3 real.py nobc.txt 5 1 15` ask for matroids with given common bases. They need the package `python-sat`.
* `sbo5.txt` and `sbo6.txt` have the common bases of SBO matroids made by `gen.py` and `gen6.py`, kept by `fulldim.py` if of full dimension. Test them with `binary sbo5.txt 5 0 1 26 60 0`, `binary sbo6.txt 6 0 1 18 60 0` and `hom sbo5.txt 5 0 1 13 45 0`.
* `all4.cpp` with arguments `4 30 1 16` runs over all families in dimension four. With `5 45 1 11`, `5 45 2 13` and `5 45 3 15` it samples dimension five and wrote `bad5.txt`. `idp5.cpp` writes random families with IDP.
