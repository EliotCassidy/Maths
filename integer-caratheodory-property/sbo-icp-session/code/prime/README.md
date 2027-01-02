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
