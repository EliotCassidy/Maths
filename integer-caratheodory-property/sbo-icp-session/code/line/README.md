# Midpoints and the three-component reduction

[Theorem 71 through Theorem 73](../../subagents/line_REPORT.md) are hand proofs. This is supplementary exact verification. Run here with Python 3.10+ without optimization and a C++17 compiler.

```sh
set -e
w=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$w/sbo"
timeout 90 python3 -B replay.py "$w/sbo" > "$w/results.txt"
timeout 5 diff -u results.txt "$w/results.txt"
```

[replay.py](replay.py) uses integer arithmetic. It imports the rank routines, controls and verifier wrapper from [seven/check.py](../seven/check.py). The [C++ verifier](../ngam/sbo.cpp) checks base exchange and seeks a strong ordering for every unordered pair of bases, testing every subset in both directions. The matroids of G are reconstructed from the rank bounds in [marked/seeds.json](../marked/seeds.json).

- The triangle test takes every noncollinear triple of points of the four by four by four integer grid, colors by the last coordinate modulo two and repeatedly bisects the first same-color pair until it finds a nonintegral midpoint. This illustrates the descent in §2. It does not impose a box bound on the theorem.
- The outside test takes all binary row bases of the indicated sizes and multiplicities up to column permutations. It keeps nonzero columns and full binary row rank. It tests both directions of the exact cofactor vector to reach either a triple or a double on a budget-two row. The closed test lists all small shape triples and checks elementary exchanges. A component with a+b greater than seven already exceeds the tested mass and rank cutoffs when combined with two nonempty components.
- The join test uses the merger input of [descent](../descent/README.md). It checks the marker, outside simplex, dimensions and both decompositions by enumeration. The test on G checks all proper nonempty subset rank bounds, the absence of a common zero vertex and the explicit certificate.
- The two negative controls from the previous replay are repeated. No counterexample to ICP is claimed.

Compare with [results.txt](results.txt).
