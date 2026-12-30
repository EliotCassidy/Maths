# Simultaneous recovery across faces of unbounded dimension

## Summary

- **PROVED, Theorem 57.** A local criterion synchronizes unboundedly many SBO pairs under the two padding operations of [Theorem 54](transfer_REPORT.md#2-exact-paired-tests-and-an-obstruction-in-arbitrary-connectivity). It uses maximizers of rank violations in the individual matroids, a flow with integral recovery, and local weak unimodular covers with at most three counts to match. No bound on the dimension of a face containing the transfers is needed.
- **COMPUTER-ASSISTED, Theorem 58.** Both entire families in Theorem 54 have WUC and hence affine ICP, for every number of copies, every allowed padding size and **every target**. This includes two arbitrarily highly connected non-gammoid partners with indecomposable common polytope. The 527 local cells were verified exactly. The global gluing is by hand.
- **PROVED with finite exact checks, Proposition 59.** At the specific targets in Theorem 54 two vertices carry the minimum literal mass. Together with additional simultaneous transfers they admit an integral left inverse, with a residual in a product of proper faces.
- **OPEN.** Unrestricted SBO pairs. The local criterion has a genuine hypothesis on the original pair. It cannot certify an arbitrary pair from its proper minors alone. These are internal research results.

[Replay and output](../code/sync/README.md).

## 1. Two constructions

Take disjoint nonempty sets E_i and pairs of equal-rank SBO matroids M_i,L_i on them, of ranks r_i. Let M,L be their respective sums on E, N = |E|, r = Σ r_i, m = N+1, b ≥ 7m and |C| = |D| = 2(b−m). Use the padding of Theorem 54. On an old rank-R matroid A it gives a matroid of rank R+|D|. For an old part X and counts c,d in C,D the basis test at this size is

    c ≤ b,     d ≥ |D|−b,     |X|−r_A(X) ≤ b−c.                 (1)

Recall its proof. Add b free coextensions C and b free extensions D. The rank on an old subset X together with c,d new points is the minimum of R+b, |X|+c+d and r_A(X)+b+d. Thus at size R+b the last inequality in (1) is the basis test. Enlarge C by principal extensions on its span, and D in the dual on its dual span. Replacing selected C points and unselected D points respectively preserves the count test, with at most b slots of each kind. SBO follows from direct sums, duals and [principal extension](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2). The arguments here require only (1).

* **Direct construction.** Pad M,L separately, with the same C,D. At a common target denote the old coordinates by z.
* **Paired construction.** Pad A = M ⊕ L* on two copies and impose one per old pair. Put b−7m internal pairs in each of C and D and 12m cross pairs. The old coordinates are (z,1−z). The second matroid is a partition matroid, hence SBO. Internal pair orientations are free.

For 0 ≤ z ≤ 1 put

    ν_J(z) = max_S {z(S)−r_J(S)}.

It is nonnegative, additive on direct sums and equals nullity on sets. The dual formula is ν_{J*}(1−z) = ν_J(z)+r(J)−z(E(J)), by complementing S. Consequently the following tests are necessary on the box with the stated total and pair equations, and sufficient on binary points:

    direct     c + Σ ν_{M_i}(z_i) ≤ b,     c + Σ ν_{L_i}(z_i) ≤ b,
               z(E)+c+d = r+|D|,

    paired     c + Σ (ν_{M_i}(z_i)+ν_{L_i}(z_i)+r_i−z_i(E_i)) ≤ b.      (2)

Indeed the maximum of affine functions respects a convex upper bound, and the common polytope is integral by matroid intersection. In the direct case the full-set bound implies the lower bound on d. In the paired case d = |D|−c.

## 2. A local criterion

Fix a matroid J on F. There is a cyclic flat S attaining ν_J(z). Closing a maximizer cannot hurt and removing a coloop of its restriction cannot hurt either. Removing such a coloop from a flat leaves a flat. Repeat until cyclic. This allows the empty and full sets whenever they are cyclic flats.

The region of this maximizer consists **exactly** of the box points for which

    z on S spans J|S,        z on F−S is independent in J/S.      (3)

Here spanning means 1−z is independent in the dual of the restriction. Indeed comparisons with S−U and S+V give z(U) ≥ r_J(S)−r_J(S−U) and z(V) ≤ r_J(S+V)−r_J(S). These suffice for all comparisons by submodularity, or by supermodularity of z(·)−r_J(·) applied to S and the competing set.

In one block choose a cyclic maximizer S for M_i and T for L_i. Call the nonempty sets among S, E_i−S the left parts, and those among T, E_i−T the right parts. Keep the two sides separate even if parts coincide. A **count** means the sum of z on one part.

Use these two tests on each block pair.

1. For a nonempty proper cyclic flat of either matroid, the two independence matroids in (3), namely (J|S)* and J/S, are gammoids.
2. Whenever at least one of the two sides has just one part, intersect the two systems (3) and restrict **each** count to any closed interval [k,k+1] with integer endpoints inside [0, size of part]. Every nonempty resulting cell must have WUC by its binary points. Equal counts on opposite sides may use the same interval. There are at most three part occurrences here.

**Theorem 57.** If the blocks pass these tests, both constructions in §1 have WUC and affine ICP. Different blocks may use different local pairs. The proof is targetwise, so it suffices to have the indicated certificates at the maximizers and intervals used at a given target.

**Local integrality.** Even before checking WUC, the cells in test 2 are integral. For an independent part constrained to [k,k+1], append a bit h = k+1−z(part) and take the rank k+1 truncation of the independence matroid plus a free singleton. On a nonempty cell the rank is sufficient. Indeed base constraints on the augmented part are precisely independence, box and the new sum equation. For a spanning part apply this to the complements, including 1−h, at rank |part|−k, then dualize. The extra bits on opposite sides must have a fixed **difference**.

Let the respective sums of upper endpoints be K_M,K_L. Left bits h occur with left part nodes, right bits h′ with right part nodes. Add copies w = 1−h′ enforced by rank-one pairs on the left. On the right put a uniform node on h and w with total K_M−K_L + number of right bits. This is feasible because Σh−Σh′ = K_M−K_L. Both direct sums now have equal rank. The cell is affinely isomorphic to this base intersection by uniquely determined added coordinates. Thus Edmonds' theorem proves integrality, and every nonempty cell occurs at some binary point.

## 3. Synchronizing the counts

Fix a target. Choose maximizers and intervals as above. The four aggregate counts will be denoted by M+, M−, L+, L−, the plus sign summing the selected maximizer parts, the minus sign the complements. Write R_M = Σ r_{M_i}(S_i) and R_L = Σ r_{L_i}(T_i). The four symbols also denote nodes of a directed flow. Old selections travel from the M side toward the L side.

For a block with at most three parts in total, hide the old coordinates temporarily. Take one intermediate node with incoming arcs from the left aggregates and outgoing arcs to the right aggregates. The arc values are the part counts, each restricted to its chosen interval. Conservation holds. Every integral choice on these arcs amounts to choosing binary increments on top of the lower bounds. Complement the increments of the outgoing arcs. The number of ones on the resulting list is fixed by conservation. With at most three bits, the list is fixed or is one-hot or the complement of one-hot. Therefore the distribution of **whole count states** is uniquely determined by the individual means. In particular a state absent from a local decomposition cannot occur in any global decomposition of these same means.

For a block with four parts retain every old bit as a flow variable. Use test 1 to implement (3) between the aggregates. For clarity, an independence constraint for a gammoid can be represented by a flow from the selected points to terminals with unit vertex capacities. Split vertices, give the selected points injection arcs and drain terminals to one node. The injection values project onto exactly the independent-set polytope, by integral flow decomposition and the definition of a gammoid. A spanning part uses the dual independence network on the complementary bits. Orient the network of an independent left part from its aggregate to the old bits, and of a right part in reverse. For a spanning part reverse that orientation and use 1−z_e instead of z_e. Substitution changes the sign back and shifts node balances by integers. Thus a shared z_e has one plus and one minus incidence, and the net count at each aggregate is as specified, up to fixed integer shifts. This also covers gammoids given by minors of linkage systems by fixing the contracted independent injections and omitting deleted ones.

The remaining graph is as follows. Integer constants from complementary arcs can throughout be moved to the node balances.

* **Direct.** Send r+|D| units from a source to a sink. The source feeds M+,M− and L+,L− feed the sink. Each C bit runs from M+ to L+, each D bit from M− to L−. Cap the arc feeding M+ at b+R_M and the arc draining L+ at b+R_L. These bounds are exactly (2).
* **Paired.** Identify M+ with L− and M− with L+. Run each cross pair's C bit from the first merged node to the second. The first node has net outflow before slack equal to M+ − L− plus the cross C count. Bound it above by b−(b−7m)−r+R_M+R_L, exactly (2). Add a nonnegative slack arc from the first node to the second and prescribe this upper bound as the balance, its negative at the other node. Loops are harmless. Retain the independent internal pair choices as free bits.

All artificial unbounded arcs can have sufficiently large integral bounds. The stated target extends to this flow by (3). Keep the physical padding variables (one per pair when paired), the counts of hidden blocks and all the old bits of the four-part blocks. All kept variables have unit intervals with integer endpoints. We obtain a saturated simplex in these variables by the [flow projection argument](bridge_REPORT.md#1-milestone-1-the-nice-families-are-already-covered-by-gijswijtregts-own-theorem). Here are details for larger artificial capacities. Choose a vertex of the fibre over the kept variables. Cut every other arc to the integer unit interval containing its value, using a singleton for an integral value. The bounded flow polytope is integral and its faces have WUC by successive removal at box facets of height one. The fibre vertex remains a fibre vertex. Projection is injective on its minimal face, since a kernel direction would allow motion both ways in the fibre. For integral data in the homogenized span of that face, the preimage is integral by total unimodularity of incidence with fixed coordinates and the tight box equations. This gives independence and saturation after projection.

Now insert the old coordinates of each hidden block in turn. Use a saturated local simplex from test 2. The two distributions of count states coincide by the three-bit observation. Inside each state couple the two lists of weights greedily, finishing at least one entry at each move. Positive pairs form a bipartite forest. All pasted columns are feasible by (2) and (3). Delete the temporary counts of this block. In any signed combination whose total and retained coordinates are integral, the deleted counts are still integral since they are sums of the newly inserted old coordinates. Thus on each side the signed marginal coefficients are integral by saturation. Peeling leaves of the forest gives integral coefficients on the coupled list. Zero data similarly give zero coefficients. This proves independence and saturation at every insertion. After all insertions the complements omitted in the paired version are restored by an integral affine map with integral left inverse. WUC gives affine ICP by applying saturation to each integral target of positive degree. ∎

**Why this bypasses Theorem 54.** There is no adjacency requirement on vertices pasted at different blocks. Coupling can change all copies simultaneously. Integral recovery comes from count sums and the two marginal simplices, so the common face of the transferred vertices may have arbitrarily large dimension.

**Scope of the tests.** For equal-rank pairs with both sides uncut, the local cells are common independent sets restricted to consecutive cardinalities, their simultaneous dual equivalents, or the original common-base intersection. In the mixed independent/spanning case the two rank bounds force equality. Thus the original obstruction is retained. With four parts the fixed-weight binary states can include all six two-subsets of four positions, and their distribution need not be determined. Test 1 avoids this ambiguity by retaining the actual variables there.

**A shortcut for mixed cells.** Suppose test 1 holds and an uncut node J works as the one exceptional node in arbitrary presentations among gammoids. Then test 2 for that uncut node against a properly cut node is automatic. Indeed a truncation of J plus a singleton can be presented with J used just once. To truncate a matroid to rank k, add as many new elements as the rank drop, each matched to any old element, with every original matched to its own copy. Induce onto bases and contract all the new elements. A k-set survives exactly when it can be extended to an old basis. This uses only the constructions of [Theorem C, Lemma 2](coning_REPORT.md#2-presentations), including duality for the spanning version. The other side in the rounded lift uses just gammoids. This applies for instance by [Theorem 12](onenode_REPORT.md) through nine elements. In that range, subject to test 1, only the common independence slabs for a pair and its dual need separate verification, since the base layer is a face of a slab. The computation below checks even the mixed cells directly.

## 4. Checking the block of Theorem 54

**Theorem 58.** Both constructions of §1 using any positive number of copies of the KF-P pair have WUC and affine ICP. Simultaneous relabelling within each block and interchanging the two members independently in different blocks are allowed.

**Proof with exact enumeration.** Use type 7 and its relabelling 0,1,3,4,5,8,2,6,7 from [KF-P](nine_REPORT.md). A mask uses bit zero for point zero. Each side has 90 bases. The replay verifies ordinary basis exchange and strong orderability for all 4,005 unordered pairs of distinct bases on each side, testing all subsets of the matching. Strong orderings combine on direct sums. The cyclic flats of the first side are

    0, 14, 21, 35, 63, 193, 213, 227, 368, 457, 511.

For every proper nonempty choice S, the contraction has rank at most two, and the dual restriction has rank at most two except at 63. Such low-rank matroids are gammoids by passing from each nonloop through its parallel class of capacity one into the available rank slots. At 63 the dual restriction is transversal with three slots of masks 35,21,14. This is checked by matching all three slots and comparing the resulting sets with the complementary bases. The relabelled computation gives slots 259,41,26. This proves test 1.

For test 2 the input generator uses all cyclic-flat pairs with at least one member empty or full. It writes the two systems (3) using every subset bound, box constraints and every simultaneous choice of closed unit intervals at all binary solutions. By local integrality this misses no nonempty cell. When both counts are the entire block we choose the same interval for both. The integer verifier independently enumerates the solutions of every written list on all 512 masks. There are 527 cells, counting repeats.

**Proof algorithm.** Reuse identical vertex sets. For each face the inequalities vanishing everywhere specify its affine hull, and the inclusion-maximal nonempty proper zero sets are its facets. This follows by restricting the original inequality description to the face. The dimension computation uses integer row elimination on homogenized columns. The recursion has these cases.

1. A point needs no work. If every facet height on the vertices is zero or one, the same property holds on every face by restriction. At a nonvertex take any vertex and continue the ray through the target to a boundary facet. Height one recovers its coefficient integrally. Induction proves WUC. This ends 64,353 distinct nonsingleton faces.
2. Otherwise verify every facet recursively. If one vertex has heights at most one on all facets, use that vertex for relative interior targets. This ends 11,240 faces.
3. On six more faces the choice depends on the target. For a vertex v and facet slacks f, the first stop is at the minimum of f(x)/f(v) over f(v)>0. It suffices that a height-one facet attains it. Use the exact dictionary from [JA](adaptive_REPORT.md). In homogeneous variables impose all affine-hull equations and strict facet inequalities. At a feasible test point find a working vertex. Its failure anywhere requires some h of height at least two with

       h(v) f(x) − h(x) > 0    for every f of height one at v.

   Recurse on those conditions for each h separately. Strict inequalities are scaled to lower bounds one, including positivity of mass. This is equivalent by homogeneity for any finite branch. Empty branches are verified by integer separating combinations in the original coordinates. The run takes 40 feasible dictionary nodes over these faces.
4. Handle the 67-vertex KF-P rank-four face of cell 3 first. Any subface of this face inherits its WUC because positive terms on a supporting hyperplane must stay there. This is the one use of the adaptive two-vertex procedure below. Cells and faces using the same vertices can reuse the resulting cover.

For completeness, on that rank-four face the verifier converts lower bounds to upper bounds by complementation and drops bounds implied by one other row and the box. A bound on U with capacity a implies capacity a+|V−U| on V. Equal masks retain only the tightest bound. This reduction is exact on the rank slice and the program checks the resulting vertex list again. It runs the [JA algorithm](adaptive_REPORT.md#1-the-adaptive-criterion-proved) on every coordinate face down to three varying bits. If the remaining rank or corank is at most one the possible vertices already form a subset of a translated or complemented coordinate simplex. Otherwise split by a minimum varying literal. The region test is allowed to select any varying literal g and one or two vertices with g = 1. In the two-vertex case choose an integral slack h with h(v) = h(w)+1. Set

    a = h(x)−g(x) h(w),     b = g(x)−a.

Require nonnegative weights and f(x) ≥ a f(v)+b f(w) for every defining slack. One vertex uses weight g(x) and the analogous tests. When g is the chosen minimum literal, the boxes follow immediately and any row constant at its minimum over the eligible vertices is safe by averaging. These are the only tests skipped using that minimum. The procedure checks the complement of a successful region recursively by its first failed inequality. The residual fixes g to zero and in the two-vertex case h is tight too, giving the integral recovery above. This proves the base face without a dimension-six lookup. All remaining cases use steps 1–3. The [recorded run](../code/sync/results.txt) has zero uncovered regions. Interchanging the two sides just exchanges the two local descriptions. Theorem 57 finishes the proof. ∎

## 5. Direct simultaneous transfer at the obstructing points

**Proposition 59.** At the points of Theorem 54, the minimum literal mass can be carried on two vertices in a saturated representation. There is a simultaneous removal with integral recovery using these two and at most T+1 further vertices, where T is the number of copies. Their common face need not be small. In fact the two principal vertices alone span a smallest common face of dimension at least T by Theorem 54.

Use N = 9T, m = N+1, the notation of §1, and the old target in each first copy

    p = (10,10,11,10,10,11,12,11,11)/24,
    x = (1−ε)p + εu.

In the paired case u is constant 1/2 and ε = 1/(1000m). In the direct case u is constant 4/9 and ε = 1/(2000m). Put δ = εm. The padding has the means of Theorem 54. On the 12m cross pairs the C mean is (1−ε)7/12 + ε/2, with opposite D mean. In the direct case these means apply throughout C,D with b = 7m. Internal pairs in the paired case have mean 1/2. Then s = x₀ is a minimum literal. Take

    A = 75,    B = 113,    U = 166,    W = 174 = U + {3},
    α = 3−x(420)−2s,       β = s−α.

Here the addition in W means adjoining element 3. Use A in all copies in the first principal vertex, B in all copies in the second, with masses α,β. In the paired case always take complements on the mate copies. Use the same padding for both, at c = b and d = |D|−b. These are common vertices by (1).

In the direct case remove also one vertex of weight δ with U throughout and c = b−1, d = |D|−b+1. In the paired case use this same additional pattern with mass δ−Tε/2 and for each i use a variant with W in copy i instead of U, of mass ε/2. The variant costs exactly one unit of nullity since W contains a common basis and has size five, and the complementary part is independent in the dual. All additional vertices use the same padding.

Choose the additional padding as follows. In the paired case the principal choice sends 7m cross pairs toward C. The additional choice sends 7m−1 toward C, including all 5m omitted by the principal choice. Internal orientations can stay fixed. In the direct case choose the additional C set containing the 5m points omitted by the principal choice, and choose its D set disjoint from the principal D set. This is possible since 5m+1 ≤ 7m. Thus no literal of padding mean below 1/2 is used by both choices. Each smaller mean is at least s ≥ δ, and s+δ ≤ 1/2. All residual boxes therefore hold, and the padding counts return exactly to c = b and d = |D|−b after normalization.

In each first copy the residual numerator is

    x − αA − βB − (δ−q)U − qW,

where q is ε/2 in the paired case and zero otherwise. Divide by 1−s−δ. The result is a common old point with coordinate 0 absent and exactly three points on mask 420. The replay verifies the boxes, total, both matroids' 512 subset inequalities and positivity of the principal weights at both endpoints of the ε interval from zero to 1/10000 paired or 1/20000 direct, with δ fixed. These tests before normalization are affine in ε. The remaining paired weight is positive since T/(2m)<1.

**Recovery.** In any one first copy the rows z₀ and 3−z(420) vanish on the residual support and the additional vertices. Their values on A,B are (1,3) and (1,2). Recover α,β by a determinant of absolute value one. Then b−c recovers the total additional weight. In the paired case z_i(E_i)−4 recovers the individual W variant in each copy. All these forms are homogenized by total mass. They need only vanish on the chosen residual support. In particular 3−z(420) need not be a valid slack on the entire padded polytope.

The residual belongs to the product face of Theorem 54. Its copies are on the intersection of the two indicated proper faces of KF-P and the remaining padding is uniform on the cross choices or on C,D separately, with free internal pair orientations where applicable. For a separate certificate independent of the global cover search, the same residual simplex in each old copy works over the whole ε interval. Its masks are

    166, 172, 300, 356, 432, 404, 390.

The replay reduces its homogenized columns by integral row operations with unit pivots and prints nonnegative coefficients at both endpoints for each version. Interpolation gives all intermediate coefficients. Drop zero entries. The padding factors are covered by ordinary box slicing. Product simplices couple by the same forest argument with one state. Appending the removed vertices preserves independence and saturation by the recovery equations. ∎

## 6. Controls and limits

The K₄ graphic control fails strong orderability and the paired common intersection has no complementary bases at all halves. It cannot satisfy a universal local cover test containing that base layer. The C10P control has a primitive full-support facet normal (1,1,−2,−1,−2), excluded by [Lemma H](alln_REPORT.md) for the corresponding coordinate projection of a matroid face. Both checks are in the replay. The transfer argument uses verified local WUC and flow integrality, with no inference from IDP alone.

The general challenge is to recover simultaneous choices when the four counts have ambiguous state distributions and no flow realization on the individual variables, or to prove the local covers for unrestricted intact pairs. Theorem 58 settles the obstruction family, without settling either of those questions in general.
