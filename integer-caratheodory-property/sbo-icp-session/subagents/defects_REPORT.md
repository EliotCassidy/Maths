# Non-gammoid cuts and different groupings on the two sides

## Summary

- **PROVED, Theorem 60.** For paired padding, the gammoid assumption of [Theorem 57](sync_REPORT.md) can be dropped entirely. There is an exact equivalence with one-block tests using a single affine count at a time. This holds separately for WUC and for affine ICP in each specified degree. Combining arbitrarily many blocks creates no further obstruction in this construction.
- **PROVED, Theorem 61.** For both constructions of Theorem 57, proper cuts can use matroids presented by nodes of 𝒦ˢ. More generally the partners can group the same leaves in **different trees** using direct sums, truncations and their duals. Only the leaves need local tests. The proof sends the excess over independence and the shortfall from spanning through the trees as two counts.
- **COMPUTER-ASSISTED, Corollary 62.** No local tests need be assumed for arbitrary SBO leaf pairs on at most eight points, including unequal leaf ranks. This uses the earlier Theorems E8 and 25 via Corollary 26. The nine-point KF-P pair may be included too.
- **COMPUTER-ASSISTED, Theorem 63.** A new ten-point leaf pair with both partners 3-connected, split-rigid, non-gammoid and without a product separation can be used arbitrarily often in the trees. At a degree-100 example both proper cuts are forced. Even choosing a gammoid independence cell just at this point fails on each of the two seven-point parts. There is an explicit saturated certificate.
- **OPEN.** Arbitrary SBO pairs. The zero-cost layer of Theorem 60 includes the original common bases. The results remove extra requirements in specific settings and do not prove this layer universally.

[Replay](../code/defects/README.md) · [Results](../code/defects/results.txt). Internal proof and verification only.

## 1. Two counts

For a matroid J of rank r on F and a box point z put

    a_J(z) = max over S of z(S)−r_J(S),
    h_J(z) = a_{J*}(1−z) = r−z(F)+a_J(z).

Both are nonnegative. They vanish together exactly on the base polytope. At a set X they are |X|−r_J(X) and r−r_J(X). A cyclic flat attains the maximum. Close a maximizer and remove coloops of the restriction as necessary, preserving maximality. At a maximizing S, put O = F−S. As in [Theorem 57 §2](sync_REPORT.md#2-a-local-criterion), the exact conditions on z are

    1−z on S independent in (J|S)*,     z on O independent in J/S.      (1)

Here independence means membership in the independence polytope. Indeed comparison with subsets and supersets gives these inequalities, and supermodularity of the maximized function gives all other comparisons. On this cell

    a = z(S)−r_J(S),       h = r−r_J(S)−z(O).                         (2)

The dual exchanges a,h and complements S. Direct sum adds both counts. For rank truncation by t (new rank r−t), the rank of each set becomes the minimum of its old rank and r−t. Consequently

    a' = max(a,z(F)−r+t) = a + max(0,t−h),
    h' = max(0,h−t).                                                 (3)

For the dual operation, increasing rank by t through dual truncation, interchange a and h in (3). Call this operation a lift by t. We use only 0 ≤ t ≤ r for truncation and 0 ≤ t ≤ |F|−r for a lift. All operations preserve SBO. For truncation to rank k match old elements to their own copies, add r−k elements each adjacent to every copy, induce onto bases and contract the new elements. This realizes exactly the independent k-sets. The [presentation constructions](coning_REPORT.md#2-presentations) preserve SBO by the [strong ordering path proof](nodecube_REPORT.md#1-theorem-15).

**Padding.** The padded matroid of Theorem 54 on old A of rank R, with |C| = |D| = 2(b−m), equals

    truncate to R+|D| ( lift by b (A ⊕ loops on C) ⊕ free matroid on D ).

Indeed independence before the final truncation requires just a_A(z)+c ≤ b, where c is the C count. At final size this implies c ≤ b and d ≥ |D|−b, giving exactly [the basis test](sync_REPORT.md#1-two-constructions). By (3) and its dual this single inequality together with the total and boxes describes the entire padded base polytope, including fractional points. Throughout, m is one plus the number of old points **before** making any paired copies, and b ≥ 7m.

## 2. A necessary and sufficient test for paired padding

Allow even an arbitrary matroid A_i of rank n_i on 2n_i elements partitioned into n_i pairs, with n_i positive. Take their sum, pad it with m = 1+Σ n_i, and use the paired partner of Theorem 54. Keep one coordinate per old pair, denoted z_i, so the full old vector on that block is y_i = (z_i,1−z_i) in paired order. Define

    q_i(z_i) = a_{A_i}(y_i).

In particular for A_i = M_i ⊕ L_i* with equal old ranks this is a_{M_i}(z_i)+h_{L_i}(z_i). The paired padding leaves b−7m internal pairs in each padding set and 12m cross pairs. Let u be the C bits of those cross pairs. After dropping complements the entire system is

    Σ u_j + Σ q_i(z_i) ≤ 7m,       all variables in [0,1],              (4)

with free bits for the internal pairs. This follows from §1, since the total is automatic.

For each i, take a cyclic maximizer S for q_i and its affine formula f(z_i) = y_i(S)−r_{A_i}(S). Test the nonempty polytopes

    q_i(z_i) = f(z_i),      k ≤ f(z_i) ≤ k+1,      0 ≤ z_i ≤ 1           (5)

for 0 ≤ k < n_i integral. In the equal-rank construction use a cyclic maximizer S in M_i and T in L_i. The formula becomes

    z_i(S ∩ T) − z_i(E_i−(S ∪ T)) + r_i − r_M(S) − r_L(T).             (6)

Here the ranks are taken within block i. This lists all cyclic maximizers by direct sum and duality.

**Theorem 60.** The following three assertions are equivalent, with the same property used throughout. The property can be WUC or affine ICP at any fixed positive degree p.

1. The full paired padding has the property.
2. Every cell (5) has the property.
3. For each block alone its paired padding has the property, using its own m and any allowed b.

**Necessity.** Fix all other old pairs at any binary choices, with resulting total cost B. Fix their maximizing affine formulas there. Fix all internal padding bits. Of the cross pairs leave one C bit w free and fix exactly 7m−B−k−1 of the others to one, all others to zero. This is possible since B+k+1 ≤ Σ n_i. Impose equality in the valid bound obtained from (4) using the chosen affine formulas. The resulting face has

    w = k+1−f(z_i).

Equality forces q_i = f and conversely every point of (5) lifts, by (4). This is an integral affine isomorphism with integral inverse on the image, including on homogenized columns. In particular every cell is integral by matroid intersection, even without SBO. WUC and degree-p affine ICP descend to faces and across this map.

**Sufficiency.** At the target choose one cell per block and insert one temporary bit t_i = f(z_i)−k_i. The count system now consists of the box and

    Σ u_j + Σ t_i ≤ 7m−Σ k_i.

This is a truncated free independence polytope times a box for the internal choices. It has WUC by box and sum cuts (or by the flow projection proof in [Theorem 57 §3](sync_REPORT.md#3-synchronizing-the-counts)). Use a saturated simplex there and a saturated local simplex in each cell. The two distributions of t_i agree automatically since it is binary with prescribed mean. Couple the two lists within each value, matching the smaller remaining weight until a list entry is exhausted. The positive pairs form a forest since the first edge of any cycle would exhaust one endpoint. Insert the actual block and drop t_i. It is still recoverable by the integral affine formula f−k_i on every column. Therefore any signed coefficients giving integral homogenized data give integral marginals by saturation on the two lists. Repeated leaf subtraction recovers integral coefficients. Zero data give zero coefficients. Iterate through the blocks.

For degree p, start with integral masses of total p. Every temporary bit total is integral by its affine formula, and the local lists may be chosen by the degree-p property. Matching preserves integrality. Only zero recovery is needed for independence and the same forest argument proves it. This proves 1 ⇔ 2 and applying the result separately proves 2 ⇔ 3. ∎

**Limit.** At k = 0 choose the empty-set formula when the matroid is loopless. The zero-cost face is precisely the old paired intersection. With loops one can use their closure or discard the empty intersection case. Thus this result eliminates the distribution problem between blocks and the gammoid hypothesis, but it does not eliminate the basic common-base problem within one block.

## 3. A replacement for the network at a proper cut

Use the class of presentations by [𝒦ˢ nodes](multiweak_REPORT.md#5-two-weak-nodes-an-exchange-proof), denoted here by 𝒫. Both partners presented this way have WUC by Theorem C. In particular 𝒫 contains gammoids and the non-gammoid P7 and its dual. It is closed under direct sums, duals, minors and truncation by the constructions of §1. We need the following form of this statement.

**Incidence lemma.** Consider a finite system with bounded integral arc capacities, integral balances and ordinary incidence equations (one positive end and one negative end per arc). Selected rows may instead be matroid constraints on unit arcs. At such a node use the bit at a positive end and its complement at a negative end. The vector of these bits must belong to a base polytope of a matroid in 𝒫. For a feasible point, keep any set of unit arcs. Their projection is covered at that point by a saturated simplex of projected binary choices.

*Proof.* Restrict the other ordinary arcs to integer unit intervals about their target values, then subtract lower endpoints. Alternatively split a nonnegative arc with capacity l into l parallel unit arcs and distribute its value. Use the latter convention for counts entering matroid nodes. Fixed bits can be attached to a singleton prescribing zero or one. At ordinary nodes the balance becomes a uniform base condition on end bits. Subdivide a loop if necessary. On the ground set of arc ends put the sum of all node matroids against one per arc, so that each arc has complementary ends. This is a pair presented in 𝒫. Project to one end for each kept arc, complementing coordinates when needed. Use a vertex of the fibre and [Theorem C, Lemma 3](coning_REPORT.md#2-presentations) to preserve saturation and independence. Explicitly, on its minimal face the projection is injective, and an integral point of the homogenized span lifts integrally by the box-fixed matroid intersection theorem. Thus a saturated simplex at this vertex projects as claimed. ∎

A nonnegative count a or h in (2) is the amount needed to fill an independent vector to its full rank on the corresponding part. Namely

    (1−z)(S) + a = |S|−r_J(S),           z(O) + h = r−r_J(S).          (7)

To realize an independence constraint for a rank-l matroid R with l filler bits, take the rank-l truncation of R plus l free singletons. Its base polytope requires precisely independence in R, the filler boxes and total l. This follows from the rank formula for truncation. For the opposite orientation use its dual, complementing all incident bits. Hence (7) is available in the incidence lemma for any such R in 𝒫. It does not require independence in a gammoid cell at z.

## 4. Different trees on the two sides

A leaf pair consists of SBO matroids M_i,L_i on the same nonempty E_i, with no equality of ranks required. Use the following tests.

* For each proper nonempty cyclic flat S of either matroid J, both (J|S)* and J/S belong to 𝒫.
* Choose a cyclic flat of each member, with at least one choice empty or full. Impose (1) on both sides. Round the counts on all nonempty parts to closed integer unit intervals as in [Theorem 57 §2](sync_REPORT.md#2-a-local-criterion). Require WUC on every nonempty such cell. Identical counts use the same interval. The local integrality proof there applies verbatim because the extra bits couple the two upper endpoint sums, regardless of the original ranks.

**Theorem 61.** Take any finite list of passing leaf pairs on disjoint blocks. Use two copies of each E_i. Form a matroid by any tree of direct sums, rank truncations and lifts with **one occurrence** of M_i on first copies and **one occurrence** of L_i* on second copies. Against the partition into corresponding pairs it has WUC and affine ICP. A total rank other than the number of pairs gives an empty intersection.

In particular form two matroids on the original blocks by separate trees on the M_i and L_i. The grouping and operations of one need not agree with the other. The same conclusion holds for this pair. It also holds after applying either construction of Theorem 57 to any list of equal-rank pairs so formed, any number of times with the leaves still aligned in the direct constructions. More precisely, for a direct step use the two separate trees again, and for a paired step use the single tree conclusion. The latter is a terminal step in this assertion.

*Proof.* The separate-tree case is the [Theorem 15](nodecube_REPORT.md#1-theorem-15) encoding by a direct sum of the first tree and the dual of the second. Push duality through the second tree, swapping truncations and lifts. The resulting complementary copy map has an integral left inverse. The padding formula of §1 uses only the allowed operations. Its extra points are singleton leaves, paired between the two trees in the direct construction or according to the given pairs in the paired construction. Any singleton leaf pair passes the tests.

Fix a common target, using z_i on the first copies and 1−z_i on their mates. First build ordinary incidence equations **above** the leaves. On every subtree use nonnegative variables a,h, with both zero at the root. At a sum add both child counts. At a truncation by t require

    a'−a−g = 0,       h−h'−p = 0,       g+p = t,        g,p ≥ 0.      (8)

At a lift swap a,h and negate all three equations. For a sum use a'−Σa_i = 0 and Σh_i−h' = 0. The output signs of a,h are thus always +,−, their input signs −,+. The intermediate variables g,p also occur once with each sign. Counts can all be bounded by the size of the full ground set. Root zeros are fixed.

The target extends by the exact counts of §1, taking p = min(t,h) in (8). Conversely, with exact leaf counts, every feasible list of counts equals the exact counts on each subtree plus a **common nonnegative error** on its two entries. At sums the errors add. At a truncation, if the exact input is a,h and the input error is e, the proposed output h is h+e−p ≥ max(0,h−t). The difference of the two proposed outputs equals a−h+t, the exact difference. The lift follows by interchange. This proves the assertion. Thus zero outputs force both exact counts zero at the root, enough for a basis on binary inputs. This relaxation of (3) is what permits ordinary incidence equations.

At each leaf pair choose maximizing cyclic flats S in M_i and T in L_i at z_i. Write a_M,h_M,a_L,h_L for their original counts. On the second copy the actual tree outputs are h_L,a_L, in that order. We treat two cases.

**Both cuts proper.** Keep every z coordinate in the incidence system. Attach the two nodes (7) for M_i. On S the positive output a_M is added to the complementary z bits. On its complement the output h_M must have negative sign, so take the dual node selecting the complements of both h_M filler bits and z bits. In both cases z has negative incidence. For L_i reverse all signs by using the duals of these two choices, since its output order is reversed. Every z bit now has opposite end signs. Replace each filler count by parallel unit arcs at the adjacent row, using exactly as many as the rank in (7). These nodes are available by test one and §3. They enforce (1) and the exact leaf outputs. Keep one end for each z bit in the projection, inverting it if necessary.

**At most three nonempty parts.** Hide z_i and attach an ordinary node with equation

    a_M−h_M+h_L−a_L = r(L_i)−r(M_i).                             (9)

This is the equality of the two old totals. The signs match the two output orders. A missing part fixes its corresponding output at zero. Choose the local intervals of test two at the target, restricting each output by (2). For an integral part count one may fix that count at the integer, a face of a chosen unit interval. Otherwise the resulting interval for its output has consecutive nonnegative integer endpoints. Keep these outputs in the projection. On subtracting lower bounds and complementing negative terms, (9) fixes the sum of at most three bits. Each distribution on such states is uniquely determined by the means. Indeed for three or fewer bits a nonconstant fixed-weight list consists of unit vectors or their complements.

Apply the incidence lemma, retaining the indicated variables. Insert the actual local simplex of test two in place of each hidden block. The distribution of the whole output state agrees by (9). Couple by forests within each state as in §2. Upon deleting the temporary output coordinates they are recovered by (2), integrally on homogenized data. The signed recovery argument of §2 works for any number of states with matching distributions. Each pasted binary choice has exact leaf outputs, hence is a common vertex by the root argument. This proves WUC and affine ICP. ∎

**Why the hypothesis is on leaves.** The proof does not take a maximizing flat of an internal matroid and assume a class for its minors. Those minors can be large and contain many copies of the original non-gammoid leaves. Instead the two quantities in (3) are carried all the way up the tree. Complementing both leaf matroids preserves both tests by (1) and duality. A dual of a whole subtree may be pushed down if the resulting leaf pairs pass the tests.

**Corollary 62 (computer-assisted through previous results).** Theorem 61 applies without either local assumption to arbitrary pairs of SBO matroids on at most eight points per leaf pair. One may mix such leaves with KF-P, its simultaneous dual and the examples of §5.

*Proof.* Every proper nonempty cut leaves matroids of size at most seven. These have 𝒦ˢ presentations by [Theorem E8 and the description of 𝒦ˢ](multiweak_REPORT.md#5-two-weak-nodes-an-exchange-proof), also for disconnected cases by taking components. In a rounded cell use the [local lift of Theorem 57](sync_REPORT.md#2-a-local-criterion). For an independent part in [k,k+1] it adds the bit k+1 minus its count and takes a rank-(k+1) truncation with a free singleton. For spanning parts use complements and duality. The uniform node joining the additional bits enforces the difference of the two sums of upper endpoints, so no rank equality of the original leaves is necessary. A truncation uses the original node only once by the presentation in §1. There are at most two intact nodes of size at most eight and all others have 𝒦ˢ presentations. Apply [Corollary 26](twonode_REPORT.md) and project. For KF-P use the stronger tests already proved in [Theorem 58](sync_REPORT.md#4-checking-the-block-of-theorem-54). ∎

## 5. Two forced non-gammoid cuts

**Theorem 63 (computer-assisted).** Define M of rank four on 0,…,9 by taking the four-sets that contain none of

    014, 025, 135, 126, 346

and are contained in none of the four sets with masks 127, 677, 856, 898. In masks bit zero denotes point zero. Let L be obtained by interchanging 0 with 7 and 1 with 8. This leaf pair passes Theorem 61 and hence works in both constructions of Theorem 57 with arbitrary repetitions. It is also certified separately by the one-count test of Theorem 60.

**Exact matroid checks.** Each member has 153 bases, with 113 common bases. The [audit](../code/defects/audit.py) checks ordinary exchange and strong orderability for all 11,628 unordered pairs of distinct bases per side using C++ backtracking and repeats the strong test by Python permutations. It computes ranks by downward closure and checks λ(X) ≥ min(2,|X|,10−|X|) on every cut. On each nontrivial cut it records every level where the number of bases equals the product of the two projection cardinalities. No cut has this property at every level. At each of the six interior product levels up to complementary cuts at least one half fails the strong test, by both programs. Thus both members are 3-connected and split-rigid by [the level criterion](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2), with no product separation.

The cyclic flats of M are exactly

    0, 19, 37, 42, 70, 88, 127, 677, 856, 898, 1023.

This follows from all 1,024 rank values by checking no coloop inside and no zero increment outside. Each proper nonempty one has size between three and seven, giving test one by the seven-point result. In fact the only required matroid beyond rank or corank two is the dual of P7 at 127. The restriction has rank three, all pairs independent and exactly the five long lines above. For this case [Theorem P7 of the coning report](coning_REPORT.md) suffices. Both M and L are non-gammoids by this restriction and the rank-three line obstruction below.

**Exact covers.** The [generator](../code/defects/cells.py) tests (1) on every binary vector against the nullity formula using all subset ranks. It lists all maximizer pairs with one side uncut and all closed unit count intervals containing the counts of at least one such vector. The local lift of Theorem 57 proves integrality, so this gives every nonempty cell. There are 536, counting repeats. In a separate run it uses all pairs of maximizing cyclic flats and the single count (6), including both-proper cases. Integrality by the face construction of §2 makes the same enumeration valid here. This yields 238 cells.

The [integer verifier](../code/defects/prove.cpp) reconstructs all binary solutions from the written inequalities. It uses the recursive face method of [Theorem 58](sync_REPORT.md#4-checking-the-block-of-theorem-54), now with signed subset counts on ten positions and no adaptive two-vertex fallback. Here is the full criterion. Cache only identical vertex sets. At a face the rows tight on all its vertices define its affine hull. The maximal nonempty proper zero sets of the remaining rows are precisely its facets. All heights are nonnegative integers at vertices. If all facet heights are zero or one, the same property is inherited on subfaces and ordinary height-one coning proves WUC. Otherwise prove each facet recursively first. A vertex at heights at most one on all facets then suffices for all relative interior points. Indeed removing it from the target until the first contact with a facet gives a residual on that facet. Its slack recovers the removed weight integrally and recovers zero from zero data.

For remaining faces test all relative interior points by homogeneous linear separation. A vertex v works if the smallest ratio f(x)/f(v) over positive facet heights occurs at height one. Given a feasible dictionary point and such a v, its failure anywhere requires that for some h with h(v) ≥ 2,

    h(v) f(x) − h(x) > 0    for every f with f(v) = 1.

Recurse separately with these conditions for each h. A branch without a working v fails the run unless infeasible. Strict inequalities, including those for interior and positive mass, can be scaled together to lower bounds one. The [exact dictionary](../code/adaptive/cover.cpp) checks integer separating combinations against the original rows for infeasibility and checks its arithmetic bounds. No solver tolerance enters. The [output](../code/defects/results.txt) is

| Cell list | Cells | Height zero or one throughout | Single fixed vertex | Adaptive faces | Feasible dictionary nodes | Failures |
|---|---:|---:|---:|---:|---:|---:|
| Rounded parts | 536 | 231,660 | 46,422 | 3 | 13 | 0 |
| Paired cost | 238 | 228,906 | 46,314 | 3 | 13 | 0 |

The three middle face columns count distinct visited nonsingleton faces. This completes the local checks. ∎

## 6. A point forcing both non-gammoid cuts

In Theorem 63 use z with numerator 43 at each of points 0 through 8 and 10 at point 9, over 100. On the first side S = 127 is the unique maximizer, on the second T = 508 is the unique maximizer. In both cases the maximum is 1/100 and the second highest value is zero, checked over all subsets. The part counts on each side are 301/100 and 96/100. Thus all four part counts are fractional. After the complements in (9) the sum of the four binary increments would be two, the case in which the one-hot argument is unavailable.

On either seven-point part (1) requires the constant 57/100 point to be independent in P7*. There is **no gammoid G whose independent sets are independent in P7*** and whose independence polytope contains that point. Indeed its rank would be four since the sum is 399/100. Extend to a base point by increasing coordinates (extend each independent set in a convex combination). Complementing yields a base point of G* with each coordinate between 42/100 and 43/100. The bases of G* are bases of P7.

Here is the obstruction of [the P7 proof](gcnine_REPORT.md#4-p7-is-not-gammoid-covered) with the needed slack. There are no loops. Rank-one sets have at most two points since three coordinates already sum to more than one. Rank-two sets have at most four since five coordinates sum to more than two. The five triples of P7 are dependent in G*, hence have rank two. Their closures are distinct since two triples cover at least five points. Writing a for the number of parallel pairs, simplification has 7−a points. At most a of the five closures can shrink to two points, since the originating triple would contain a parallel pair and no two triples share a pair. The long-line excess in the simplification is thus at least 5−a, exceeding (7−a)−3. This contradicts the [direct line bound for rank-three gammoids](nine_REPORT.md#2-two-genuinely-non-gammoid-partners) by minor closure and duality. This excludes even replacing either independence node by a contained gammoid at this particular target.

**An explicit saturated witness.** The following list is on the old variables, before padding. Both matroids give the same a,h on each displayed set.

| Mask | 76 | 277 | 226 | 588 | 169 | 285 | 282 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weight | 4 | 28 | 29 | 10 | 14 | 1 | 14 |
| a | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| h | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

The sum of weights is 100 and the weighted vector is 100z. The determinant on rows 0,1,2,3,4,9 and the mass row is one. For direct padding, start with fixed C,D subsets of sizes b, |D|−b. Omit a designated selected C point if a = 1 and insert a designated unselected D point if h = 1. Then old size is 4+a−h and both basis tests hold. For paired padding take mates by complementation and start with c = b. Switch a fixed C-selected cross pair to D when a+h = 1. Equation (4) holds at equality. These are degree-100 targets of the two padded families with the stated old coordinates. The same determinant proves independence and saturation after adjoining the other coordinates. Both constructions can repeat the example diagonally, reserving distinct padding points or pairs for the individual copies.

## 7. Additional leaf families and limits

**Corollary 64 (using earlier computer-assisted results).** The following leaf pairs also work in any mixture in Theorem 61, without running a new local-cover test.

1. Both members are 3-connected SBO matroids on nine points and one has a 𝒦ˢ presentation.
2. One is connected SBO with the compatible bounds of [Theorem 21](mixedgap_REPORT.md#1-statement) and the other is a gammoid. There is no bound on size, rank or the number of such pairs.

*Proof.* In case 1, each nonempty proper cyclic flat and its complement have at least three elements by simplicity and cosimplicity. So the parts have at most six elements. In the local lift at most one intact node needs [Theorem 12](onenode_REPORT.md). Every other node has a 𝒦ˢ presentation, including all part minors. This proves both tests.

For case 2 consider the face tight on a nonempty proper cyclic flat of the first matroid. It is the product of restriction and contraction bases. No coordinate is fixed on the whole face, since the matroid is connected, the flat is cyclic and its complement has no loops after contraction. At a relative interior point some defining non-box row must be tight since the face is proper. At equality all other rows are automatic by the nonnegative gap identity of Theorem 21. Thus the original face lies in a product of two uniform base polytopes which itself is a face of the original polytope. The two faces coincide by relative interior. Each factor of the original restriction-contraction product is therefore a gammoid (fix the other coordinates and take a minor). The opposite side has gammoid minors as well. In the rounded lift there is at most one intact exceptional node. Use Theorem 21 among gammoids, since truncations and duals admit the presentations in §1. ∎

**Controls.** The replay rechecks M(K₄) against opposite pairs. Its graphic member fails the strong test and its degree-two failure remains on the zero-cost face of §2. Theorem 60 is an equivalence even there. C10P has a primitive full-support facet normal (1,1,−2,−1,−2), excluded for the relevant matroid projections by [Lemma H](alln_REPORT.md). The proofs never use IDP of an arbitrary binary polytope as a substitute for WUC.

**Remaining gap.** The method does not handle arbitrary unrelated leaves. In particular with one intact pair the independent/spanning choices can force the old base layer. For four nonempty parts outside 𝒫, equation (9) alone does not determine the distribution of two-subsets of four positions. Theorem 60 avoids this difficulty in the paired construction but still needs WUC or the specified degree property on its single-block cells. These are two distinct limitations.
