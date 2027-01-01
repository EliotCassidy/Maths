# A search for a counterexample outside the settled cases

**Status.** No failure of WUC was found, so there is no candidate for a failure of ICP. This is SAMPLING. Question 1 remains open.

- **EXACT.** The ten hardest saved instances were [rechecked](../code/hunt/README.md) with separate code. Each matroid is SBO and primitive at the stated point (see [cells](cells_REPORT.md)). Each certified point lies in an explicit saturated simplex. For the six nine-element pairs it is a rounded point next to the primitive one.
- **EXACT.** Six certified nine-element types are primitive at the centre $(\frac49,\dots,\frac49)$, with 94, 108, 105, 111, 112 and 115 bases (indices 22, 433, 254, 1012, 1110, 2104). Every labelling of a pair of them shares this point. So these are the cleanest open pairs on nine elements.

## What was searched

The search skips cases covered by earlier theorems. A walk over the simplices containing a point looks for one of index one. The smallest share of such simplices is given below. It also falls with the dimension for settled pairs, so small values are no warning sign.

| Family | Graphs or pairs / points | $\dim Q$ | Smallest share |
|---|---:|---|---:|
| $X_8,X_8^*,X_8,X_8^*$ | 70 / 25,000 | 10–13 | 0.011 |
| $X_8,X_8^*,AG(2,3),AG(2,3)^*$ | 21 / 7,800 | 14 | 0.006 |
| $X_8,X_8^*,X_8$ and uniform nodes | 430 / 80,000 | 7–13 | 0.012 |
| $X_8,X_8^*,Y_8$ | 1,400 / 427,000 | 7–11 | 0.021 |
| three $Y_8$, also with uniform nodes | 376 / 186,000 | 10–11 | 0.009 |
| $AG(2,3),AG(2,3)^*,Y_8$ | 633 / 194,000 | 7–12 | 0.015 |
| two open nine-element nodes, also with uniform nodes | 5,044 / 1,250,000 | 8–11 | 0.012 |
| open nine-element types against each other | 2,408 / 1,540,000 | 8 | 0.18 |
| ten elements, rank 4, pool of 1,030 | 607 / 265,000 | 9 | 0.14 |
| ten elements, rank 5, pool of 743 | 217 / 140,000 | 9 | 0.084 |

Counts are rounded from run summaries, and smaller families are left out. It is not known whether the ten-element pools lie outside the settled classes. The search programs are not stored. Only the certified instances are.

**Controls.** C10P, $M(K_4)$ against opposite pairs, [example 1](allpairs_REPORT.md#2-excluding-mk_4-is-not-enough) and $M(K_4)$ next to two $Y_8$ nodes were all reported as failures. For pairs of dense nine-element types there is no control that fails.

## Lessons

- Dense types are rarely primitive at a random point. Of 616 exact descents from open nine-element types, 593 ended in a series-parallel cell. On ten elements it was 134 of 139. A point where both matroids have such cells is settled. Descend exactly before testing.
- Lowering one rank value and repairing at random is not a valid test for being primitive.
- Measure the index in the full lattice and not in the lattice of the common bases. Otherwise the $M(K_4)$ failure is hidden.
- The paired form needs at least seven pairs, by [Theorem D6](alln_REPORT.md).
- $X_7$ is never primitive. The search suggested this, and it already follows from [weak](weak_REPORT.md): $B(X_7)$ is the union of $B(X_8)$ and a gammoid polytope.

## Not searched

The 1,310 open nine-element types against the 177 types that need $X_7$, $X_8$ or $Y_8$. Three or more nodes from $X_8,AG(2,3)$ and duals with few common bases.
