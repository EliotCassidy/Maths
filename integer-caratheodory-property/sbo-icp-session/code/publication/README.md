# Independent checks for the branching preprint

[Proof audit](../../subagents/publication_REPORT.md) · [Code](audit.py) · [Expected output](results.txt)

Run here with Python 3.10 or later and assertions enabled.

```sh
set -eu
out=$(timeout 5 mktemp)
timeout 120 python3 -B audit.py > "$out"
timeout 5 diff -u results.txt "$out"
```

The program uses only the standard library and integer arithmetic. It generates every input locally and imports no other project code. These are supplementary checks. No proof in the main paper depends on them.

## Theorem A

Take vertices 0, 1, 2 with bounds $(1,2,1)$. In order, the arcs are $01,21,21,12,02,20,10$. At vertex 1 the first two arcs form one parallel class and the third forms another. This makes the two copies of $21$ interchangeable in the graph but distinguishable in the matroid. At the other heads use uniform rank one.

* For the labelled configuration take profiles $(0,2,1),(1,1,1),(1,2,0),(0,2,1)$, including a repeated label type.
* For variable indegrees keep the first five arcs, homogenise each feasible set and enumerate all dummy subsets giving full indegrees in the enlarged graph.

Enumerate visible sets by local independence and the internal-arc inequalities in (1). Independently generate the entire binary forest test tree without the cut algorithm. For each visible column, try all contained forests and applicable dummy allocations. Compare decorations by dummy coordinates first, then yes decisions in preorder, then residual incidence in each forest layer. Each residual set here has at most one element, checked by assertion, so these rows determine all remaining weights. Repeat with the forest arc order reversed.

For rank $r$, encode the binary objective sequence with radix $(r+1)!+2$. With one binary objective column appended, each determinant of order $r+1$ has absolute value at most $(r+1)!$. By linearity in that column the first nonzero term determines the sign even after summing the geometric tail. This implements the lexicographic lower-face tests exactly, with height equal to minus the encoded score.

Project to $r$ independent coordinate positions and try every subset of $r$ columns. Fraction-free elimination skips singular subsets. Otherwise solve for the supporting linear form multiplied by the absolute determinant, then test every column against it. Each supporting set must have strict slack off the subset and absolute determinant one. A unit coordinate minor certifies saturation in the full ambient lattice since any integral vector in the span has integral projected coordinates. Every full-dimensional lower cell contains a tested independent subset.

| Instance | Decorations | Columns | Rank | Subsets per order | Lower simplices per order |
|---|---:|---:|---:|---:|---:|
| Prescribed profiles | 26 | 19 | 8 | 75,582 | 51 |
| Variable indegrees | 47 | 17 | 6 | 12,376 | 29 |

## Theorem 5.1

For every ordered pair of the 12 possible profiles with unit masses, enumerate all pairs of legal sets on the seven arcs. Form the set of all capacity vectors in $\{0,1,2\}^7$ dominating at least one pair. Test (7) by computing the local subset minima and all seven nonempty vertex cuts independently. The two decisions agree in 314,928 cases, of which 144,103 are feasible. This tests feasibility on the stated inputs. Cost optimality and the general integrality result require the proof.

## Proposition 6.1

On four elements numbered 0 through 3 take two units of $U_{2,4}$, one unit of the partition matroid choosing one from each of $\{0,1\},\{2,3\}$, and one unit of rank one with element 1 a loop. Enumerate base sums in each layer. The 228 distinct layer allocations give 67 aggregate vectors, with 47 admitting multiple allocations. For each aggregate, compute the successive increases using all $2^{12}$ subsets in (9). Compare with the direct lexicographic maximum in layer order, reversed order and element order. All 201 comparisons agree. This checks the update formula. The complexity bound uses general submodular minimisation in place of enumerating subsets.
