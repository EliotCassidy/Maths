# Replay for Theorems 23 and 24

[Proof](../../subagents/clusters_REPORT.md) and [recorded standard output](results.txt). Run from this directory with Python 3.10+, C++17 with 128-bit integers, Bash and GNU timeout. Leave assertions enabled. Use a fresh scratch directory.

```sh
set -e
w=$(mktemp -d)
timeout 3200 bash replay.sh "$w" > "$w/out"
timeout 5 diff -u results.txt "$w/out"
```

The script runs the [Theorem 21 replay](../mixedgap/README.md) including the eight-element lists and negative controls, then checks the [Theorem 22 example](../nested/README.md). Progress on standard error includes disconnected types and the ninth-element extension counts. The older enumerator can generate a compiler warning about a renamed, unused main function.

## Computer-assisted cases

* At rank three on nine points, regenerate all 672 loopless SBO types by single-element extension. Run the independent [integer proof-tree checker](../onenode/README.md) on the 623 connected types.
* At rank four regenerate the [KF census](../nine/README.md) of 52,092 types. The completeness argument is in [KF §1](../../subagents/nine_REPORT.md). The filter reconstructs all triple and five-point rows from complete families of nonbases as proved in §8. It keeps at least three special rows, with at least one nested pair and no row in two incompatible pairs. The 450 retained types all pass the same independent checker. A list with only one nested pair and no other special rows already uses Theorem 22. With no negative gap use Theorem 21.
* The search uses numerical proposals. Only the integer certificates accepted by a separate program count. Tree sizes can vary with compilation. The accepted type counts are mandatory. The proof uses no enumeration of ten- or eleven-point matroids.

## Example and local checks

To run just these checks, use the same scratch variable.

```sh
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$w/sbo"
timeout 60 python3 -B audit.py "$w/sbo"
```

The example is reconstructed from its rows. The Python permutation test and the independent C++ backtracking test check strong orderability for all pairs of distinct bases. The C++ test also checks basis exchange. Both test all candidate halves for product-level splits. A negative answer only needs one failed pair. The Python checks cover connectivity, the P7 minor and the dimensions of all four special facets. The example is an application of the proof.

The other checks enumerate common-row choices for matchings of three through nine edges, the necessary height inequalities through rank 24 and a finite integer grid of simultaneous deficits on both sides. These audit the local arguments. The proof handles unbounded parameters directly.
