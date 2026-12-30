# Following every parity replacement in kernel dimension three

## Summary

- **PROVED, Lemma 74.** In a failure, a replacement arriving at two closed components forces the next selection to use precisely the same rows. For three components we give two tests for a transition by moving coefficients until the first zero. These statements have no degree bound.
- **COMPUTER-ASSISTED, Theorem 75.** Take any binary IDP polytope and integral nonnegative slacks of value at most three at the target. Suppose their common kernel on the homogeneous span of the minimal face has dimension three and contains no vertex of that face. Affine ICP holds through **degree 18**, or in **every degree on faces of dimension at most 10**. With binary slacks the bounds are 19 and 11. When degree vanishes on the kernel the bounds are 20 and 12 even for general integral slacks.
- **COMPUTER-ASSISTED, Corollary 76.** For any SBO pair, exempt three coordinates and suppose the minority count on every other coordinate is at most three. Choose one smaller literal on each of those other coordinates. If no vertex of the minimal face makes all chosen literals zero, affine ICP holds through **degree 22**, or in **every degree on faces of dimension at most 14**. This extends [Theorem 73](line_REPORT.md).
- **EXACT.** [Replay instructions](../code/orbit/README.md) and [counts](../code/orbit/results.txt). The search eliminates necessary conditions for failure. It does not enumerate matroids.
- **OPEN.** Larger degrees and dimensions, kernel dimension three with a common zero vertex, WUC and general SBO. The unrestricted degree bound remains eleven.

## 1. Fixing the outside contribution

Let P be a binary IDP polytope. Work in the cone over the minimal face F at the integral target b = (k,w), meaning the minimal face containing w/k. Write L for its homogeneous span. The finite family G consists of linear forms on L integral on its ambient lattice, nonnegative on the cone, each of value at most three at b. Put K = L ∩ ker G. Assume dim K = 3 and no homogeneous vertex of F is in K.

Suppose affine ICP fails at b. Remove unit rows as in [Theorem 73, §4](line_REPORT.md#4-three-exceptional-coordinates), keeping the chosen forms. Indeed an IDP decomposition has just one summand positive on such a row. This summand is independent of every support in the new face because the row vanishes there. The new face lies inside the original one. Thus failure persists, no common zero vertex arises and K cannot shrink by [Theorem 68](descent_REPORT.md). Use b, F and L for the residual data below.

We recall the precise facts used from [Theorems 71–73, §§1–3](line_REPORT.md). Maximize in succession the numbers of rows covered by triples, rows of total two covered by doubles and all rows covered by doubles. Coverage at a given level means being positive on some vertex of at least that multiplicity. On each row meeting exactly a double and singleton, both with value one, join them. Mark all vertices touched by other rows. A connected component without a mark is closed. Every vertex meets a row.

* In a closed component i write A_i for the sum of the doubles once each, B_i for the sum of the singletons, and e_i = B_i − A_i. Each side partitions its rows, with value one there and zero on all other rows. Its contribution is 3A_i + e_i. The e_i in K are linearly independent. In fact no real nonnegative representation retaining the old triples can give a new vertex on a closed row coefficient at least three. Reserve the triples and apply IDP to the integral cone remainder. A relation among the e_i would vary opposite coefficients up to just such a triple.
* Every parity relation on distinct support vertices selects a union of closed components. Thus the outside columns O are independent modulo two. For each nonempty selection T with even sum of differences, replace the selected part 2A+B by A+2C where A and B sum the selected sides and C is any IDP decomposition of (A+B)/2. This stays optimal. The old A vertices are exactly the new singletons on these rows. The new doubles C partition these rows, and no other component changes. In particular the outside contribution and the combined closed contribution W stay fixed.
* By Corollary 72 start at an optimum with three closed components. Put U = span O. Then J = K ∩ U is a line. At every reachable optimum there are two or three closed components, since a single component already gives independence by [Theorem 68, §2](descent_REPORT.md#2-a-single-closed-component-already-gives-rational-independence). There is at least one parity relation by reducing a primitive integral dependence. In a two-component state the plane of the e_i contains J. Indeed applying the edge rows to a dependence forces opposite coefficients on the two sides. Independence of O and of the differences makes the intersection with U nonzero.

## 2. Necessary conditions in arbitrary degree

**Lemma 74.** Throughout this process the following tests are necessary.

**Parity.** Let j be the reduction modulo two of a primitive lattice vector on J. This is nonzero. For every nonempty subset of components the primitive vector parallel to its sum of differences has reduction different from j.

Indeed every integral vector in U reduces into the binary span of O by an odd full column minor and Cramer's rule. If a subset sum reduces to j, the corresponding columns together with a nonempty subset of O give a forbidden parity relation. If it is even, replace on exactly these rows. Their new combined difference is minus half the old sum. Repeat on the same rows until the sum is nonzero modulo two, which is possible by independence. Odd factors and signs do not affect the reduction. This proves the test.

**Two components.** Put X = Σ A_i. The step for a selection T is half its sum of differences. The previous step, if there was one, is minus the sum of the current differences on the previously selected rows. Both steps therefore lie in the current plane H when there are two components. H contains J. All double sums along the process belong to the same convex set M of [Theorem 71, §2](line_REPORT.md#2-a-convex-set-of-possible-sums-of-doubles). Its line lemma applies to X+H since dim H − dim(H ∩ U) = 1. Thus the steps are collinear. Independence forces their nonempty zero-one selectors in the current components to coincide. This proves the forced continuation. In particular the incoming row set has even new difference. Also the two individual differences cannot both be even, since taking either one would give two independent outgoing steps from X.

**Three components.** Consider any replacement. On the selected rows let N index the new components. Let M_ji count old A_i vertices that become singletons in new component j. The column sums are the old numbers of doubles, the row sums the new numbers of singletons. Write e'_j for the new differences. The following test works from either end having three components.

1. From the old end take the ordered basis D of all its differences, selected first, and h = 1. Pick a selected new component j. Use q/d = D⁻¹ e'_j, with positive d. The moving side in the old basis is B_i, initially of coefficient h. Its opposite A_i has coefficient 3−h. Add the new double side of j with coefficient t ≥ 0, subtract t from the group M_ji in each A_i and change the moving coefficients to h+t q_i/d, adjusting the opposite ones by the negative change. For unselected components there is no group. The change sums to zero because adding the new double side and subtracting the corresponding old vertices contributes −t e'_j.
2. From the new end use its differences as D, h = 2 and the transposed table. Pick an old selected component j and use q/d = D⁻¹ e_j. The moving side is now the double side and the opposite side the singleton side. Add old B_j with coefficient t and subtract t on its corresponding old A_j vertices from the new singletons. This contributes t e_j. Increasing the double coefficients by t q_i/d and decreasing the opposite ones cancels it. Again include all unchanged components in D.

In either direction put I_i = 1 if the chosen group in the opposite side is nonempty and zero otherwise. The largest t allowed by these separate nonnegative coefficients is 2d/f where

    f = max over i of { −2 q_i / h,  2 (q_i + d I_i) / (3−h) }.

This is positive since some group is nonempty. The first term bounds the moving side. The second bounds the most depleted part of the opposite side. At this endpoint reject if the added side reaches three, if any moving coefficient reaches three, or if a moving coefficient reaches zero with any vertex on its opposite side outside the chosen group. In the last case that vertex reaches three. Coincident vertices only add nonnegative coefficients, so each rejection really forces a triple. This proves the lemma. ∎

## 3. A finite list independent of the number of rows

Use the rank-three lattice Λ = K ∩ ℤⁿ in homogeneous coordinates (n includes degree). It is primitive, so its reduction modulo two injects into the ambient binary space. Choose three integer functions on Λ that form a basis of its dual modulo two. The resulting map to ℤ³ is real injective, preserves and detects evenness and preserves the parity of primitive directions after dividing out common factors. Indeed the matrix in a lattice basis has odd determinant. The image of a primitive vector has odd gcd. All the preceding vector tests therefore work in these coordinates.

Use the following choices, which are uniform through all replacements.

* If degree is nonzero on K, let s be the largest power of two dividing all lattice degrees. Degree divided by s is integral on Λ and nonzero modulo two. Complete it with two original bit coordinates, possible because all ambient coordinates together span the binary dual and degree is a multiple of the first function. Call this the free case.
* If degree vanishes on K, use three original bit coordinates. Call this the zero case.
* For Corollary 76 the base-size equation and the chosen literals give the coordinates of [Theorem 73, §4](line_REPORT.md#4-three-exceptional-coordinates). In a failure K has dimension three and hence equals the full space given by these equations. Degree and the first two exceptional coordinates are lattice coordinates. The three exceptional coordinates sum on K to R times degree for an integer R. Complement all bits if needed to take R ≤ 1, since complementation sends R to 3−R and carries the chosen forms along. Call this the base case.

For one component let a and b count the double and singleton vertices, respectively, and z be its difference in the chosen coordinates. Its signature is (a,b,z), with a,b positive. The degree difference is b−a. Each tracked bit difference lies between −a and b inclusive. Thus in the free case z begins with (b−a)/s and in the zero case a=b. In the base case also impose the bounds on the third bit R(b−a)−z₂−z₃. An optimum is recorded by the ordered list, sorted lexicographically, of two or three signatures and by the binary vector j. Equal signatures are impossible by independence.

The total closed mass m = Σ(2a+b) is fixed. At the initial three-component state m ≥ 9. In the free case at least one difference has nonzero degree by spanning, so s ≤ m. In the base case one nonzero degree difference also gives R ≥ −(m−6). Indeed when b>a use R ≥ −3a/(b−a), and when a>b use R ≥ −3b/(a−b). In both cases 3 min(a,b) ≤ 2a+b ≤ m−6.

For each even selection, sum its signatures to (a,b,z). In every successor the unchanged components stay and the new selected signatures must sum to

    ((a+b)/2, a, −z/2).

This is exactly the degree and difference calculation for C and A. Apply the two-component condition at the destination and the ray tests with some nonnegative integer table M of the required margins. In a two-component state orthogonality of j modulo two to the primitive cross product of the two differences is necessary since J lies in their plane.

Finally track a single bit coordinate at a time. If its difference in a component is x, record also its total p on A. Then

    max(0,−x) ≤ p ≤ min(a,b−x).

For a transition distribute the old p totals among the cells of M as integers between zero and the cell counts. These integers count the old A vertices carrying that bit. The sums on the new groups are the new singleton totals. Subtract the new differences to obtain the new double totals. Unselected totals are unchanged. This test tracks the bit through arbitrarily many transitions.

## 4. Verification and consequences

Start with all signatures at fixed parameters satisfying the size, independence, parity and plane tests. Keep a mask of possible j values. For **every** nonempty even selection there must exist **some** successor with the same j. Remove mask bits failing this test until stable, first without the ray tests and then with them. Refine separately on each bit as above, projecting back after each fixed point. Allowing different witnesses between refinements can only enlarge the surviving list. Every actual failed state reachable from the chosen start survives each deletion by induction, since IDP supplies a successor for every allowed selection and its true counts witness the tests.

The [integer enumeration](../code/orbit/check.py) leaves no signatures in the following ranges.

| Coordinates | Closed mass m | Parameters |
| --- | --- | --- |
| Free | 9 through 15 | s = 1, 2, 4, 8 |
| Zero | 9, 12, 15 | Only multiples of three are possible. See the extra step below. |
| Base | 16, 17 | 6−m ≤ R ≤ 1 |

The free case already includes smaller base masses. For example at m = 17 and R = 1 the initial 143,445 lists decrease to 98,589 after the first fixed point and 34,965 with the ray tests. Tracking successive bit totals leaves 4,719, then 201, then zero. See the [complete output](../code/orbit/results.txt).

**The final zero case.** For zero degree and m = 15 one pass per bit leaves 5,808 lists. Repeating the three passes leaves 1,344. Use a terminal strongly connected component of the finite directed graph of actual reachable optimal decompositions, with edges for all parity replacements. Each state there has at least one outgoing edge, all successors stay there, and every state has a predecessor there (also for a singleton terminal component). Thus we may additionally discard a list and j if no remaining edge with that j enters it. Iterate to stability. This only uses a terminal component for necessity. We need no converse lifting from the lists to actual decompositions.

In the 288 remaining lists [the verifier](../code/orbit/zero.py) checks that **every** permitted table of every remaining transition has exactly one positive entry in each row and column. Thus each new singleton group inherits a whole old double group. Record the three bit totals on every double group simultaneously. The same update as in §3 now applies vectorially with no choices inside the table. Starting from 17,856 such augmented lists and requiring a successor for every selection eliminates them all. This joint test matters because separate coordinates can admit different continuations.

**Outside count for general slacks.** Remove triples from O and the rows touching them. The remaining outside row matrix has rational nullity one by Corollary 72, since each deleted column has a private row. Each remaining column meets a row. Hence there are at least two columns. If there are just two, a rank-one nonnegative row matrix with no zero column has both entries positive on each nonzero row. Up to permutation a row must be (1,1) or (1,2). For (1,2) both multiplicities are one. Increase the first by two and decrease the second by one to reach three. For (1,1) with a double, increase the double by one at the expense of the singleton. For (1,1) with two singletons do the same to reach two on a row of budget two.

Each motion can be balanced on the three closed components since their differences span K. If a closed coefficient first reaches zero its opposite reaches three. Otherwise the indicated event occurs. A new triple is impossible, and a double on a new budget-two row is impossible by reserving it along with the old triples and old budget-two doubles and using IDP, as in [Theorem 73, §5](line_REPORT.md#5-the-outside-count-and-end-of-the-proof). Thus at least three nontripled outside columns remain and their rows have rank at least two.

**Theorem 75.** A failure requires m ≥ 16, and m ≥ 18 when degree vanishes on K by divisibility by three. Adding the outside count proves the degree claims. The closed rows on the initial support have rank Σ(a+b−1) by bipartite incidence. If degree vanishes, this is 2m/3−3 ≥ 9. Otherwise it is m−Σa−3 ≥ 7 since 2Σa ≤ m−3. Together with the disjoint outside rows the rank is at least nine. Adding dim K = 3 gives dim L ≥ 12, hence dim F ≥ 11, also before the unit reductions. In the zero case these bounds increase by two.

For forms taking only values zero and one on vertices, three outside columns are impossible by the at-most-three argument of Theorem 73 §5. To see directly why its rank hypothesis suffices here, two rationally independent binary rows are independent modulo two, and the two-row cofactor vector has entries in {−1,0,1}. A moving double or a moving singleton on a budget-two row yields an improvement in a unit step. Otherwise a row touching the motion must use three singletons, since its change is zero and at least two columns on it move. All such rows are identical and the at most one fixed column cannot support a nonzero binary row alone after unit removal. This contradicts rank two. Thus the outside rank and mass bounds each improve by one for binary forms. ∎

**Corollary 76.** Common-base polytopes of SBO pairs have [IDP](../../higher/README.md) and equal base size. If the literal kernel has dimension less than three, Theorem 68 suffices. Otherwise the base calculation gives m ≥ 18 and Theorem 73 supplies at least five other nontripled copies. Thus a failure requires degree at least 23.

For the dimension claim, suppose throughout the reachable states the rank of the closed rows on their support is at most nine. In the initial three-component state Σ(a+b) ≤ 12, so m = 2Σ(a+b)−Σb ≤ 21. Apply exactly the same base search for 18 ≤ m ≤ 21, retaining only lists with Σ(a+b−1) ≤ 9 at every step. The [rank replay](../code/orbit/rank.py) eliminates all of them for 6−m ≤ R ≤ 1. Hence some reachable state has at least ten independent closed rows. The unchanged nontripled outside columns supply at least three further independent rows by Theorem 73. These rows are disjoint on the support. With the three kernel dimensions this gives dim L ≥ 16 and dim F ≥ 15. It also proves a target test in any degree. If **any** residual decomposition leaves at most twelve positive rows uncovered by triples, affine ICP holds, since the first maximum minimizes that count and a failure needs at least thirteen. ∎

**Controls and limit.** The [replay](../code/orbit/README.md) repeats the previous checks on K₄ and C10P. The graphic pair fails IDP and is outside SBO. At the C10P obstruction every allowed small integral slack vanishes, leaving kernel dimension six and common zero vertices. The tests use affine independence and do not give saturation. A surviving list alone need not describe actual partitions or even a binary polytope.
