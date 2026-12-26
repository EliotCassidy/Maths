# Rank-three summands with arbitrarily long lines

## Summary

- **COMPUTER-ASSISTED, Theorem L.** The direct sum and the 2-sum of any two **simple** rank-three SBO matroids have a weak unimodular cover against every capacity-one partition of matching rank. Thus they have affine ICP in every degree. This removes the line-size bound from Theorem O. Z3 and cvc5 checked the same eight new systems.
- **PROVED, cut reduction.** Direct sums with any number of summands can be split recursively across cuts crossed by at most two blocks, without modifying the summands. In particular one may stop at groups of one or two simple rank-three SBO summands. There is also an extension to parallel classes contained in individual blocks.
- **OPEN.** The argument here does not settle parallel classes spanning several blocks, three summands without a suitable cut, or general SBO pairs.

## 1. Induction and reductions

Read this with [Theorem O](oct_REPORT.md), especially §§2.1–2.2. We give all changes. The 2-sum follows from the direct sum by reinstating the two glue elements as one block. Their values are recovered by subtracting the retained sum in each summand from three. This integral affine inverse preserves saturation. Strong base orderings combine and splice as in O2. The partition uses the blockwise bijection.

A long line is a rank-two flat of size at least three. In a simple rank-three matroid the polytope is described by the boxes, total three and x(H) ≤ 2 for each long line H. A triple is forbidden exactly when it lies on a long line. The proof uses the exclusion of four lines with six distinct pairwise intersections. The six intersections give a rank-three restriction whose four distinguished triples correspond to stars of the complete graph on four vertices. There is no further forbidden triple on these six points, since some two of any three edges share a vertex, and the line through their points contains just the three incident edges among the six. This restriction fails SBO by the six-point enumeration in [local.py](../code/oct/local.py), whereas an SBO bijection restricts to minors. This is precisely where the graphic control is excluded.

Use the matching reductions of O §2.1. Deleting a zero port, contracting a full port, replacing a tight line by its rank-two restriction and rank-one contraction, and absorbing rank at most two work verbatim. So does deleting a private point, meaning a point lying on at most one long line, via the matching lift. If there is a unique such line H through i, take S = H−i. A pair J cannot be completed by i exactly when its closure contains S, since S spans H. With no such line take all remaining points, handling a coloop as a full port. The same fibre-vertex argument recovers the added edges integrally on the minimal face and hence projects a saturated simplex. Call a summand removable if these private-point reductions alone, allowing coloops and rank at most two, can eliminate it completely. When eliminating a removable summand, finish its elimination in the graph before treating the other summand.

On at most seven points, if every point is on at least two long lines and one line has h points, each point of that line needs a second line using a distinct pair outside it. Thus h ≤ binom(n−h,2), excluding h ≥ 4. The small-core enumeration of O now applies. A nonremovable summand has at least seven points and on seven points must be P, the five-line matroid with triples 012,036,156,246,345. Here and below a line list uses the point labels as digits.

Normalize the least varying bit to weight 1, so the total mass k is real. For a single remaining summand in a matching graph use all varying edges, port degrees and their complements, minimizing first ports and then minimal face dimension in a failure. The path argument of O gives k ≥ 3 (otherwise all varying paths pair ports and six ports suffice). In the original two-summand partition problem minimize ground size then minimal face dimension. A zero coordinate can be deleted. A full coordinate or tight line reduces one summand to ranks at most two. We may assume both summands are nonremovable, there are at least 14 elements in six blocks, all blocks have at least two elements, and a lightest element f has weight 1. Here also k ≥ 3 and every port degree lies in [1,k−1].

For each line H put
```
s_H = 2k − w(H),    D_H = 2 − s_H.
```
Critical means D_H > 0. Eligibility prescribes the light bit and respects fixed bits as in O. In a convex representation scaled by k the eligible mass is 1. Its line counts dominate D because the rest has mass k−1. Conversely removing an eligible mass of 1 with this domination respects all residual inequalities, including the boxes by the minimum choice. A single such base, or a mixture of two with equality on a line where their counts differ by one, suffices. The light bit and in the second case the line slack vanish on the residual face and have evaluation determinant ±1 on the removed vertices. This proves saturation and independence by induction as in O.

## 2. Geometry of several critical lines (PROVED)

For critical lines A,B in one nonremovable summand and O the points outside both,
```
4 > s_A + s_B = k + w(O) − w(A ∩ B).
```
If disjoint they must exhaust the ground set of that summand. All points then are private. If they meet at p, put A' = A−p and B' = B−p. Each outside point x is on at most one line meeting both A' and B', since two would give the forbidden four lines with A,B. If there is only one outside point, every other long line besides A,B must pass through it and meet both arms. Thus this point is private and can be removed, after which the union of two lines is removable (delete private points on the arms first). The case of no outside points is the same. Therefore
```
|O| = 2,    2 ≤ w(O) < 3,    k−2 < w(p) ≤ k−1,
0 < D_A,D_B < 1,    D_A+D_B ≤ 1.
```
Indeed the upper bound on w(p) gives w(O)<3 and the lower bound on w(O) gives s_A+s_B≥3. No base misses two critical lines.

Three critical lines force seven points. If concurrent each arm fits in the two points outside the other two lines, and has at least two points. If nonconcurrent let z be the number of points outside all three. Each line has two intersection points and 2−z private-to-the-triangle points, so z ≤ 1. With z = 0 the three intersection points each weigh more than k−2, and the six other points each weigh at least one, exceeding total 3k. With z = 1 there are seven points. Hence in either possible case the matroid is P.

**One side with critical lines.** This includes the matching problem after the other summand is removed. With at most one demand take a maximizer. Otherwise either one eligible choice hits all lines or there are eligible choices missing distinct A,B. If a cross count is one, mix with its demand as coefficient as in O. If both are two the sets are two B' points and x in O versus two A' points and y in O. Use the alternating paths of the matching graph, or in the two-summand partition case the partition bijection joined with an SBO bijection on the other summand. A flip replacing x by an A' point works. Otherwise two individual flips would both fail only if two distinct lines through x met both arms. This is impossible by the four-line exclusion. A successful flip hits A once, giving the mixture or a single choice. Thus the matching reductions invoked in §1 do close the one-summand case.

## 3. Finite assertion for both sides (COMPUTER-ASSISTED)

Both sides now have a critical line. Classify them by the number of critical lines as S (one), D (two), P (at least three). In P/P we already have Theorem O. Here is the full abstraction used by [long.py](../code/long/long.py) for all other cases.

Assign the block of f index 0. Each local table records a set of three distinct blocks and the vector of their possible counts on relevant lines. The side containing f must select it and the other side cannot use block 0. Every block has mass k and each side mass 3k. Table entries take the disjunction over possible selections with that vector. A P side is listed explicitly as in O, with all five demands and at least three positive. We can relabel its points independently.

On S and D sides group the points as follows.

| type | groups | demands |
|---|---|---|
| S | H, complement of H | H |
| D | p, x, y, A', B' where O = {x,y} | A, B |

Record only the mass of each group within each block. This is zero or at least one. For the forced side flag the group of f. Its mass in block 0 is one or at least two. The available choice in that block is just f with mass one. The singleton groups on D occupy one block each with the weight bounds of §2. Order the five unforced blocks by the binary mask of groups present on the first side, or by first occurrence for P. No ordering of the other side is required.

For every allocation to three distinct available blocks try each group choice. Discard nonexistent choices, repetitions of singleton groups and counts above two. A count of two on a critical line guarantees a base since the third point is outside the line. For all other choices introduce a flag saying that the three available groups are **blocked**, meaning no selection gives a base. The following restrictions suffice.

1. For a blocked pattern all points in those three groups within the specified blocks lie on one noncritical long line. Indeed one point from each of two groups fixes a line, and varying each choice in turn proves the assertion. The groups are disjoint because the matroid is simple and the blocks distinct. Hence their total mass is at most 2k−2. A group on a critical line contributes at most k−1, since the noncritical line meets that line in at most one point. Use only mass one for the restricted choice in block 0.
2. On S, two blocked patterns sharing two identical group/block choices must be on the same line. Their union weighs at most 2k−2 and cannot use two different H groups in distinct blocks. These conditions can be added as needed.
3. On D, for each x or y at most one pattern using that point and both arms is blocked. There is at most one such line through the point by §2. Its two arm intersections are unique, and in a simple matroid each belongs to one block.

These are necessary conditions only. Every actual instance has an exact table by setting precisely the flags described above. Allowing extra models is safe because we refute the entire relaxation. A first relaxation without the shared-line inequalities produced spurious failures, including a proposed two-by-two count diagonal that violated those inequalities.

Join the tables on complementary blocks. For each available row r of the resulting table demand that r fails to dominate D. For any two available rows r,q with r_i−q_i = 1 exclude the conjunction
```
0 < λ = D_i−q_i < 1,     q + λ(r−q) ≥ D.
```
Enforce also that if D_i exceeds an integer b then some available row has count greater than b there, by fractional feasibility. These clauses exclude exactly the indicated removals or impossible demands. As in O only a subset of the clauses need be generated to prove infeasibility. No discrete bound on k is used. Each job requires a feasible initial abstraction and final UNSAT.

| job | ssl | dsl | dsr | ddl | pdl | pdr | psl | psr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| refinement rounds | 20 | 16 | 16 | 8 | 85 | 40 | 60 | 38 |
| Z3 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT |
| cvc5 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT |

The final letter says which side contains f. Equal types can exchange sides. The two solvers share the encoding, and cvc5 gets the input clauses without Z3's learned facts. Thus §1 always gives the induction step. This proves Theorem L. ∎

## 4. Several summands and local parallel classes (PROVED)

**Cut lemma.** Let the first matroid be a direct sum across a cut and the second a capacity-one partition. At most two blocks may cross the cut. When each side takes exactly one element of two crossing blocks, on each side merge their portions into a single block. Otherwise take the product reduction below. If the two resulting pairs have WUC, so does the original. No SBO hypothesis is needed.

*Proof.* If there are no crossing blocks use a product. For one or two crossing blocks the number of selected crossing elements on each side equals its rank minus the number of internal blocks, hence is fixed. If all go to one side, delete the unused portions on the other, leaving the original crossing blocks on the selecting side. This gives another product (or an empty instance). In particular this covers one crossing block. Otherwise there are two crossing blocks with one selection per side, precisely the merged case. For any point project to the two sides. In each saturated decomposition the mass selecting the first block is its coordinate sum on that side. These masses are complementary. Greedily match opposite choices, always exhausting at least one endpoint. This gives a forest of pairs and each union is a common base. For any integral homogenized image, saturation on each side makes all incident sums integral. Leaf removal gives the individual coefficients integrally, and the same argument gives independence. Products use a single matching group. ∎

The lemma can be iterated, testing cuts on the **current** blocks. If a count is extreme, delete zero coordinates and use the restriction provided it retains rank (otherwise empty). In particular it suffices to reach leaves consisting of one or two simple rank-three SBO summands by these cuts. This allows unbounded rank and arbitrary interactions within each leaf. Equivalently, one can restore glue points in a tree of 2-sums as paired blocks before testing the cut rule. Recover glue bits integrally, eliminating leaves successively by the rank equations.

**Parallel copies inside blocks.** If the members of each parallel class are in one block, keep one representative with coordinate their sum. The collapsed and original common bases correspond by arbitrary choices of a copy when the representative is used. In a saturated simplex for the collapsed point, match the weights on bases using the representative to the desired copy weights by a forest. Integral images give integral base totals by collapse and integral copy totals directly, proving saturation as above. Repeat for all classes. This also applies at any intermediate leaf where block merging has made the classes local.

**EXACT example and SAMPLING of points.** In [cuts.py](../code/long/cuts.py) take two affine planes and a rank-three matroid on eight points with long lines 0123,045,146,257,367. The program checks exchange and SBO on all pairs for both kinds of summand. The first plane splits off across two blocks. The other leaf has an affine plane and a four-point line in the other summand. The 26-point example has 1,068 common bases and dimension 15. All common bases were recovered by the cut. At 100 sampled targets the resulting supports were checked by exact integer elimination. The all-point conclusion uses the theorem. The plane restriction certifies a non-gammoid as in [oct_REPORT](oct_REPORT.md).

**Limits and controls.** K₄ violates the four-line exclusion. The ten-vertex binary example has no such rank and block description. Neither IDP nor the equal-state-weight conjecture from the previous report is used. For copies across blocks two distinct group choices may specify the very same simplified point, and the blocked-line inference in §3 then needs additional conditions. An arbitrary cut with three crossing blocks need not permit the merging in §4. The full SBO question remains open.
