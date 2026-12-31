# Exact checks for whole-state removal

[Proof and hypotheses](../../subagents/whole_REPORT.md) · [Expected output](results.txt)

The report contains hand proofs. These supplementary tests use the Python 3.10+ standard library with assertions enabled. From this directory run

```sh
set -eu
out=$(timeout 5 mktemp -d)
timeout 90 python3 -B check.py >"$out/results.txt"
timeout 90 python3 -B middle.py >>"$out/results.txt"
timeout 5 diff -u results.txt "$out/results.txt"
```

[check.py](check.py) constructs all labelled rank-three matroids on six elements from their loops, parallel classes and simple lines. It verifies rank increments and diminishing returns. On a simple rank-three matroid the lines of size at least three intersect pairwise in at most one element, and those lines determine all ranks. On six points four three-point lines with this intersection property give the four triangles of the tetrahedron. Every point belongs to two lines, so the points correspond to the pairs of lines.

- Fix four labels of degree one at mass two. For every attainable integral private count, test the one-sided switch by listing bases. All six failed switches lie in labelled copies of the excluded matroid. Compute the maximum edge mass directly from the three matching intervals for the private count and independently by rank slacks, using exact fractions. The comparison includes nonunit obstructions.
- Test the cap choice on every ordered pair of half-integral triples through total eight with at most one fractional entry on each side and the required pairwise sum bounds. Enumerate intersections of two complete multipartite graphs through seven vertices.
- Check every perfect matching on the eight labels of the example by determinants on an explicit integer representation. Each individual edge is attained at its degree bound. Three matchings fail the coupled test.

[middle.py](middle.py) reconstructs all 68 labelled matroid ranks on four elements, adds the free symbol, and checks remaining caps zero to five. It tests the terminal coefficient range and all local mixed-state tests at removal mass one with residual mass one to three and every integral residual degree vector. The real pair is fixed by relabelling. The two orientations are covered by the same calculation. The output counts profiles for which unit tests, original feasibility bounds and the private count bound alone give a strictly smaller lower bound on the required private slack. The two A-list cases appear separately as `A` and `cap`. The latter tests truncation to remaining rank two. These local data need not be jointly realisable.

The checks establish no general conclusion by enumeration. The [negative controls](../line/README.md) and [full companion calculation](../companion/README.md) have separate replays.
