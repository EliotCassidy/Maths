# Conjecture N, paired copies and sparse paving nodes

## Summary

- **PROVED, Theorem 15.** [Conjecture N](onenode_REPORT.md) is equivalent to WUC for all SBO pairs. It suffices to handle a single SBO matroid of rank m on 2m elements against a partition into m pairs. For the SBO matroid one may require arbitrarily high connectivity, the all-halves point interior in the SBO base polytope, and even test WUC only at interior points there. For affine ICP alone the paired reduction still works when all points are tested.
- **PROVED with computer-assisted base cases, Theorem 16.** Allow one **SBO sparse paving node of arbitrary rank and size**, and any number of gammoid-covered nodes, P7 and P7* in the two presentations. Then the common-base polytope has WUC and affine ICP in every degree. In particular this holds against every gammoid. The only finite cases used have at most eight elements (138 types). It closes the central sizes left by [Theorem SP](weak_REPORT.md#4-sparse-paving-matroids) for these partners.
- **PROVED, local statement.** For rank at least five in the even central size one vertex avoids all exceptional-node blockers with the full SBO exchange hypothesis on the other nodes. From rank four in the odd central size we obtain one vertex or two with adjacent traces. A planar argument extends the two-vertex step from gammoid-covered nodes to P7 and P7*.
- **PROVED, Proposition 17.** A sufficient condition on two traces at a time extends the partner class recursively, with no bound on rank or facet heights.
- **OPEN.** The odd two-vertex step with general 𝒦ˢ nodes, unrestricted Conjecture N and the Gijswijt–Regts question. The latter asks for ICP. The equivalence for WUC does not identify ICP with WUC.

[Checks and controls](../code/nodecube/README.md). These are internal research results.

## 1. Theorem 15

A node in [the presentation definition](coning_REPORT.md#2-presentations) may itself be a direct sum. All nodes in Conjecture N are SBO. A matroid so presented is SBO too. Indeed lift two bases, take strong orderings on the two node sums, and join the matching edges at internal elements of the symmetric difference. Each external difference element is an endpoint of a path to an opposite difference element. Exchanging any set of whole paths works in both node sums. Common elements are fixed, so this gives the required strong ordering. Thus WUC for SBO pairs implies Conjecture N.

Conversely, let M,L be SBO of the same rank on a set E of size n. On two copies take A = M ⊕ L* and pair each element with its copy, requiring one per pair. This partition matroid is a gammoid. The common bases are exactly

    (v, 1−v)   for v a common base of M,L.

The map on homogenized columns is (d,z) ↦ (d,z,d·1−z). It has an integral left inverse, so it preserves and reflects saturation, independence and integral representations of each degree. This proves the equivalence already for paired partners.

**Connectivity and interior.** Fix an integer b ≥ max(1,2n). Add b free coextensions C to A, then b free extensions D. Write N for the result, of rank m = n+b. These operations preserve SBO by duality and [principal extension](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2). Pair C bijectively with D. The face selecting C and avoiding D gives back exactly the preceding construction by contraction and deletion. WUC and ICP descend to faces since every positive term must belong to the same face.

For a subset S write X for its old part and d = |S ∩ D|. Its rank is

    r_N(S) = min(m, |S|, r_A(X) + b + d).

Indeed successive free extensions add their number inside the set up to the rank cap. Dualizing gives the coextension formula min(|S−D|, r_A(X)+b), yielding the display. Thus r_N(S) ≥ min(|S|,b). If one side of a cut spans, the connectivity λ is at least min(b,|S|,|Sᶜ|). Otherwise, if both sides take the third term, λ ≥ 2b by subadditivity of the old ranks. If one takes its size and the other the third term, λ ≥ b since |S| ≥ n−r_A(Xᶜ) + d for the side taking its size (Xᶜ here means the old complement). If both take size then λ = m. This proves the stated connectivity bound.

Every set of size at least 2b spans, since the third term is at least |S|−n: the nullity on the old part is at most n and there are at most b elements of C. Hence for 0 < |S| < 2m the rank is strictly greater than |S|/2, by the bound min(|S|,b) below 2b. The all-halves point is interior relative to the rank equation and satisfies the pair equations. Mixing toward it approaches every point of the intersection by such interior targets. The union of saturated simplices is finite and closed. This last density argument concerns WUC. ∎

In particular a face of one large connected node can encode two unrelated difficult matroids. The size argument in §3 of Theorem 12 controls this for nine elements. It would need a new ingredient in arbitrary size. The paired construction without padding also transports [KF-P](nine_REPORT.md) verbatim, including its failure of single-vertex recovery. The padding puts that obstruction on a face.

## 2. Setting for Theorem 16

First suppose all other nodes are gammoid-covered. Use the presentations of [Theorem C](coning_REPORT.md). A gammoid-covered node can be replaced at the target by a gammoid cell containing its local point. All resulting common bases are still old common bases. Expand each gammoid by Lemma 2 into rank-one uniform nodes and loops. For each projection take a vertex of the fibre and use Lemma 3 there. This is possible since every common base lifts and matroid intersection is integral. It suffices to cover a point x for two node sums with one exceptional node N, all other nodes rank-one uniform or loops.

Induct on the size of N and then the dimension of the minimal common face F at x. With no exception use Theorem C. With rank or corank at most two the node is a gammoid. Here and below a dual node can be moved to the other side using complementary pairs as in Lemma 2, or simply complement both node sums. In the latter case the ordinary nodes may also have corank one, still given by the box and a sum equation. Thus take n = |N| ≥ 2r for r = rank N.

For r ≥ 3 and n ≤ 7, or (n,r) = (8,4), once we have passed to the interior as below we use only the proof trees of [Theorem 12](onenode_REPORT.md). There are 5, 10 and 123 sparse paving SBO types at (6,3), (7,3) and (8,4). The [replay](../code/nodecube/README.md) filters the loopless census by pairwise intersections of nonbases and independently checks the trees. The generator is exhaustive by single-element extension starting with a basis, as in [KF §1](nine_REPORT.md). The trees give a vertex reaching a height-one event on or before every higher blocker as in Proposition 8 of [the Y₈ report](y8pair_REPORT.md). Removing it to its first event works by the same face induction, including the ordinary nodes as in Theorem C. No nine-element enumeration is needed.

For rank and corank at least three, N is connected. A component with a circuit has rank at least r−1, loops are impossible and coloops are excluded by duality. Its base polytope has the box bounds, rank equation and

    f_H(y) = r−1−y(H) ≥ 0

for each nonbasis H of size r. Indeed all smaller sets are independent and every larger set spans. Each H is a circuit-hyperplane and distinct H,K meet in at most r−2 elements. On a facet one can replace N by a deletion with a loop, a contraction with a coloop, or the two uniform matroids on H and its complement of ranks r−1 and 1. The minors stay sparse paving and SBO. Thus assume x interior on N.

Take s the smallest positive literal x_e or 1−x_e in the **whole** system, g the corresponding affine functional. Then 0 < s ≤ 1/2 and s ≤ x_e ≤ 1−s on N. A vertex of F is called eligible if g = 1. In any representation of x by vertices their total weight is s. Write v for a vertex or its trace on N when unambiguous. Call H a blocker of v if

    δ_H := f_H(x) < s f_H(v).

An eligible vertex without blockers can be removed with weight s. The normalized residual is feasible since all box bounds hold, the other node equations are preserved and the displayed inequalities hold. It stays in F and has g = 0. Induct there and adjoin v, recovering its coefficient by g. Throughout, integral affine forms act on homogenized columns. An integral recovery equation gives both independence and saturation together with the inductive simplex.

Write E for the ground set of N. For distinct H,K put j = r−2−|H ∩ K|. Bounding the intersection above by (r−2−j)(1−s) and the outside of the union below by (n−r−2−j)s gives

    δ_H + δ_K ≥ (n−4)s + j(1−2s).                         (1)

Call H critical if δ_H < (r−1)s. Only critical sets can block. If none is critical there is no blocker. If just one is critical it cannot block all eligible vertices, since each blocked vertex has f_H(v) > δ_H/s while their eligible mass would be s. This settles n ≥ 2r+2 by (1). Assume at least two critical sets and all eligible vertices blocked.

## 3. Exchange with the exceptional node omitted

Replace the two node sums by their faces at x. The common bases now give F. All summands stay SBO, and N stays unchanged. Temporarily allow **all** r-subsets on N, retaining all other face constraints. The traces of these relaxed vertices with g = 1 form the bases of a matroid P on the node ground set.

Indeed take any two lifts. The strong orderings on the opposite side and on the other summands of the same side give disjoint alternating paths pairing their trace differences, as in [(E)](onenode_REPORT.md#1-the-argument-for-one-node). Each path starts at a trace difference and ends at an opposite difference, since both end edges use the opposite side. Swapping any collection of paths respects all imposed matroids. The coordinate of g is unchanged, so this gives strong basis exchange for P. Every P-base which is an N-base lifts to an eligible vertex of F.

With one g = 1 lift and one g = 0 lift, omit the path containing the coordinate of g if there is one. All subsets of the remaining paths give a cube of P-bases, starting at the first trace. At least the trace distance minus one paths are available, distance meaning |v−u| for sets of equal size. Thus any g = 0 trace is at distance at most one from some P-base. These facts also apply when g is internal to N.

In any such cube, adjacent vertices cannot both be N-nonbases. Nor can a three-dimensional subcube alternate bases and nonbases by parity. Contract the common r−3 points and delete all but the six varying points. The four forbidden transversals force all twelve nontransversal triples to be bases, since each is adjacent to a forbidden transversal. The resulting rank-three matroid is M(K₄). To see this, label the three pairs by opposite edges, interchanging one pair if necessary so the four forbidden triples are the triangles. This is impossible for an SBO minor. For instance the half vector is the average of the four allowed transversals but none has an allowed complement, contradicting IDP for an SBO pair with the partition matroid.

## 4. Even size n = 2r, r ≥ 5

Here we prove existence of an eligible vertex without blockers. This part uses only the SBO path property outside N.

By (1) at most one critical set H has δ_H < (r−2)s. If there is such an H, then δ_H > (r−3)s by comparison with a second critical set. It can block only traces meeting H at most once. Every other blocker K requires the trace to equal its complement. Two adjacent traces cannot both be complements of nonbases.

We first produce an eligible trace v such that **every neighbor of v in the basis graph of P is an N-nonbase**. Without H, any eligible trace works. With H, it suffices to find an eligible trace meeting H at least three times. Then neither it nor its neighbors can be blocked by H.

To see existence, let i be the maximum size of the intersection of a P-base with H. Since g = 0 traces differ by at most one exchange from P-bases,

    i + 1−s ≥ x(H) > r−1−(r−2)s.

Hence i > (r−2)(1−s)+s ≥ 2 for r ≥ 5. If any maximizer is allowed by N we are done. Otherwise there is a unique maximizer V. Indeed two distinct maximizers have a path cube between them, all single switches having nonpositive change in H and total change zero, hence all zero. This would give adjacent nonbases. No P-base can then contain a point of H−V, since switching that point into V by a single basis exchange would preserve or increase the maximum. Thus x(H−V) ≤ 1−s, so x(H) ≤ (i+1)(1−s). This rules out i = 3 since r−1−(r−2)s ≥ 4−3s. For i ≥ 4 any P-neighbor of V is an N-base meeting H at least three times. There is a neighbor, since there is an eligible vertex and V is forbidden.

Now at v the single switches of P form a matching. Two sharing an endpoint would give adjacent N-nonbases. Write k for its size. Every P-base is obtained by a subset of this matching, by the path cube from v. Conversely the whole matching can be switched independently. For each incoming element its fundamental circuit at v consists of it and its sole exchange partner, so the two are parallel. Thus P has k pairs and 2r−2k fixed elements.

Each fixed element differs from its fixed value with probability at least s. Only g = 0 traces can differ and at most two fixed elements can change. Therefore (2r−2k)s ≤ 2(1−s). But K, the complement of v on the node ground set E, is critical, and

    (r−1)(1−s) < x(K) ≤ k + 1−s,

using the distance bound from §3. If k ≤ 2 the first inequality on fixed elements gives s ≤ 1/4 and the second gives (r−2)(1−s) < 2, impossible.

Take any three switches. All three singleton flips are N-nonbases. Hence the double flips are N-bases and so is the triple flip by the excluded parity pattern. Each double is adjacent to the triple. With no H this is impossible. With H, adjacent allowed traces must include one meeting H at most once.

Write a = |v ∩ H| ≥ 3. If a ≥ 4, every double meets H at least twice and therefore is the complement of an N-nonbase. So is v. On the **complementary** three-cube the empty and all double switches are now forbidden, the excluded parity pattern.

This leaves a = 3. For H,K we have j = 1 in (1). Thus

    (2r−4)s + 1−2s ≤ δ_H + δ_K < (2r−3)s,

so s > 1/3. The fixed element bound now gives k ≥ r−1 ≥ 4. Every triple of switches must have at least two decreases in H, since otherwise the triple and a double meet H at least twice. There are at most three decreases and at most one other switch. Hence k = 4, all three points of v ∩ H switch out of H, and the fourth switch cannot increase the count (take it with two decreases and compare to the double consisting of it and one decrease). No switch brings a new point of H into v. But then x(H) ≤ 3(1−s) + 1−s, again impossible. This proves the even case.

## 5. Odd size n = 2r+1, r ≥ 4

By (1) every critical H has δ_H > (r−2)s. Thus a blocked trace v misses its blocker H entirely. It misses exactly one such H, since the complement of v has size r+1. Put ε_H = (r−1)s−δ_H. Distinct critical H,K satisfy

    0 < ε_H < s,     ε_H + ε_K ≤ s.                         (2)

We claim that two eligible traces adjacent by a single switch have different blockers for some choice of traces. Suppose otherwise. In any square of a path cube in P two adjacent allowed traces must miss the same H. The switch between them therefore uses the unique point outside both the first trace and H. At each end the other switch in the square uses a different incoming point, necessarily in H. Both opposite vertices must therefore be forbidden, contradicting adjacency. Thus every square alternates, so no three-cube exists by §3.

In fact P has diameter at most two, and any distance-two pair has the same allowed or forbidden status, by taking a path cube between its endpoints. If the diameter is at most one, fix an eligible v. Every trace is within distance two of v, by §3. Yet for its blocker H,

    x(E−v) ≥ x(H) + s > (r−1)(1−s) + s ≥ 2,

since r ≥ 4 and s ≤ 1/2. This is impossible.

Otherwise fix a square in P. Its two forbidden corners are opposite. Every allowed P-base must be adjacent to **both** forbidden corners, since distance two preserves status. Thus it contains their intersection I of size r−2 and is contained in their union U of size r+2. Indeed a common neighbor of two sets at distance two must perform one of the two removals and one of the two insertions. The same argument for the allowed corners gives the identical I,U for every forbidden P-base. Fix an allowed corner v. Only two points of U are outside v, and a g = 0 trace adds at most one point outside U. Hence

    x(E−v) ≤ 2(1−s) + (1−s),

contradicting the strict lower bound above. This proves the claim.

Lift the two adjacent traces to eligible vertices v,u with respective blockers H,K. Only the traces need be adjacent. The heights on H are r−1 and r−2 in that order, since u cannot miss H too. The heights on K are reversed. Use

    α = s−ε_H,     β = ε_H,     y = (x−αv−βu)/(1−s).

The box bounds hold since α,β are positive and total s. The ordinary nodes impose only sums and box bounds. On H the weighted heights sum to (r−1)s−β = δ_H, and on K to (r−1)s−α ≤ δ_K by (2). Every other rank row of N is safe since neither trace is blocked by it. Thus y is feasible, lies in F and satisfies g(y) = f_H(y) = 0. Induct on its smaller face. On v,u these two equations have matrix

    [ 1    1   ]
    [ r−1  r−2 ]

of determinant −1. They recover both coefficients integrally and uniquely. Adjoining v,u to the residual simplex gives a saturated simplex at x. This proves the gammoid-covered case. ∎

## 6. Adding P7 and its dual

We give details since two vertices need not have adjacent traces on any other node. Allow P7 and P7* anywhere among the ordinary nodes, inducting on their number before the previous induction. In the calculations below use complemented coordinates locally for P7*. Its line slacks then act as integral affine functions of the original variables. If a P7 point is in a gammoid cell already, substitute it and project as in §2. Otherwise for any single vertex we can use [Theorem C and its P7 proof](coning_REPORT.md#5-p7-by-hand) up to the desired weight. An earlier cell wall gives induction with fewer P7 nodes, and an earlier original facet at height one gives induction on face dimension. The same holds for a tie. Hence the single-vertex steps of §§2–4 still apply. In §3 we use the strong orderings on the face summands, which may now include minors of P7. The small proof trees allow P7 among the other nodes, by the same single-vertex argument. Complementing the system preserves the number of these nodes.

Take the remaining two vertices v,u of §5, and put b = r−1 ≥ 3. In the plane of removed weights consider

    D = { α,β ≥ 0,  α+β ≤ s,
          bα+(b−1)β ≤ δ_H,  (b−1)α+bβ ≤ δ_K }.

Throughout D the residual satisfies every condition except possibly P7 line bounds. The single-vertex steps on the axes are available up to λ_v = δ_H/b and λ_u = δ_K/b respectively, the first obstructions in N. If an earlier height-one or cell event permits induction we are done. Otherwise each P7 line slack δ and its heights h_v,h_u satisfy

    δ ≥ max(h_v λ_v, h_u λ_u).

This follows directly from feasibility of both axis endpoints, guaranteed by the ray condition when no earlier step works. If h_v > h_u, then h_v ≤ 2 ≤ b implies

    h_v α + h_u β ≤ (h_v/b)(bα+(b−1)β) ≤ h_v λ_v.

The reverse case is symmetric. Thus only **equal positive heights** can cut D. Let c be the minimum of s and all δ/h with h_v = h_u = h > 0. Then c ≥ max(λ_v,λ_u). All points of D with total weight at most c are feasible. The slice with total c is nonempty since D contains a point of total s by (2). If c = s finish as in §5. If a limiting row has height one, take an endpoint of this slice. Its sum equation comes from that row. The second equation, if both weights are positive, comes from H or K and has coefficient difference one. This again gives integral recovery on the smaller face. A zero weight needs only the sum equation.

It remains to consider a limiting P7 line l with both heights two. Both local bases miss l. There is a **single** gammoid cell G covering the whole facet at l, with additional bounds

    y(T₁) ≤ 1,   y(T₂) ≤ 1,   y(T ∪ {p}) ≤ 2,

where T is the complement of l, partitioned into T₁,T₂, p ∈ l, and both bases meet both parts. Indeed use [the construction of R3](coning_REPORT.md#4-rank-three-theorem-r3). In its P7 notation, for l = 1cc′ take p = 1 and the parts {a,b} and {a′,b′}. For l = L each base consists of 1 and two points of L′. They share a point a′ of L′ after renaming. Take p = a and isolate a′ in one part. The case L′ is symmetric. The three bounds above together with the old polytope give exactly G, by its parallel classes and its two long lines. At the facet y(T) = 1 all three hold.

On our two vertices the excesses over these three bounds are zero or one in each coordinate. Thus, inside the feasible region, membership of the normalized residual in G requires just

    α ≥ A,    β ≥ B,    α+β ≥ C

for nonnegative thresholds (take maxima with zero). Indeed a bound y(S) ≤ d requires α(v(S)−d)+β(u(S)−d) ≥ x(S)−d. Rows with both excesses zero are automatic since the entire slice at c is in G.

If A+B ≥ C, take (A,B). It is feasible by downward closure from any point of the slice at c. Every positive weight is recovered from a tight individual cell bound. If A+B < C, take an endpoint of the interval of such points in D with sum C. This interval is nonempty by decreasing the weights from the slice at c while respecting A,B. The sum is recovered from a tight cell bound. If both weights are positive the endpoint gives also a tight individual cell bound or a tight H or K row, again with determinant ±1.

Replace the chosen P7 by G at this residual and induct on the number of P7 nodes. Every recovery equation used above vanishes on the inductive support, since it comes from a tight bound valid in the substituted system. A zero total weight just substitutes the cell at x. This completes Theorem 16. ∎

## 7. A sufficient condition for more general partner nodes

**Proposition 17 (PROVED, conditional criterion in arbitrary rank).** Theorem 16 continues to hold with any number of additional SBO nodes satisfying the following recursive test. It only inspects one matroid at a time. At level zero allow gammoid-covered matroids. At a positive level take an SBO matroid R. For each rank facet with slack h, each pair of bases V,U (possibly equal) with h(V), h(U) ≥ 2, and each point z on that facet, require a matroid G with the following properties.

1. G has a presentation using lower levels and z ∈ B(G) ⊆ B(R).
2. Inside B(R), the cell B(G) is specified by finitely many integral affine inequalities ψ ≤ 0 with ψ(V), ψ(U) ∈ {0,1} for every added row.

The cell and its rows may depend on all four data. The P7 construction in §6 meets this test, and complementing coordinates covers P7*. Unequal heights of arbitrary size are allowed. We do not know that the test holds throughout 𝒦ˢ.

*Proof.* Induct first on the multiset of positive levels, replacing any chosen cell by its presentation and using projection at a fibre vertex. Expand level zero as in §2. Use the same induction on exceptional size and face dimension within each multiset. The full class is closed under duality by complementing inequalities and dualizing presentations using complementary pairs at level zero. With no exceptional node a vertex target needs no step, and otherwise the one-vertex argument below applies up to the first positive literal event that changes on the ray. All exchanges of §3 use only SBO.

On a single removal ray, if a partner facet stops us at positive height one, use the smaller face. For a first stopping facet at height at least two apply the test with V = U the local trace. Up to that stop the residual is inside B(R). Therefore the cell rows reduce to lower bounds on the removed weight, or impose no constraint. Enter the cell at the largest lower bound or at zero. A positive entry has a tight row with excess one and hence integral recovery. This proves the single-vertex steps and the axis feasibility in §6 whenever induction has not already applied.

Use the polygon D of §6. A partner rank inequality with heights h_v,h_u having minimum at most one cannot cut D unless both are one. Indeed if h_v > h_u and h_u ≤ 1, then h_u/h_v ≤ 1/2 ≤ (b−1)/b. Use the axis bound exactly as in §6, and similarly in reverse. Rows of equal height one impose a cap on the total weight. Include those caps, and let d ≤ s be the resulting maximum total on D.

If D up to total d is feasible for every partner, choose an endpoint at d, using the active sum row and if needed H or K. Otherwise consider the largest c ≤ d such that **every** point of D up to total c is feasible. Such c exists by closedness and scaling toward zero. It is positive since the vertices lie in the minimal face, so every originally tight inequality has zero height at both. Some partner facet of heights at least two is tight at a point of total c. Indeed take infeasible points of D of totals decreasing to c, pass to a common violated row and a limit, and use the preceding exclusion of other rows.

Apply the test at that point. On D up to total c, the extra cell rows reduce to α ≥ A, β ≥ B, α+β ≥ C, as in §6. There is at least one feasible point of total c satisfying them. That one point suffices for the downward moves in §6. If A+B ≥ C, use (A,B). Otherwise decrease to total C and take an endpoint subject to A,B in D. The **whole** slice of D at C is feasible before imposing the cell bounds because C ≤ c. Thus no extra partner row is needed in the endpoint determinant. The same integral recovery and lower-level substitution finish the proof. ∎

## 8. Scope and controls

For a single vertex the ray condition at other nodes permits an earlier event there as in Theorem C. For two vertices the ordinary-node feasibility check used α+β = s and the box. A general 𝒦ˢ node may impose an additional rank inequality. Its two separate ray certificates do not directly give a certificate for this mixture. Also a sparse paving node of even size can have odd-size minors. The even local argument alone consequently does not give the full partner class by induction.

The M(K₄) control is excluded exactly in §3. C10P violates the necessary projection property for faces in [Lemma H](alln_REPORT.md), so it has no such presentation. The paired reduction preserves any failure, including the M(K₄) obstruction if SBO is dropped. It gives no reason for a universal one-base rule, even with a partition partner. See [the 14-element examples](convt_REPORT.md#2-rule-1-fails-for-sbo--partition-into-pairs-refuted).
