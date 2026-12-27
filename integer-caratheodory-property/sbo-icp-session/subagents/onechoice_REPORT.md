# A rank test for cutting a gammoid partner

## Summary

- **PROVED, Theorem H1.** Let M be a direct sum of SBO matroids each of rank or corank at most three, and G a gammoid of equal rank. Suppose there is a recursive binary splitting of the summands down to singletons. At each split, for at least one of its two children C (the union of the ground sets of its leaves), require
  ```
  r_G(C) ≤ r_M(C) + 1    or    r_G(E−C) ≤ r_M(E−C) + 1.
  ```
  Ranks here are in the **original** matroids. Then the common bases have a WUC, hence affine ICP in every degree. Arbitrarily many additional gammoid summands are allowed as leaves.
- **PROVED special case.** Against a capacity-one partition, one can take arbitrarily many rank-three SBO summands with two internal blocks each and **one arbitrary rank-three SBO summand**. A block internal to a summand lies wholly in it. There is no bound on the number of shared blocks per summand. In particular three summands need not have a cut with at most two crossing blocks or a summand meeting at most four blocks.
- **EXACT.** The three-plane examples have 1,190 common bases for a partition and 13,848 for a transversal with a three-circuit. The Hall cut was also tested on 32,768 small graphs. The proof does not depend on these counts or on the two-summand solver.
- **OPEN.** A cut carrying two or more units in both orientations need not pass the test. The general SBO question remains open.

## 1. The matching formulation

Use a bipartite graph with required left vertices L, required right vertices D and optional right vertices E called ports. Keep all labelled edge coordinates. A full matching covers L and D and therefore covers r = |L|−|D| ports. We consider both unrestricted full matchings and those for which the covered ports form a base of M. Ignore infeasible instances.

Any gammoid G of rank r can be represented so that its bases are exactly the port sets of unrestricted full matchings. Here are details from the [matching proof](../../matroids/rank_three_network.md). Take a directed linkage presentation with r terminal sinks, appending r new sinks reachable from each old terminal if necessary. Represent each digraph vertex by a required left vertex. Each nonsink has a required right copy adjacent to its own left copy and the left copies of its out-neighbours. Each ground element has a port adjacent to its own left copy. A linkage starting at a base gives a matching by using the ports at the starts, matching each path vertex to its successor via the right copy, and matching unused vertices to themselves. Conversely the selected arcs outside self-matches and directed cycles give the linkage. This also proves SBO for G directly. Between two such matchings the alternating paths join ports selected by opposite matchings, because all ports are on the same side. Any subset of the paths can be flipped in both matchings. Fixing common ports gives a strong base ordering.

We prove WUC in edge space. To project to port degrees, choose a vertex of the fibre at the desired degrees. The fibre is the nonnegative bipartite edge system with fixed degrees by matroid intersection on the edges. One matroid is the left partition, the other is a direct sum of required right blocks and M with each port replaced by parallel copies on its edges. The right constraints depend only on degrees. At the fibre vertex the positive edges form a forest even for fractional margins, since alternating around a cycle would give a two-sided perturbation. On its minimal face the other edges vanish, so leaf subtraction expresses every retained edge integrally and affinely in port degrees. Thus a saturated simplex there projects to a saturated simplex. Apply the integral inverse to a homogenized integral image to recover integrality of coefficients, and use the same argument for zero relations.

For the single-leaf case we use the one-summand matching proof of [O §2.1](oct_REPORT.md) with the long-line extension in [L §§1–2](long_REPORT.md) and the [hand verification through six ports](four_REPORT.md). It works in arbitrary matching graphs with prescribed edge coordinates. Merge parallel ports retaining the labels on the edges. For rank at most two use the absorption there. For rank three the one-sided argument uses the lower bound seven only, so no small-core classification or solver is needed.

For corank at most three make all ports required, adding a new left leaf at each to record nonuse. Reverse sides and put the dual matroid on these new ports. The new edge bits are one minus the old degrees. This integral affine isomorphism preserves WUC. The dual is SBO by using the inverse bijection on the differences and fixing the common part. If the leaf itself is a gammoid, join a reflected matching presentation of it to the old graph by edges between corresponding ports, making both copies required. Each joining edge records that both old ports are unused. Perfect matchings have WUC by the minimum-edge induction of O §2.1. In a fibre over the old edges, the joining edges are fixed and the other hidden positive edges form a forest at a fibre vertex. The same leaf argument projects the cover.

## 2. Cutting the graph (PROVED)

Partition the current ports as A and B along a direct sum of ranks a and b. In the **unrestricted** full matchings assume that the minimum number of covered A ports is at least a−1. Feasibility with M bounds this minimum above by a. We show how to split into two smaller graphs, one with each set of ports. Besides giving a gluing rule, the construction ensures the following property.

> Every unrestricted full matching in either resulting graph extends, in its covered port set, to an unrestricted full matching of the parent graph.

First normalize the ports. For each old port make it required and add a left vertex adjacent to it and a fresh port of the same name. The fresh port is covered exactly when the original port was used. Both new edge bits are integral affine in the old edges, giving a bijection for both kinds of matchings. Use L,D for the normalized required sets.

Delete the fresh A ports temporarily. The maximum matching size into D ∪ B is |L| minus the minimum number of A ports covered before deletion. To see the reverse inequality to the immediate restriction bound, start with the right vertices D, independent in the transversal matroid of right vertices matchable to L. Extend first to a basis in D ∪ B, then to a full basis using A. It has size |L| by feasibility and covers D.

By the deficiency form of Hall's theorem there is X ⊆ L with
```
|X| − |N(X) ∩ (D ∪ B)| = a−h,     h ∈ {0,1},
```
where a−h is that minimum. Include in X all new left vertices of A, since adding each brings at most one neighbour after deletion. Exclude all new left vertices of B, since removing each loses at least its private neighbour. Neither operation decreases deficiency, which is already maximal. Put Y = N(X) ∩ D. Thus X sees only A and Y, and no left vertex outside X sees A.

Any full matching selecting a of A and b of B covers exactly |X|−a = |Y|−h vertices of Y from X. Exactly h edges enter Y from outside X. For h = 0 delete those outside-to-Y edges and use a product. For h = 1 form two graphs.

1. Inside, keep X, Y, A and their internal edges. Add a required left vertex with one edge to each y in Y.
2. Outside, keep L−X, D−Y, B and their internal edges. Redirect all edges entering Y from outside to one new required right vertex, preserving their labels, including the original endpoint y.

Full matchings inside and outside respectively cover a and b ports by counting. The state is y, the endpoint chosen by the new left vertex inside and the label on the redirected edge outside. **Discard states which do not occur in unrestricted full matchings on both sides**, deleting the corresponding auxiliary and redirected edges. This preserves all constrained parent matchings. It also proves the extension property, since any remaining state has an unrestricted witness on the other side. For the product use any opposite witness. A compatible pair combines by deleting the auxiliary edge and restoring the redirected endpoint. Membership in M separates across the two sides.

Project a constrained point to the two graphs using any representation by constrained full matchings. The new inside bit at y is the sum of the corresponding redirected edge coordinates. Thus in any two saturated representations of the projected points the masses agree for every state. Within each state pair the weights greedily, exhausting one endpoint at each step. This gives a forest of pairs, because the first edge placed on a putative cycle exhausted one endpoint. All matched pairs glue. An integral homogenized image in the parent gives integral images on both sides by the projection formulas. Side saturation gives integral incident totals. Removing leaves of the forest gives integral pair coefficients, and similarly zero coefficients for a zero relation. This proves WUC in the parent. Products use a single state.

## 3. Recursion

In the root graph the maximum number of covered ports of C over unrestricted full matchings is r_G(C), by basis extension. The minimum is r−r_G(E−C). Thus the theorem's test puts **either** an upper bound r_M(C)+1 **or** a lower bound r_M(C)−1 on this count. By the extension property these bounds remain true in a descendant containing C. At its split the total number covered is the rank of the current summands. A lower bound gives §2 with A = C. An upper bound gives §2 with A the other child, by subtraction from the current total. This is why the test can use the original ranks even after internal edges have changed.

Induct from the leaves using §2 and project as in §1. A saturated simplex through an integral target divided by its degree gives an independent integral decomposition on multiplying back. This proves H1. ∎

**Consequences.** One can successively split off individual summands passing either bound, leaving one unrestricted leaf of a permitted type. In a capacity-one partition r_G(C) counts incident blocks and r−r_G(E−C) counts internal blocks. For rank three the tests become at most four incident blocks or at least two internal blocks. The latter test removes a summand selecting just one shared block if there are exactly two internal blocks. Equivalently, merge its shared portions locally and represent its choice in the remaining graph by a required right vertex with an edge to each possible shared block. In particular, two such summands and a third arbitrary rank-three SBO summand are covered regardless of how many blocks touch each.

The rank test also applies after opening a tree of 2-sums into a direct sum, appending a rank-one pair of glue elements to the gammoid for each tree edge. These are disjoint matching components. Recover glue bits integrally by the rank equations from the leaves inward. SBO follows by splicing the two bijections at each glue pair as in [O2](oct_REPORT.md). The same proof applies to a cover of the partner by gammoid base polytopes contained in its own, since the rank upper bounds pass to every cell and its bases are bases of the partner.

## 4. Checks and limits

**EXACT.** [star.py](../code/onechoice/star.py) uses three copies of AG(2,3) on consecutive nine-point intervals, with local labels 0 through 8. The first two each have internal blocks {0,1} and {2,3}. The five other blocks each contain one remaining point of each of these two planes and the points of the third plane with a given residue modulo five. Every cut separating one plane from the other two has five crossing blocks. The incident block counts are 7,7,5. Replacing the first two planes by required vertices leaves 96 matchings. Expanding them gives exactly the 1,190 common bases of dimension 16. **SAMPLING** of 100 compatible targets verified the two successive forest gluings by exact coordinate sums and integer elimination on the homogenized support.

**EXACT.** [hall.py](../code/onechoice/hall.py) changes the five shared blocks to five slots indexed cyclically. A point previously in slot i can use i or i+1. Three points offering the same two slots form a circuit, excluding a capacity-one partition. Each of the first two complements has rank seven by exact matching, so H1 applies. The two enumerations by direct slot feasibility and substitution agree on all 13,848 common bases, of dimension 20. Both examples use the same plane, checked by exchange and SBO on all pairs in star.py. Direct sums preserve SBO and the matching proof in §1 verifies SBO for both partners. The affine plane is a non-gammoid restriction as in [O §1](oct_REPORT.md).

**EXACT small control.** The same script enumerates all simple bipartite graphs with three required left vertices, one required right vertex and two pairs of right ports. Require one port in each pair. Among 32,768 graphs there are 9,774 feasible with h = 0 and 15,309 with h = 1 for the first pair. It recomputes the deficiency and compares the glued matching sets to direct enumeration, retaining the original boundary labels.

For the graphic control the single-leaf proof would require SBO of the six-point restriction, which fails. The ten-vertex binary polytope supplies no matching representation with the stated port hypotheses. Neither IDP nor an assumption about agreement of higher-dimensional state weights enters the proof. When h ≥ 2 the incoming set can have different distributions with the same individual edge margins. The forest gluing in §2 supplies no argument in that case.
