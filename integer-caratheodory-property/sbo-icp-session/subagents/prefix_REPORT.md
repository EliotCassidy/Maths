# No uniform bound on the number of bases for an adaptive coordinate

## Summary

- **PROVED, Theorem JP.** For every integer d ≥ 3 there is an SBO pair and a point where **every** coordinate, in **both** orientations, requires at least d distinct bases in any real convex representation. The elementary example is a saturated simplex. This refutes the proposed extension of [JA §1](adaptive_REPORT.md) even if the two bases may be weighted arbitrarily and all recovery requirements are dropped.
- **PROVED with finite EXACT checks, Theorem JP+.** The obstruction holds on a relatively open set of interior points for connected non-gammoid SBO partners of rank 4d−1 and corank 4d+2, without a common nontrivial product separation. The dimension is 8d. The construction uses series pairs. No split rigidity assertion is made.
- **EXACT.** At d = 3 a point of degree 736 in dimension 24 has minimum literal mass 240. No single base can have mass above 118. Two implementations verify the bounds on all 15,151 common bases and exhibit a saturated full-dimensional simplex through the point.
- **PROVED, Theorem JL.** A matching lift gives WUC and affine ICP in every degree for the whole family in JP+. It allows arbitrary slot graphs in place of the tree and arbitrary allowed subsets of a rank-three SBO port matroid. This uses the existing one-summand matching theorem. The projection lemma in §4 shows that coordinate projections of any two-matroid base intersection inherit WUC or affine ICP in a given degree whenever the corresponding property holds upstairs. The obstruction concerns the original coordinates. It leaves unrestricted rank-slack removals, [Rule 2*](peel_REPORT.md) and the general SBO conjecture open.

[Verification and exact outputs](../code/prefix/README.md). All conclusions are internal research results.

## 1. Two prefixes (PROVED)

For a point x in the convex hull of common bases, a literal is an original coordinate or its complement. In a representation of total mass k, the mass on bases with that literal equal to one is fixed by the target. An admissible JA removal of the whole mass on at most two bases, followed by any representation of the residual point, gives a representation with at most two distinct bases on this side. We will rule out even the latter.

Put p = 2d−2 and b = 2p. Make a bipartite graph with nodes numbered 0 through p on each side. Its edges, in order, are
```
(0,0), (0,p), (p,0),
(i,j), (j,i) for i = 1,...,p−1, where j = 0 if i ≤ d−2, and p otherwise.
```
This is a tree with m = 2p+1 = 4d−3 edges. The four extreme nodes (indices 0 and p on either side) have degree d. Each other node is a leaf.

The ground set A consists of b pairs, first L₁,...,Lₚ then R₁,...,Rₚ. Each pair has symbols 0 and 1. The first matroid chooses one symbol per pair. For the second, T, use the following matching presentation.

- There are p+1 left slots numbered 0 through p and a private slot for each of the 2p right symbols. Either kind of symbol in position t has node t−1 for symbol 1 and node t for symbol 0.
- A left symbol can fill its node slot. A right symbol can fill its private slot. There are also p+1 compulsory tokens indexed by j. Token j may fill the private slot of any right symbol of node j, or any left slot i with (i,j) a tree edge.
- A base of T consists of b symbols which together with all tokens biject to the slots. This is a transversal matroid contracted by the tokens. A full matching exists by the construction below. For SBO, superpose two full matchings. Alternating paths pair the symbols selected on just one side with those selected on just the other. Any subset of these disjoint paths can be switched in both matchings. The remaining selected symbols and all tokens are fixed. The pair partition has the blockwise bijection.

In a common base the chosen left symbols have distinct nodes, so cannot have a 0 followed immediately by a 1. They form a prefix of i ones followed by zeros, leaving slot i free. The **omitted** right symbols also have distinct nodes because their slots need distinct tokens. They similarly give a prefix of j ones and leave token j free. Thus a common base exists exactly for a tree edge (i,j), with exactly one such base per edge. Call it Zᵢⱼ.

Let Xₜ record the chosen left 1 and Yₜ the chosen right 0 (equivalently omission of the right 1 on this face). In a mass-k combination set X₀ = Y₀ = k, Xₚ₊₁ = Yₚ₊₁ = 0. The left node totals are Xᵢ−Xᵢ₊₁ and the right node totals are Yⱼ−Yⱼ₊₁. For an edge e delete it and take the component containing its left endpoint. Define φₑ as the sum of the left totals in that component minus the sum of its right totals. Internal edges cancel, so φₑ is exactly the coefficient of Zₑ. These are homogeneous integral linear forms. They give independence and saturation, since zero image forces zero coefficients and integral image forces integral coefficients.

Take one copy of each base. The representation is unique even over the reals. Each literal contains all d edges of an extreme node, and the smallest literal has exactly d edges. This proves JP. In fact every strictly positive combination has the same lower bound on the number of distinct representatives. The example has WUC by the explicit inverse. The WUC conclusion alone extends to any nonempty bipartite graph on these two lists if one first takes a vertex of the nonnegative edge weights with the prescribed node totals. Its positive support is a forest by alternating perturbation on cycles, so the same recovery applies there. ∎

## 2. Connected non-gammoid construction (PROVED with EXACT base checks)

Add the nine points P of AG(2,3), numbered x+3y, with plane matroid N. Its bases are the noncollinear triples. The [checks](../code/prefix/README.md) verify matroid exchange and strong orderability for all 2,556 unordered pairs of different bases. N is a non-gammoid by [O §1](oct_REPORT.md#1-a-failure-of-equal-weights). Indeed real representability would give nine noncollinear real points with no ordinary line, contrary to Sylvester–Gallai. Gammoids are real representable and the property passes to minors.

Assign line {0,1,2} to every left pair and {3,4,5} to every right pair. Work at rank b+3 on A ∪ P. Denote the selected plane points by C and selected symbols by S.

1. In M₁ every pair is met. For each doubled pair choose one additional plane point on its assigned line. These choices must be distinct, avoid C and together with C form a base of N.
2. In M₂ the set C must be independent in N and S must span T.

For M₁ start with N and add a coloop for symbol 0 of each pair. Add symbol 1 by principal extension on the set consisting of its coloop and assigned line. In reverse order a selected new element must be replaced by an unused member of its defining set to recover a base. All coloops must be supplied, so precisely the doubles require a plane point. For M₂ start with N ⊕ T and add a new copy of each symbol by principal extension on the old symbol together with P. Delete all old symbols and use the new names. Reversing the choices, a base of T must be supplied from S and the remaining symbols must extend C to a plane base. These requirements are sufficient and the rank is retained, since a plane base and any T base work. Principal extension preserves SBO by [Lemma 4a](onesided_REPORT.md#2-splitting-base-polytopes-any-partner). Direct sums use separate bijections and rank-preserving deletion simply restricts them. Both partners have N as a minor. In M₁ contract each 0 and delete each 1. In M₂ restrict to P.

The face with no doubles is the product of the plane base polytope and the tree simplex. All common bases meet every pair. Thus this face is exposed by minimizing the symbol total. In particular it has 72m vertices.

### No common product separation

Recall that a cut is a product separation if bases of the same count on one side may swap that side freely. The property passes to any nonempty family obtained by fixing coordinates and then discarding them, because swaps preserve the fixed bits and the level changes by a constant.

Orient a proposed common separation so its side U contains at most four plane points. In M₁ retain any zero, one or two entire pairs, fixing every other pair to symbol 0 alone. The projected family is exactly the same attachment construction on the retained pairs. Here is the full finite check for cuts with at least two elements in U and at most four plane points there.

| Retained pairs | Bases | Possible U |
|---|---:|---|
| None | 72 | none |
| One, either line | 177 | the pair |
| Two on the same line | 426 | either pair or their union |
| Two on distinct lines | 429 | either pair |

[check.py](../code/prefix/check.py) generates the bases by principal extensions. For each mask and level it compares the number of bases with the product of the two projection cardinalities, which is an exact test of free swapping.

It follows first that U contains at most one plane point. If it contains one it cannot meet any pair. Otherwise if U splits a pair it cannot meet a second pair. Hence a nontrivial U is a union of whole pairs all on just one side, left or right. In M₂ fix any plane base and recover T. A swap on U between any two tree words must give another tree word, since the number chosen on U is constant and the swap preserves one symbol per pair. If U separates consecutive positions of a list, mix the all-zeros and all-ones prefixes in the order producing a forbidden 01. Both extremes occur. Thus U is a whole list. But swapping a list between (0,p) and (p,0) would allow (p,p), absent from the tree. This proves the assertion.

## 3. An open set of obstructed interior points (PROVED with EXACT plane simplex)

Order the tree edges as above and use the following plane bases in mask notation, with point i represented by bit i.
```
11, 100, 400, 13, 14, 19, 25, 35, 131
```
The first three partition P. The nine form a saturated simplex by integer elimination in the checker. Make the following list of common bases.

- Use each tree word once with one of the first three plane bases, in consecutive groups of sizes d, d, m−2d. The last size is at least d.
- Pair the first word Z₀₀ with each of the eight remaining plane bases in the list (all except 11).
- For each pair separately, double it in Z₀₀. Use plane points {0,3} for a left double and {0,1} for a right double. In the first case point 1 completes the triple and in the second point 3 does. The symbols still span T.

The list has m+8+b = 2b+9 members. In any linear combination the sum on a given pair minus the total mass recovers the corresponding last-group coefficient. After subtracting this group, the tree forms recover every word total, in particular the individual coefficients away from Z₀₀. Subtract these and apply plane simplex recovery to the remaining nine coefficients. This proves independence and saturation, hence full dimension 2b+8 in the base-size hyperplane. Each partner is connected, since a nontrivial direct sum would impose another equation. The rank, corank and dimension are 4d−1, 4d+2 and 8d respectively.

Give the first group weight K per base and all other entries weight one. This is an interior point after normalization. Every literal has mass at least dK already from the first group. For an upper bound on **any** individual base coefficient, put
```
δ = total on A − b times the mass,      C₀ = 2(p+1).
```
The gap δ counts doubles. Extend the φₑ of §1 using the same actual selected-symbol coordinates even on doubled pairs. At vertices |φₑ| ≤ C₀ by summing node differences. Each form φₑ+C₀δ is nonnegative on every vertex, and equals one on the no-double vertices with word e. Any base with a double is bounded by the total gap b. Each other base is bounded by its corresponding form at the target, at most
```
K + 8 + 2b C₀.
```
Indeed the first group contributes K, the second at most eight, and each last-group entry has gap one. Take the integer K = 1 + (d−1)(8+2b C₀). Then (d−1) times either upper bound is strictly below dK. The inequalities remain strict in a neighbourhood. No literal can be supported on d−1 bases, even allowing a different representation for each choice. This proves JP+. ∎

### A smaller numerical witness (EXACT)

For d = 3, K = 80 suffices. Here n = 25, rank 11, corank 14 and degree 736. List P first and then the left and right pairs in order, symbol 0 before 1.
```
w = (253,248,243,247,243,242,241,242,241,
     256,481,336,401,416,321,496,241,481,256,401,336,321,416,241,496).
```
On all 15,151 common bases the nine rows φₑ+3δ are nonnegative. At w their values are 118,105,105,104,104,104,104,104,104. The gap is 8. Thus every base has mass at most 118 in any real representation, whereas every literal has mass at least 240 > 2·118. The 25 bases chosen above give a saturated decomposition.

[check.py](../code/prefix/check.py) uses principal extensions, slot enumeration, the spanning test and tree cut formulas. [replay.py](../code/prefix/replay.py) independently enumerates the outputs from the matching lift below by augmenting paths and port allocations, uses explicit linear forms and checks a unit minor by fraction-free elimination. Neither relies on a search over decompositions. The second program checks the point and its support. The finite product-cut table uses the first program only.

## 4. A lift that bypasses the obstruction (PROVED)

**Theorem JL.** Keep b pairs, a matroid N of rank r on P, and the two definitions of M₁ and M₂ in §2, now using base size b+r. Allow any subset of P as the offer of each pair in M₁. Allow T to be any rank-b matroid presented by matching a base and compulsory tokens bijectively to slots. Assume full slot coverage is possible. If N has WUC in edge space for every bipartite matching problem with N on the optional right ports, then Q has WUC. In particular this holds for every SBO matroid N of rank at most three by the [one-summand matching theorem](oct_REPORT.md#21-reductions-and-the-case-with-one-remaining-rank-three-constraint-proved-apart-from-the-small-core-enumeration), with the [long-line argument](long_REPORT.md#2-geometry-of-several-critical-lines) and [hand check for at most six ports](four_REPORT.md#the-reduction-proved). Thus every pair in JP+ has WUC and affine ICP. The principal extension and alternating path proofs in §§1–2 work unchanged with these offers and slots.

Here a full matching covers every left vertex and every required right vertex, with the covered optional right vertices forming a base of N. The cited input is the result for **prescribed edge coordinates**, stronger than just WUC of the port projection. For clarity, two steps give JL.

### A projection lemma in arbitrary rank (PROVED)

Let R be the intersection of **any two matroid base polytopes**, and π a coordinate projection. WUC of R implies WUC of πR. Also, affine ICP of R in any given degree implies affine ICP of πR in that degree. The key is integral recovery on a face depending on the target. No SBO hypothesis is needed for this implication.

Choose a vertex y of the fibre over the normalized target. In each matroid take a maximal chain of sets tight at y, including the empty and full sets. Every tight set is a union of consecutive difference blocks. Tight sets are closed under union and intersection by submodularity, and intersecting with an upper chain member and adjoining the previous member would refine the chain if a block were split. Each block total is an integer rank difference.

Form a bipartite graph with one vertex per block of each chain and an edge for every **positive hidden coordinate**, joining its two blocks. This multigraph is a forest. An even cycle, including parallel edges, would permit a sufficiently small alternating perturbation in both directions preserving fixed coordinates, all tight rows and zeros. This contradicts extremality in the fibre. Hence leaf subtraction recovers every hidden coordinate from the visible coordinates and integer block totals. These equations and zero coordinates hold on the entire minimal face at y. This is the same incidence argument as in [the face chart construction](dim4_REPORT.md).

Any saturated simplex through y, after discarding zero weights, lies on this face. The recovery formulas lift any integral homogenized image of its projection to an integral image upstairs, including zero, so the simplex projects with saturation and independence. For ICP alone the same formulas give integrality of ky from integrality of kπy. An independent decomposition of ky stays on that face and projects independently. In particular a failure in a projection would force failure at **every** vertex of the corresponding fibre.

The matching polytope here is such an intersection on the edges. Use the left partition and a right direct sum of required rank-one blocks and parallel copies of port elements indexed by incident edges. With a feasible matching, any absent ports can be deleted without rank loss. Thus WUC in matching edge space descends to any subset of those edges.

### The matching graph

Make each symbol of A, each point of P and each compulsory token a **required right** vertex. Also make a separate **optional right** port for each point of P with port matroid N. Use these required left vertices.

- One per T slot, adjacent to the symbols and tokens allowed in that slot.
- r extra vertices adjacent to all symbols and all required point vertices.
- One per pair, adjacent to its two symbols and the ports of its offer.
- One per point, adjacent to its required right copy and its own port.

Project by recording the edge from each pair vertex to each of its symbols, and from each point vertex to its required copy. Complement these bits to obtain the selected set. Complementation is integral affine in both directions.

The slots cover all tokens and a T base. The r extra vertices cover the additional selected symbols and the selected points. Each pair vertex can account for at most one unselected symbol, so every pair is met. Exactly the doubled pairs send their vertices to ports. Each selected point uses its own port. The port rule therefore imposes M₁ and also ensures independence of the selected points in M₂. Conversely take any common base. Use a T base in S and its slot matching, assign the remaining r selected elements to the extra vertices, match unselected elements to their pair or point vertices, and use the M₁ witnesses to cover the ports. This is a full matching. The projection is exact on vertices and hence on the polytopes. The previous projection argument proves JL. ∎

**Why this matters for the general question.** A method that keeps the original coordinates and empties one side in a single step must handle unbounded support even on the families just covered. In the lift one can choose among additional matching edges and port degrees. In the tree simplex alone the integral forms φₑ isolate single bases. Neither operation is a JA coordinate choice in the original space. The proof gives no bound on removals using more general slacks. It does not derive matching WUC from IDP. The graphic control violates the SBO hypotheses for the cited rank-three result, and the ten-vertex IDP control is not supplied with a matching lift satisfying JL. No counterexample to WUC or ICP is claimed.
