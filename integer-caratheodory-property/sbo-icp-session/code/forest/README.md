# Replay for Theorems 31 and 32

[Proof](../../subagents/forest_REPORT.md) and [recorded output](results.txt). Use Python 3.10+ without optimization, C++17 with 128-bit integers, Bash and GNU timeout. Run from this directory.

```sh
set -e
w=$(mktemp -d)
timeout 6000 bash replay.sh "$w" > "$w/output31"
timeout 5 diff -u results.txt "$w/output31"
```

This includes the [Theorem 30 replay](../star/README.md) and its prerequisites. With the verified scratch directory from that replay, run just the additional cases and checks as follows.

```sh
timeout 1050 bash replay.sh "$w" --reuse-star > "$w/output31"
timeout 5 diff -u results.txt "$w/output31"
```

## Computer-assisted part

The [filter](filter.py) reconstructs triples and five-sets from the rank-four nine-point census as in §10. It keeps at least two special groups with some star of two or more leaves. It tests all gaps involving ordinary rows and checks that every negative-gap component has the required form, independently allowing each orientation. The 192 retained lists must all pass the separate [integer proof-tree checker](../onenode/README.md). Numerical proposals can change tree sizes across builds. The type count and successful verification are essential. Two of these lists have three special groups and are included for Theorem 32.

## Local checks and example

The [audit](audit.py) is supplementary to the hand proof from ten points onward. To run it alone use a fresh scratch directory.

```sh
timeout 30 c++ -std=c++17 -O3 ../ngam/sbo.cpp -o "$w/sbo"
timeout 90 python3 -B audit.py "$w/sbo"
```

* Test the cancellation and repeated-label rules on every base of the four possible forward stars, up to relabeling, in rank five on ten elements.
* For ranks and coranks four through seven, enumerate possible rows violated by the two endpoint sets of §6. Even allowing any compatible choice of two rows with the necessary size and overlap, the pair S,T is forced. Check its intersection with every possible height-three J.
* Check the counting bounds through rank and corank 25 and the case with three different witnessing leaves and no common witness.
* Reconstruct the ten-point example from its inequalities. Check basis exchange in C++ and strong orderability for every pair of distinct bases by Python permutations and independent C++ backtracking. Both programs test both halves of each interior product level. A failing half needs only one obstructing pair. Check all cut ranks, the P7 minor and dimensions of the six special faces by integer operations.
