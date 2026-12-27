# Two arbitrary rank-three SBO summands

## Summary

- **Theorem R (COMPUTER-ASSISTED).** Let L and R be any two rank-three strongly base orderable matroids on disjoint ground sets. Against any partition into six capacity-one blocks, the common bases of L ⊕ R have a weak unimodular cover (WUC). The corresponding result holds for their 2-sum against five blocks. Thus affine ICP holds in every degree. Line lengths, parallel multiplicities and the placement of parallel copies across blocks are unrestricted.
- **Consequence (COMPUTER-ASSISTED).** In the [cut lemma](long_REPORT.md#4-several-summands-and-local-parallel-classes-proved) and the [four-block reduction](four_REPORT.md) one may now stop at **two arbitrary** rank-three SBO summands in each piece. This includes trees of 2-sums after restoring glue pairs as blocks.
- **OPEN.** Three or more summands with no applicable reduction and the general Gijswijt–Regts question remain unresolved. No counterexample to WUC or ICP is claimed.

The new issue is that choosing from different blocks need not give different points of the simplification. We prescribe either a particular copy or the omission of a whole class, then track when two choices can only give the same point.

## 1. Reduction to a demand problem

Use [Theorem O §2.1](oct_REPORT.md) and [Theorem L §§1–2](long_REPORT.md). We give the changes and detail how the matching arguments apply. All polytope points can be real. We may assume feasibility. Delete loops. A **port** is a point of the simplification, representing a whole parallel class. An element is an edge from its block to its port. Its coordinate is retained. The simplification is an SBO restriction. By the matroid intersection theorem the polytope is described by

1. nonnegative edge values summing to one in each block,
2. port degrees at most one and of total three in each summand,
3. degree sum at most two on each long line (rank-two flat with at least three ports).

Indeed these are the partition and rank inequalities after collecting parallel classes. Multiple edges between the same port and block can be merged, then restored by the forest argument of L §4. Explicitly, match the weights on bases selecting the merged edge to the prescribed weights of its copies, exhausting one endpoint at each step. The support is a forest. Projection recovers integral incident sums at base vertices by saturation and individual coordinates give them at copy vertices. Leaf elimination gives integral edge coefficients, and gives zero coefficients for a zero relation.

Suppose there is a failed point, minimizing ground size, then dimension of its minimal face. There are no zero edges, by deletion. A full port can be required and contracted, leaving rank two. A tight long line splits the port matroid on the face into the rank-two restriction and rank-one contraction. These lower ranks are absorbed as required matching vertices by O §2.1. The operations take place on **ports**, leaving the original edges incident with them available, so a full port need not have a full edge. This leaves the one-summand matching theorem of L §§1–2. In that proof the graph allows arbitrary incidences at a port. Hidden edges of each lift are integral affine in the retained coordinates on the minimal face of a fibre vertex, as proved in O §2.1.

Call a simplification removable if successive deletions of points on at most one long line, allowing coloop contractions and absorption of ranks at most two, can eliminate it. The private-point lift of L §1 uses only the old degrees and works with all incident edges. Thus either removable side can be eliminated completely before treating the other by the one-summand theorem. We can assume both sides nonremovable. By the line-size argument of L §1 and the enumeration of O §2.1 each has at least seven ports, and on seven it is necessarily the matroid P with long lines in this order

    012, 036, 156, 246, 345.

For clarity, after private-point deletions stop, each point on an h-point long line needs a second line using a distinct pair outside, so h ≤ binom(n−h,2). For n ≤ 7 this leaves triples only. [local.py](../code/oct/local.py) enumerates all systems of such triples meeting pairwise in at most one point, tests every exchange bijection as needed and compares the survivors with the entire orbit of P. The counts at n = 6 and 7 are 0 and 420 surviving labelled systems. The hand argument of [four_REPORT](four_REPORT.md) suffices up to six.

Let m be the minimum of all edge values and all unused port capacities. These are positive. Scale by 1/m, writing k = 1/m and w for the scaled values. Some block has at least three edges since there are at least fourteen ports. Thus k ≥ 3. Every positive edge weighs at least one, and every port weighs between 1 and k−1. Choose a bit f attaining m before scaling, either an edge indicator or one minus a port degree. Call a base eligible when f = 1. In a convex representation scaled to mass k the eligible bases have total mass exactly one.

For each long line H set
```
s_H = 2k − w(H),     D_H = 2 − s_H.
```
A line is critical when D_H > 0. The eligible mass fractionally dominates D in line counts because the rest has mass k−1. Conversely removing any unit of eligible mass dominating D gives a feasible remainder after division by k−1. Edge nonnegativity and port upper bounds follow from the minimum choice, and the demands give exactly the line inequalities. We seek either

- a single eligible common base dominating D, or
- two eligible common bases with a positive mixture dominating D and attaining equality on a line where their counts differ by one.

In both cases f vanishes on the remainder, so the minimal face dimension drops. In the second case the line slack vanishes there too. The evaluations of f and, when needed, the slack on the removed vertices have determinant ±1. Applying these homogenized integer functions to an integral image recovers the removed coefficients integrally. Subtraction and the induction hypothesis give saturation, and the same recovery at zero gives independence.

## 2. Geometry and eligibility (PROVED)

For two critical lines A,B on one side write O for the outside of their union. As in L §2,
```
4 > s_A + s_B = k + w(O) − w(A ∩ B).
```
The four-line exclusion used there holds on the simplification. Four lines with six distinct pairwise intersections give the six-point non-SBO restriction of [four_REPORT](four_REPORT.md). Disjoint critical lines would exhaust the side and make it removable. For intersecting lines write p for their intersection and a,b for the two arms A−p,B−p. Each outside point can lie on at most one line meeting both arms, by the four-line exclusion. With at most one outside point that point is private if present, and the union of the two lines is removable. Consequently
```
O = {x,y},      2 ≤ w(O) < 3,      k−2 < w(p) ≤ k−1,
k−1 < w(a), w(b) < k,              D_A + D_B ≤ 1.
```
The strict upper bounds on arm weights follow for example from w(a) = 3k−w(B)−w(O). Both outside points have a single edge each. A port of weight k−1 must be p, since each arm has at least two ports and each outside point weighs less than two. In particular an omission on this side prescribes the intersection of **every** critical pair.

Three critical lines force P by L §2. For concurrent lines each arm consists of the two points outside the other two. For a triangle with z points outside all three, each line has 2−z points besides its two intersections, so z ≤ 1. At z = 0 the three intersections weigh more than 3(k−2) altogether, and the remaining six points give a contradiction. At z = 1 there are seven points.

If only one side has critical lines, a single demand is handled by a maximizer. With at least two, each demand is less than one and no base misses two lines. Either a single eligible base meets all lines or there are eligible bases U,V missing distinct A,B by fractional feasibility. If V meets A once, take it with mass D_A and U with mass 1−D_A. The sum bound handles B. The reversed case works too. Otherwise U uses two b ports and one outside point x, and V uses two a ports and an outside point.

To flip between them, join U to V within blocks, return from V to U by an SBO bijection on the other summand, and also return at each shared port on this side, even if its two copies differ. This partitions the arrows into cycles and paths between the two port differences. A path flip preserves all blocks, the other base and every shared port. A prescribed edge is fixed in a cycle and a prescribed omitted port stays absent. If x can be replaced by an a port this gives a base meeting A once. Otherwise the two flips replacing a b by an a cannot both fail, since the two resulting lines through x would meet both arms in distinct points. This includes the case of a shared outside port. The successful flip gives either a single solution or the preceding mixture with U. This completes the one-sided step.

## 3. Finite encoding for two active sides (COMPUTER-ASSISTED)

[marked.py](../code/multi/marked.py) uses quantifier-free linear real arithmetic. No bound on k or the total number of ports is imposed. Each side is S (one critical line), D (two) or P (at least three). Encode a table indexed by a three-block subset J and the counts on the recorded lines. The entry is true if some eligible local selection has these counts on exactly J. The tables join by complementary subsets. On inclusion the forced edge is in block zero and the other side cannot use that block. On omission all six blocks are unrestricted. The two sides have weight 3k each and each block has weight k. Nonzero masses in any cell are at least one. After the side labels are fixed, order the free blocks by the binary mask of occupied groups on the first side.

### P

Keep all seven ports with one mass per port per block. Record all five line counts, including noncritical ones. Enumerate all bases and their assignments to distinct blocks with positive entries, respecting inclusion in block zero or avoiding the omitted port. The five demands are strictly below two, and each critical pair satisfies §2, including the single-block support of each outside port.

Lines 1,2,3 in the zero-based list are spokes through 6. Lines 0,4 are disjoint transversals, so at most one is critical. We can permute the spokes and interchange transversals independently. Require spokes 1,2 critical, at least one of 0,3 critical, and 4 noncritical. Order the two critical spokes by decreasing demand, and all three when all are critical. In the latter case each arm weighs less than three by considering the other two spokes, so 3k < k−1+9 and k < 4. On omission the forced port must be 6 by §2 and no transversal can be critical.

### S and D

Use groups H and its complement on S. On D use p,x,y,a,b in that order. Order x,y and independently a,b by increasing weight. On the forced side separate **all** edges at the prescribed port into a vector G and flag its group. On inclusion G has first entry one and total at most k−1. Only that first edge is available from G. On omission G has total k−1 and none of it is available. If this is D the omitted port is p. For either prescription the matrix W records the remaining mass in each group and block. The weights for demands include G in its own group.

For eligible choices a cell means the set of available ports in a group and block. On inclusion in block zero only the prescribed singleton is available. Everywhere else W gives the available mass. In upper bounds on lines containing the prescribed singleton we may count **all** of G because the other cells exclude that port.

For a nonsingleton group, two nonempty cells of that group in different free blocks are in conflict if both offer only the same port. This is transitive on nonempty cells, and all cells in a nontrivial conflict class together weigh at most k−1. The distinguished cell in block zero on inclusion cannot conflict. In a proposed selection discard empty cells, conflicts, repetitions of p,x,y and counts above two. A count of two on a critical line now guarantees a base. The two cells on it admit distinct representatives and any representative of the third cell is off the line.

**Remaining D choices.** Up to order the types are pxy, xya, xyb, xab and yab. The line through x,y contains at most one further port. Indeed it meets each arm in at most one point. If it met both, neither x nor y could be on another long line by the four-line exclusion, making the side removable. If it contains p it cannot meet an arm. Besides the line xy there is at most one line through x meeting both arms, and similarly for y. They cannot have the same pair of endpoints, and neither can use an endpoint on xy by uniqueness of the line through two points.

Use a bit for p on xy. For each of the three possible lines mark each available arm cell consisting solely of the corresponding endpoint, with all marks false for an absent line. Two cells marked on the same line and arm must conflict, and conflicting cells agree on marks. Enforce the endpoint restrictions above. The marked mass plus the known points on that line is at most 2k−2. Indeed these lines are noncritical, with the same bound valid even for a short xy by the port caps. For an absent cross line the inequality counts only its outside point. A remaining pattern is impossible precisely when pxy has its bit set, or all the arm cells in the pattern are marked for its line. Otherwise we may choose a representative avoiding collinearity.

**Remaining S choices.** Introduce a flag per pattern saying the three nonempty cells with no conflict admit no independent transversal. By the independent transversal theorem of Rado this occurs exactly when the union has rank at most two. The singleton conditions hold by nonemptiness and the pair conditions by absence of conflicts. Equivalently, for a direct proof, if some pair of cells together has rank two, choose distinct representatives there and a third outside its line whenever the full union has rank three. Otherwise each pair spans rank three. Fix a representative of the first cell, contract it, and choose distinct nonloop parallel classes from the two remaining cells, which together have rank two after contraction and are each nonempty after deleting loops.

Thus a flagged pattern lies on a unique line different from H, since it uses at least two off-H cells. Its mass is at most 2k−2 even for a short line. Each H cell on it consists of one port and weighs at most k−1.

The checker adds further implications on demand. Regard two cells as the same for this test if identical or in conflict. Merge pools of flagged patterns whenever they share two cells up to this identification that are not the same as one another. Those shared cells together span a line. Enlarge by all cells in conflict with included ones. The total mass of the union is at most 2k−2, and all its H cells coincide as ports. Any test pattern contained in the union is flagged unless a pair conflicts. Each implication is guarded by the flags and the equalities and inequivalences used for merging and enlargement. Thus all its cells are nonempty under the guard.

### Excluding failed removals

Every actual failed point determines a model with the stated **exact** meanings of the flags. The converse is unnecessary. In particular early relaxations omitting shared-line or endpoint constraints could leave spurious patterns. A satisfying assignment alone would prove no failure.

For S/S the count grid of O §2.3 applies to the eligible bases for either prescription. On the upper boundary of the convex hull of available pairs take a point dominating the demands. A vertex works directly. Subdivide descending edges at every available pair. A unit change in either coordinate allows moving to equality there or to a feasible endpoint. The only other segment runs between (0,2) and (2,0), without (1,1) and without any pair positive on both coordinates. Thus impose precisely this exceptional configuration. The grid calculation was also checked for all 511 nonempty sets in [local.py](../code/oct/local.py). For the other jobs forbid simultaneous local domination on complementary blocks.

For an available full row r forbid r ≥ D. For two available rows r,q and an index i with r_i−q_i = 1 forbid
```
0 < λ = D_i−q_i < 1,     q + λ(r−q) ≥ D.
```
Also the maximum of any nonnegative linear functional on the available rows must be at least its value on D by fractional feasibility. The program uses individual coordinates and pairs with coefficients (1,1), (2,1) or (1,2). For example if the current maximum is b, exceeding b on D implies availability of some row exceeding b. Each added clause is necessary for any genuine failure regardless of the model used to find it. A subset suffices for UNSAT. Zero refinements means the initial necessary conditions already contradict one another.

## 4. Results and conclusion

**COMPUTER-ASSISTED.** The third job letter is the side of f, the fourth i for inclusion or o for omission. Interchanging sides accounts for the missing right-hand jobs on equal types. The table gives refinement rounds in one run. Each entry had final answer UNSAT in **both** Z3 and cvc5. The second solver receives the asserted clauses without Z3's learned facts. They share the encoding, so this does not independently verify the mathematical abstraction.

| sides | left i | left o | right i | right o |
|---|---:|---:|---:|---:|
| SS | 720 | 536 | — | — |
| DS | 36 | 20 | 48 | 83 |
| DD | 1 | 0 | — | — |
| PD | 6 | 3 | 4 | 0 |
| PS | 76 | 3 | 49 | 121 |
| PP | 8 | 10 | — | — |

Thus a failure of both removals is impossible, completing the induction. For the 2-sum add back the two glue copies as one block. Their coordinates are three minus the sums of the corresponding retained coordinates, an integral affine inverse. The SBO bijections combine on direct sums and splice at the two glue copies in a 2-sum as in O2. Partitions have the blockwise bijection. Scaling a saturated simplex by the degree gives affine ICP. This proves Theorem R. ∎

**EXACT example.** [examples.py](../code/multi/examples.py) uses two affine planes, each with a parallel copy of points 0,1,2,3 in new positions 9 through 12. Point 8 is the glue. The first side assigns blocks in order 0,1,2,3,4,0,1,2,5,3,4,0,1 and the second rotates blocks 0 through 4 by two. All five visible blocks cross, and each duplicated point uses two different blocks. Exchange and SBO on the 207 local bases are verified exactly. Direct enumeration and projection after adding the sixth block agree on all 874 common bases. Both dimensions are 19 by exact elimination. The plane is a minor as in O §1, so the example includes a non-gammoid.

**Limits.** The graphic control violates the four-line exclusion. The ten-vertex binary example has no such rank and block structure. This proof uses neither IDP alone nor agreement of the two state distributions in O §1. The theorem concerns the original six-block problem. One cannot automatically apply it to a matching graph with two remaining rank-three constraints and extra required vertices. [H1](onechoice_REPORT.md) handles many summands by reaching **single** leaves in such graphs. [Reproduction commands](../code/multi/README.md).
