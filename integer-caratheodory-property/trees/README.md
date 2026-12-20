# Independent search by deleting repeated trees

This computation tests the affine form of ICP for rooted spanning out-arborescences. It uses an exact integer feasibility search over single trees, together with induction on smaller instances. It does not depend on the more general branching-forest argument.

## Results

No case remained unresolved. In these downward-closed ranges the reductions and exact tests together certify ICP for every digraph of the stated size. This computational argument alone has no implication beyond the bounds.

| Nonroots | Maximum k | Filtered matrices tested | Needed second pass | Unresolved |
|---:|---:|---:|---:|---:|
| 2 | 20 | 453 | 0 | 0 |
| 3 | 20 | 781,020 | 138 | 0 |
| 4 | 14 | 188,824,463 | 132 | 0 |
| 5 | 9 | 237,147,849 | 7 | 0 |
| 6 | 6 | 6,543,641 | 0 | 0 |
| **Total** | | **433,297,426** | **277** | **0** |

## Reproduction

Run in this directory with a C++17 compiler and assertions enabled.

```sh
clang++ -O3 -Wall -Wextra -std=c++17 search.cpp -o /tmp/icpsearch
/tmp/icpsearch 2 20 > n2.txt
/tmp/icpsearch 3 20 > n3.txt
/tmp/icpsearch 4 14 > n4.txt
/tmp/icpsearch 5 9 > n5.txt
/tmp/icpsearch 6 6 > n6.txt
```

Here n counts only nonroots. The root is vertex n. Rows of a weight matrix are indexed by child, columns by parent. Each row sums to k. Zero entries allow all subdigraphs. The printed fields have the following meanings.

- `rows` counts allowable weight vectors per child before cut and symmetry tests.
- `visited` counts complete weight matrices surviving the row-type ordering and cut tests.
- `filtered` counts those also surviving the outgoing-weight ordering and strong connectivity tests.
- `tree_checks` counts completed candidate trees checked over both passes, including possible repetitions.
- `second_pass` counts matrices for which no minimum-multiplicity arc could be exhausted this way.
- `unresolved` counts matrices for which neither pass found a sufficient inductive step. A positive count would require further investigation.

Both orderings only partially break symmetry, so counts can include isomorphic instances. The precise number of tree checks can depend on how the C++ library sorts ties in parent priority. All feasibility and endpoint tests use integers.

## Why the reduction works

Use the usual rooted arborescence description. For every nonempty set S of nonroots let

    s(S) = x(in S) − k = k(|S| − 1) − x(internal arcs of S).

Membership in kP requires nonnegative arc weights, incoming weight k at each nonroot, no arc entering the root, and all s(S) ≥ 0. For integer x this characterization also follows from [Edmonds' disjoint branchings theorem](https://onlinelibrary.wiley.com/doi/10.1002/jgt.23283) applied to the multigraph with x copies of each arc. The packing uses all arcs by counting indegrees.

Consider a counterexample minimal first in n, then in k, within the tested downward-closed range. We can assume a simple digraph after deleting loops and merging parallel arcs. To lift a solution after splitting one arc into two parallel copies, greedily allocate the old tree multiplicities using that arc to the two labels with the specified totals. At most one tree type splits. Projecting an affine dependence back to the old graph forces all coefficients zero except possibly opposite coefficients of the two split lifts. Those lifts differ, forcing these coefficients zero too. Iterate for more copies. With at most one nonroot the result is immediate.

1. **Fixed parent.** If one row has only one positive entry, contract its mandatory arc u→v, discarding loops. Every packed tree projects to a tree and each contracted tree with arc labels lifts by reinstating u→v, since all other arcs entering v have zero weight. Projection preserves independence of the lifts.
2. **Unit weight or slack.** In an integral packing a unit arc occurs in exactly one tree. Likewise if s(S)=1, exactly one tree has two arcs entering S, all others have one. Delete that tree and use induction on k. The removed tree lies outside the residual tight hyperplane, so adjoining it preserves affine independence. Together with the fixed-parent reduction, this settles k ≤ 3.
3. **Proper tight set with at least two vertices.** If s(S)=0 and 2 ≤ |S| < n, contract S on one side and take S with an artificial root representing its incoming arcs on the other. Retain the arc labels. Every packed tree has exactly one entry into S, so both projections belong to the relevant dilations, each with fewer nonroots. In the independent solutions obtained by induction, each tree of the internal problem has exactly one arc from the artificial root, by the total incoming count k. Couple the two solutions by their common entry label, as described below. Each pair glues to a rooted tree since the interior is rooted at the head of that label.
4. **Strong connectivity.** If the positive arcs induced by nonroots are not strongly connected, split into strongly connected components, replacing incoming arcs from other components by labeled arcs from a local root. A global packed tree projects to local rooted trees. Combining arbitrary local trees yields a global tree because any directed cycle would lie inside one component. Couple the component decompositions successively with no label constraint.

For either coupling, greedily match residual multiplicities between the two independent families within each common label (or all at once without constraints). The two totals agree for every label. Each positive match exhausts at least one endpoint. The support graph of pairs is thus a forest, since its earliest edge on any cycle would exhaust an endpoint incident to a later edge. Any affine dependence of the glued trees projects to zero coefficient sums at every endpoint by independence in both families. Stripping leaves forces every matched coefficient to vanish.

The program enforces the remaining constraints during row generation. It orders vertices by root weight, then by the sorted multiset of nonroot parent weights, then by total outgoing weight. These keys are invariant under relabeling and can always be sorted by a simultaneous permutation.

## Exact binary feasibility test

For each remaining x, seek a tree T for which the largest real t satisfying x − tT ∈ (k − t)P is a positive integer. The endpoint is the minimum of the following bounds.

- Every x(a) with a in T.
- Every s(S)/(T(in S) − 1) for which T(in S) > 1.

At such an endpoint, induction applies after deleting t copies of T. An arc or a cut is newly tight in the residual, and T violates that equality. This certifies affine independence of the extended family. No remaining matrix has t = k since every row has at least two possible parents.

For the first pass, set a to the least positive weight. For each arc of weight a, impose that the tree uses it. Enumerate binary parent choices y from positive support, one per child, excluding directed cycles. These choices give precisely rooted trees. The additional inequalities are

    a (y(in S) − 1) ≤ s(S)   for every nonempty S.

Any solution gives endpoint a. Inequalities with s(S) ≥ a(|S| − 1) hold automatically. The second pass drops the prescribed arc and enumerates all support trees until an integral positive endpoint is found, comparing ratios by cross multiplication.

### A failed greedy rule

At n=3 and k=14, take the following matrix with the root in the last column.

    0  7  7  0
    5  0  4  5
    5  0  0  9

Any tree containing the unique minimum arc 2→1 must take the root as parent of 2. According as 0 chooses parent 2 or 1, the cut of {0,1} or {0,2} has two entries in the tree and slack only 2. Four copies are impossible. In contrast the path root→1→0→2 has endpoint 5. This example rules out always exhausting a smallest arc by copies of a single tree.
