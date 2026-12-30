# Replay for Theorems 57–58 and Proposition 59

[Proof](../../subagents/sync_REPORT.md) · [Recorded output](results.txt)

Run in this directory with GNU timeout, Bash, Python 3.10+ and a C++17 compiler supporting signed 128-bit integers. Keep assertions on. No solver packages or downloads are needed.

```sh
set -e
w=$(mktemp -d)
timeout 460 bash replay.sh "$w" > "$w/output"
timeout 5 diff -u results.txt "$w/output"
```

- `audit.py` checks both KF-P matroids with [the exhaustive strong-ordering checker](../ngam/sbo.cpp), verifies the proper cyclic cuts, and checks both endpoints of each interval in Proposition 59 by rational arithmetic. The seven residual coefficients are in mask order 166, 172, 300, 356, 432, 404, 390, before division by the remaining mass. Zero coefficients may be dropped.
- `cells.py` uses type 7 from [the nine-point file](../nine/small.txt), relabelled by 013458267 for the other side. It prints the cyclic-flat counts to standard error. The scratch file `cells` contains 527 records. Each header gives the ID, both maximizers, row count and vertex count. A positive mask is an upper row. A negative mask negates the sum on its absolute mask. The last line lists the binary solutions.
- `prove.cpp` recompiles the [JA dictionary and adaptive test](../adaptive/cover.cpp). It checks the input vertex lists, certifies the rank-four face of cell 3 by JA and uses recursive facet checks and exact separation on the other domains. The 527 cells are nonempty cells counted with repeats. Face counts reuse identical vertex sets. The proof uses no lookup table for low dimensions. The C++ arithmetic checks bounded intermediate values and uses wide products. An assertion failure or nonzero exit invalidates the run.
- The script repeats [the earlier paired tests](../transfer/README.md) including the K₄ control, and [the nine-point certificate and C10P control](../nine/point.py). The unbounded synchronization, integrality of cells and preservation of SBO in the constructions are hand proofs in the report.

The verifier certifies WUC on the specified local cells. It does not test arbitrary SBO pairs.
