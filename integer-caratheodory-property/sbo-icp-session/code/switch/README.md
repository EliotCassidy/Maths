# Verification for several simultaneous paths

[Theorems JS, JS2 and JS+](../../subagents/switch_REPORT.md). Run from this directory. Use Python 3.10+ and a C++17 compiler with signed 128-bit arithmetic. Keep assertions enabled. No solver is required.

```sh
work=$(mktemp -d)
(cd ../routing && timeout 880 sh run.sh) > "$work/stars"
timeout 5 diff -u ../routing/cover.txt "$work/stars"
timeout 20 python3 -B ../routing/verify.py > "$work/seeds"
timeout 5 diff -u ../routing/expected.txt "$work/seeds"
timeout 720 sh run.sh > "$work/hub"
timeout 5 diff -u cover.txt "$work/hub"
timeout 30 python3 -B verify.py > "$work/results"
timeout 5 diff -u expected.txt "$work/results"
timeout 15 python3 -B replay.py
timeout 15 python3 -B cuts.py
```

All diffs should be empty. The two final lines should be

```
28 compatible states, four forced hub states, unit minor
graphs 4096 unit at all blocks by minimum feedback size [(0, 543), (1, 1428), (2, 105)]
```

- The [routing checks](../routing/README.md) verify the rank-four seeds and both local stars. [hub.py](hub.py) uses the same seeds to generate the thirteen-edge graph. It compares endpoint enumeration to all binary solutions of the bounds.
- [run.sh](run.sh) checks both hub edge matroids with [sbo.cpp](../ngam/sbo.cpp), then runs the [JA checker](../adaptive/cover.cpp) in two edge orders. The [logs](cover.txt) must show no failed tests. These are two runs of one program. See [the arithmetic audit](../../subagents/adaptive_REPORT.md#finite-covering-and-arithmetic) and [the graphic negative control](../adaptive/README.md).
- [verify.py](verify.py) builds one and two modules. It enumerates every transfer subset of each partner, joining by equal block changes, then checks the bridge description, protection and local output sets. It computes the full counts and a degree-four witness in [expected.txt](expected.txt).
- [replay.py](replay.py) checks that witness independently with the standard library, using the physical gate indices. [cuts.py](cuts.py) checks the throughput criterion on four vertices. The all-degree conclusion uses the local covers and the proofs in the report. The finite checks do not enumerate split-rigid descendants.
