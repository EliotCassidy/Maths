# A midpoint argument for two interacting components

## Summary

- **PROVED, Theorem 71.** In the small-slack setting of [Theorem 68](descent_REPORT.md), suppose no vertex makes every chosen slack zero. In **any kernel dimension**, from an optimal decomposition with two closed components, parity replacements must reach affine independence or a state with at least three closed components. The two components can change their span. A midpoint argument controls the projection along the span of the unchanged vertices.
- **PROVED, Corollary 72.** In kernel dimension three with no common zero vertex, a failure would force an optimal state with exactly three closed components. The span of the outside columns intersects the kernel in exactly a line. The proof gives a further restriction modulo two.
- **PROVED, Theorem 73.** For any SBO pair, allow three exceptional coordinates with minority counts above three. Suppose no vertex of the minimal face realizes all the prescribed majority bits on the other coordinates. Then affine ICP holds through **degree 15**. In arbitrary degree a failure would require at least 16 copies outside tripled vertices and at least eight independent untripled rows, after the unit reductions and optimizations specified below. There are also sufficient tests at a single target.
- **EXACT.** A degree-13 binary IDP example has a genuine two-component merger with nonempty outside support. A degree-22 target on pair G has three exceptional coordinates, kernel dimension three and no common zero vertex. The replay verifies both examples, both negative controls and finite checks of the proof arithmetic. [Commands](../code/line/README.md) · [Results](../code/line/results.txt).
- **OPEN.** General kernel dimension three, including the three-component case and the case with common zero vertices, and the general SBO conjecture. These are hand proofs of affine ICP statements, with supplementary arithmetic checks. They do not establish WUC.

## 1. Optimal decompositions

Let P be a binary IDP polytope, b = (k,w) integral with w in kP, F the minimal face at w/k, and L the real span of its homogenized vertices v = (1,x). Linear forms g in a finite family G are integral on the lattice in L, nonnegative on the cone over F and satisfy g(b) ≤ 3. Use the notation

    K = L ∩ ker G,      h = dim K,      Z = {vertices of F in K}.

Assume Z empty. IDP on this cone follows from IDP on P and the face condition. In a decomposition into vertices, call a row covered at level j if it is positive on some vertex of multiplicity at least j. Use the following lexicographic maxima in order.

1. Number of rows covered at level three.
2. Number of rows of total two covered at level two.
3. Number of all rows covered at level two.

This inserts one tie breaker into the earlier optimization. A vertex occurring three times is called a triple. It spends the entire budget of each row meeting it. Multiplicities cannot exceed three. The second maximum will be used in §5.

Here are the facts we need from [the graph proof](descent_REPORT.md#1-statement-and-preliminaries), with the tie breaker checked explicitly.

- A parity relation selects a nonempty subset of distinct support vertices with even sum. Replace one copy of each selected vertex by twice an IDP decomposition of their half-sum. Each row touched by the selection has selected sum two. No triple can be touched. Every touched row is now covered at level two, and untouched rows retain their coverage. Thus neither the second nor the third count decreases. At an optimum every touched row already had a double. That double must be selected and must have value one, and one selected singleton also has value one. These are all the positive entries on the row in the support.
- Join a double to a singleton for each row having exactly this pattern. Mark every vertex positive on any other row. A closed component is a connected component without a mark. It has at least one edge since Z is empty. The selected set of every parity relation is a union of closed components. Write O for the set of all support vertices outside the closed components. No parity relation uses O, so its columns are independent modulo two, and hence rationally independent.
- For closed component i write A_i for the sum of its doubles once each, B_i for the sum of its singletons and e_i = B_i−A_i. Both sides evaluate to one on the rows of this component and zero on all other rows. The differences e_i in K are linearly independent. Indeed a real relation among them lets the two multiplicities 2,1 vary by opposite amounts on each component, preserving b. Move to the first zero. The opposite side reaches three. Reserve this new set of triples and all old triples. The integral remainder lies in the cone, so IDP completes a decomposition improving the first count.
- On the selected components put A = Σ A_i and B = Σ B_i. An IDP decomposition C of (A+B)/2 is a partition of their rows, meaning it has total one on each and zero elsewhere. All its vertices touch these rows. In A+2C there is no overlap between A and C by the triple maximum. The new partition into closed components can change but their selected row set stays closed, the outside columns are unchanged and the sum of the differences on the selected rows changes from B−A to −(B−A)/2. All counts stay optimal.

## 2. A convex set of possible sums of doubles

Fix an optimal decomposition. Let I be the union of the rows of its closed components, W their combined homogeneous contribution and U the span of O. Thus W has row values three on I, zero elsewhere. Write J = K ∩ U. Consider

    M = {x in the cone over F : W−2x is in that cone,
                                  g(x) = 1 for g in I and 0 otherwise}.

M is convex. It contains the sum X of the current doubles on I, taken once. Each integral x in M gives another optimal decomposition by using an IDP decomposition of x twice and one of W−2x once. The two lists have disjoint support by the triple maximum. They touch no outside rows, and conversely every vertex used touches I. The outside contribution and O stay fixed. In particular every parity replacement on the closed components gives an integral point of this same M. Always

    S = Σ e_i = W−3X.

**Midpoint lemma.** Let x,y be integral points of M. If x−y modulo two belongs to the binary span of O, then x−y is even.

**Proof.** Otherwise there is a nonempty subset T of O such that x+y+Σ_T v is even. Remove one copy of each member of T and the whole closed contribution W. Insert twice an IDP decomposition of

    (x+y+Σ_T v)/2

and one of W−x−y. The latter is feasible by averaging W−2x and W−2y. All rows on I remain covered at level two, and all outside rows meeting T have selected value two, so they too are covered at level two. As in §1 no old triple is touched and no count can decrease. Optimality forces each outside row meeting T to have the double-singleton pattern with both ends selected. This puts T in closed components, impossible. ∎

**Line lemma.** For any rational linear subspace H of K with dim H − dim(H ∩ U) ≤ 1, all lattice points of M in any one translate of H are collinear.

**Proof.** The lattice in H has a primitive sublattice given by intersection with U. Complete a basis of that sublattice to a lattice basis of H, with at most one remaining coordinate. This basis extension follows, for instance, by Smith normal form since the quotient is torsion-free. Every integral vector in U reduces into the binary span of O. Indeed an odd square minor of full column rank on O gives rational coefficients with odd common denominator by Cramer's rule. Clear that denominator and reduce modulo two.

Color the points by the parity of the remaining coordinate relative to one lattice point, using just one color if there is no remaining coordinate. Differences of points of the same color are in the binary span of O modulo two. By the midpoint lemma their midpoints are lattice points. In any noncollinear triangle two vertices have the same color. Replace one of them by their midpoint. Convexity keeps the triangle in M and in the translate. The absolute value of a fixed nonzero two-row minor of the edge vectors halves, impossible indefinitely for positive integers. ∎

We will also use this binary version. If the image of the lattice in K modulo two, taken modulo the binary span of O, has dimension at most one, the same coloring makes **all** integral points of M collinear.

## 3. Why two components cannot sustain a failure

**Theorem 71.** Start at any optimal decomposition under §1. If its support is dependent, iterating parity replacements must reach an affinely independent support or a state in which the closed differences span at least two directions modulo U. In the latter state, if still dependent, there are at least three closed components. This holds for any choice of parity relation and any IDP decomposition at each step. In particular one may stop upon reaching three components. No bound on h is needed.

**Proof.** A rational dependence has opposite coefficients at the ends of each edge of a closed component, by applying its row. Thus its closed contribution is a linear combination of the e_i. Since O is independent and the e_i are independent, a dependence gives a nonzero intersection of their span with U. A primitive integral dependence gives a parity relation.

We first check that S = W−3X cannot lie in U in any state with closed components. If it did, S would reduce into the binary span of O as in the line lemma. Since S reduces to the sum of all the closed columns taken once, this would give a parity relation. It cannot involve O. Thus S is even and we can replace all closed components together. The new sum −S/2 is still in U. Repetition contradicts the nonzero integral sum, which is nonzero by independence of the e_i.

Suppose the iteration continues with dependent support and at most one projected direction at every step. Write π for the quotient map by U. Since πS is nonzero it spans that one direction. For a replacement with selected index set T the next double sum is

    X' = X + (Σ_{i in T} e_i)/2.

Consequently π(W−3X') remains on the same line and is nonzero. All successive X belong to one translate of H = K ∩ π⁻¹(span(πS_initial)), to which the line lemma applies. They are therefore collinear even **before** projecting.

Every step is nonzero. After the first step, the sum on the replaced row set is parallel to this line, being the negative of that step. The only possible next selection is the union of **all** current components on precisely those rows. Indeed its indicator and that of any other selection giving a parallel sum would have to be proportional by independence of the current differences. Nonempty proportional zero-one indicators are identical. Thus the same nonzero integral sum would halve indefinitely. This proves termination in the asserted alternatives. Finally a dependent support with at least two projected directions needs at least three independent closed differences by the nonzero intersection with U. ∎

In particular, this proves the affine conclusion for the two-component case whenever the process cannot create a third. Just having two components at the starting point does not impose that condition.

**Corollary 72.** If h = 3 and b fails affine ICP under §1, some optimal state has exactly three closed components and dim J = 1. The outside row matrix (g(v)) with v in O has rational nullity one. Moreover the image of the lattice in K modulo two injects into the ambient binary space before quotienting by O, and has dimension two after quotienting.

**Proof.** Apply Theorem 71. Three independent differences then span K, and their projected rank is two. Independence of O identifies J with the rational kernel of its row matrix. The lattice in K is primitive in the ambient integer lattice, so its reduction modulo two has dimension three. The lattice in J contributes at least one binary dimension in the span of O. If the quotient image had dimension at most one, the binary version of the line lemma would give collinearity of the entire lattice point set in M. The last paragraph of the iteration argument would then give a contradiction without using π. ∎

## 4. Three exceptional coordinates

**Theorem 73.** Let P be a binary IDP polytope whose vertices all have the same coordinate sum r. Take b = (k,w) as above. Exempt three coordinates and suppose min(w_i,k−w_i) ≤ 3 on all others. Choose one smaller literal at each nonexempt coordinate, breaking ties arbitrarily. Assume no vertex of F sets all these literals to zero.

Then b has an affinely independent integral decomposition for k ≤ 15. In arbitrary degree:

1. Remove unit rows as described below, retaining the chosen forms.
2. On the residual target, if any decomposition has at most seven rows of positive value left uncovered by triples, affine ICP holds at the original target.
3. In a failure, some optimal residual decomposition has at least **eleven copies** on three closed components and at least **five other copies** on nontripled vertices. At least eight independent rows remain uncovered by triples.

The theorem applies to all SBO common-base pairs by their [known IDP consequence](../../higher/README.md). With fewer than three exceptions the earlier [Corollary 69](descent_REPORT.md#4-consequences-and-the-parity-question) applies without the assumption on zero vertices.

**Unit removal.** If a chosen row has value one, use IDP and remove the unique summand positive on that row from any such decomposition. That summand is independent of every support in the residual face since the row is now zero there. Repeat. All remaining totals are at most three. The new faces stay inside F and have no common zero vertex. A failure therefore persists. Work at the residual target, with no row of total one, using §1. A zero residual is already done.

**Kernel and parity.** The homogeneous degree determines all nonexempt coordinates on K, since each literal is either a coordinate or degree minus a coordinate. The three exceptional coordinates sum to a fixed integer multiple of degree by the base-size equation. Thus h ≤ 3. If h ≤ 2 use [Theorem 68](descent_REPORT.md). In a failure, h = 3 and K is exactly the space cut out by these literal equations and the base-size equation. In particular its lattice has free coordinates given by degree and two of the exceptional coordinates. Its reduction modulo two is the full solution space of these equations modulo two.

Use the state supplied by Corollary 72. Its outside row matrix has **binary as well as rational nullity one**. Indeed, the binary kernel maps, by summing the corresponding outside columns, isomorphically to the intersection of the binary span of O and the reduction of K. Here we used the full solution space observation and binary independence of O. This intersection has dimension one by Corollary 72. Also the three closed differences cannot be independent modulo two. Otherwise they would span the reduction of K, yielding a parity relation involving outside columns.

**Closed count.** In component i let a_i and b_i count the doubles and singletons. The copy count is 2a_i+b_i, the degree of e_i is b_i−a_i and the rank of the rows there is a_i+b_i−1. For the last assertion their matrix on the support is the edge versus vertex incidence matrix of a connected bipartite graph. Its kernel is one-dimensional by alternation along edges. All those rows vanish on other components and on O.

If the total copy count were at most ten, or the total row rank at most four, two components would have shape (1,1) and the last would have shape (1,1), (1,2) or (2,1). This follows by starting all three at (1,1) and counting possible extra vertices. In a (1,1) component the two columns agree on every nonexempt coordinate. Their nonzero difference on the three exceptions is an elementary exchange, since they are binary of equal size. Two independent such exchanges give a lattice basis at degree zero, as one sees by dropping the last of the three coordinates. The last difference cannot have degree zero, by independence. Degree ±1 would give a lattice basis of K, contradicting the preceding binary dependence. Thus the closed components use at least eleven copies and at least five independent rows.

## 5. The outside count and end of the proof

Delete the tripled columns from the outside matrix, together with the rows they touch. Each such row is supported on that single column, so neither nullity changes. Write n for the number of remaining outside columns. The remaining nonzero rows on them have total two or three with their actual multiplicities. Every column meets a row. Both nullities are one, so n ≥ 2. A nonzero integer vector c in the rational kernel of this matrix gives a genuine real motion of the representation. Indeed its weighted sum of columns lies in K and can be canceled using the three closed differences, which span K. Add opposite changes on their two sides and leave all triples fixed.

Here are two ways to contradict optimality by taking a ray of such a motion. If a closed coefficient first reaches zero then its opposite reaches three, which is impossible by reserving the old and new triples and completing by IDP. Thus in testing a ray it suffices to check nonnegativity on the outside up to the desired event. Reaching three on an outside vertex is also impossible. Reaching two on a singleton in a row of total two is impossible as well. Reserve that double, the triples and all previously covered budget-two doubles. The last ones are fixed because each has a private row of total two. IDP on the integral remainder would improve the second maximum. The third maximum need not be preserved in this argument.

**At most three columns.** Choose n−1 independent rows modulo two. They are rationally independent, and the cofactor kernel vector has entries of absolute value at most one by the binary minors of order at most two. If a double moves, orient it to reach three in a unit step. No outside count goes negative. If a singleton in a budget-two row moves, orient it to reach two in a unit step. This leaves only moving singletons on budget-three rows. Any row touching one has to touch another moving column to have zero change. Since the doubles are fixed, this requires three distinct singletons on that row. Thus n = 3, at least two columns move, and all rows touching the motion are the identical all-ones row. A nonzero row on the remaining at most one singleton alone would have total one, already excluded. This contradicts rank two.

**Four columns, all singletons.** Choose three independent rows modulo two. The cofactor vector has absolute entries at most two, and at most one has magnitude two. For detail, a binary three by three determinant of magnitude two requires the three distinct weight-two columns. A zero or unit column is impossible by expansion, and with an all-ones column subtracting the first row from the others leaves a two by two determinant of magnitude at most one after column signs. Thus two such minors would force all four columns of the three chosen rows to have even weight, impossible at binary rank three.

If a magnitude two occurs, orient it positively. In one step it reaches three and all other counts stay nonnegative. Otherwise a moving singleton on a row of total two again gives a new double. Suppose no such row occurs. If there are three distinct weight-three rows, their kernel is spanned, up to permutation, by (−2,1,1,1), already treated. To have rank three otherwise, there must be a weight-two row. Its two positions are fixed. The other two positions must both move and in opposite directions, since every column meets a row and every row has zero change. The only possible nonzero rows are the fixed pair and the moving pair with either one of the fixed positions. These three sum to zero modulo two, again a contradiction.

Consequently there are at least four outside columns and at least five copies on them. Their rows have rank at least three. They are disjoint from the five or more independent closed rows and none of these rows are tripled. Thus any failure has residual degree at least 16 and at least eight independent untripled rows in the selected optimal decomposition. Since the first objective maximizes the number of tripled rows, the same lower bound on the **number** of uncovered positive rows holds for every decomposition of that target. This proves Theorem 73. ∎

## 6. Exact examples and boundaries

**A join with outside columns.** Take the [nine-column merger example](descent_REPORT.md#5-exact-illustrations-and-controls) on seven bits. Append a marker and three bits, all zero there. Add four vertices with the original bits zero, marker one and final three bits 111, 110, 101, 011. This is a join with a unimodular simplex. The marker gives the degree on that simplex integrally and subtraction gives the original degree, so the two IDP decompositions combine. Use the original first six and the last three coordinates as G. Add one of each new vertex to the degree-nine target. All nine budgets are three, h = 3 and Z is empty. The two displayed representations in the earlier example with these additions are the only ones. Their average uses all columns. The new four vertices are marked and the three rows on them have nullity one. The two closed components of the first representation merge into one. The support ranks modulo two are nine and ten, both on ten columns. This illustrates the transition, with no assertion that the join is a matroid pair.

**Pair G.** Use the [same matroids](../code/marked/seeds.json) as in Theorem 68. With zero-based indices take

    k = 22,     w = (11,4,3,19,7,19,3,19,3,3,19,3,19).

The three exceptions are 0,1,4. The replay verifies full dimension twelve in the base-size hyperplane, strict inequalities on every proper nonempty subset, ten independent smaller literals of value three and no simultaneous zero vertex. The kernel dimension is three. A certificate in homogeneous columns indexed by masks is

    3(7840+5544+5352+5273+5177+4267) + 5292+1212+1197+1195.

The triples cover all chosen rows except indices 2 and 12, so the row-count test applies. The ten columns also pass the stronger binary independence check directly. G already has a WUC proof by [Theorem JA](adaptive_REPORT.md).

**Controls.** The [checks](../code/line/README.md) repeat the K₄ and C10P tests of [Theorem 66](seven_REPORT.md#5-examples-and-controls). The graphic pair fails IDP at the required half-sum. At the degree-ten C10P obstruction every nonnegative integral slack of value at most three vanishes, so Z is nonempty and h = 6. Its primitive facet normal also violates the necessary matroid chart condition.

**Limit.** In the remaining three-component case the projected differences can span a plane. The two-color triangle argument then no longer confines the motion to one line. With a common zero vertex the outside parity argument also needs a modification, because a selected vertex need not meet any row. Neither the general kernel-three case nor the general SBO conjecture is claimed here.
