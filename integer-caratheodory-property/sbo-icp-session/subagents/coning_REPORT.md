# Coning over cells: P7 and other non-gammoids in every rank

## Summary

B(M) is the base polytope of M, and WUC means that every point of B(M₁) ∩ B(M₂) lies in a saturated (index-one) simplex of common bases. WUC gives affine ICP in every degree.

- **PROVED, Theorem C (every rank, every labelling).** There is an explicit class 𝒦 of matroids, defined by a condition on **one matroid at a time**, such that any two matroids built from members of 𝒦 have WUC. The allowed constructions are direct sums, 2-sums, duals, minors by non-loops and non-coloops, bipartite induction and contraction, in any number and order. All gammoids are included. Nothing is assumed about how the two matroids are labelled relative to each other.
- **PROVED, Theorem P7.** P7 is in 𝒦, by a hand argument with two cases. Hence WUC and affine ICP hold in every degree for
  1. P7 against any gammoid or gammoid-covered (GC) matroid;
  2. P7 against P7 in every relative labelling;
  3. any two matroids of the same rank assembled from any number of copies of P7, P7* and gammoids by the constructions above, for example two arbitrary trees of 2-sums.

  The earlier families of non-gammoid pairs of unbounded rank ([JR](routing_REPORT.md), [JC](cycle_REPORT.md)) were specific pairs. Here any two members can be combined, in every labelling.
- **PROVED, Theorem R3.** A simple criterion on the long lines puts a rank-three matroid of any size in 𝒦.
- **COMPUTER-ASSISTED, Theorem E8.** Every connected SBO matroid on at most seven elements, and 599 of the 602 connected SBO types of rank three or four on eight elements, lie in the class of Theorem C. The three exceptions are listed in section 6. Certificates were checked by a program sharing no code with the search.
- **COMPUTER-ASSISTED, Corollary N9.** Of the 2,714 rigid rank-four types on nine elements, 1,227 are in 𝒦: the 942 GC types and 285 of the 462 further types of [KG](gcnine_REPORT.md). So are all 36,830 GC types among the 52,092 3-connected ones. All pairs among these, and all pairs of larger matroids built from them, have WUC with no computation on pairs.
- **UPDATE.** The three exceptions of E8, every SBO matroid of rank three and many sparse paving matroids are now settled against all of ⟨𝒦⟩ by a weaker condition that allows one such node at a time: [weak nodes](weak_REPORT.md).
- **OPEN.** The general conjecture. Three types on eight elements are not in the class as far as we know, and most of the 1,310 rigid nine-element types left open by [KG](gcnine_REPORT.md) have not been tested. The few we tried were not certified (section 7). We have no proof that every SBO matroid is in 𝒦, and no argument in this report uses SBO itself.

[Reproduction](../code/coning/README.md). These are internal checks. No external review is claimed.

## 1. Why the earlier method stops at P7

[Theorem GC](vconj_REPORT.md) needs B(M) to be a union of gammoid polytopes. The centre (3/7,…,3/7) of B(P7) is in none of them ([gcnine](gcnine_REPORT.md), section 4). So a target near the centre must first be moved. We remove a common base v, moving the target away from v, until some node enters a smaller cell. Two things must be right:

1. the wall crossed must be at lattice height one from v, so that adding v back to a saturated simplex on the wall keeps it saturated;
2. with several nodes, all other nodes must still be inside their polytopes at that moment.

Point 2 is why a condition is required for **every** base v of a node: the partner decides which bases v are available. A condition that holds only for a good choice of v settles one P7 against gammoids but not P7 against P7.

## 2. Presentations

A *node sum* on a finite set X is a direct sum of matroids (nodes) on the blocks of a partition of X. A **presentation** of a matroid M on E consists of a finite set Y disjoint from E, a node sum A on E ∪ Y and a node sum C on Y with

 bases(M) = { X ∩ E : X a base of A, X ∩ Y a base of C }.

**Lemma 1 (PROVED).** Let M₁, M₂ on E have presentations (A₁, C₁), (A₂, C₂) with disjoint Y₁, Y₂. Put Ê = E ∪ Y₁ ∪ Y₂, N̂₁ = A₁ ⊕ C₂ and N̂₂ = C₁ ⊕ A₂. The common bases of M₁, M₂ are exactly the sets X ∩ E for common bases X of N̂₁, N̂₂.

*Proof.* A₁ lives on E ∪ Y₁ and C₂ on Y₂. C₁ lives on Y₁ and A₂ on E ∪ Y₂. So X is a common base iff X ∩ (E ∪ Yᵢ) is a base of Aᵢ and X ∩ Yᵢ is a base of Cᵢ for i = 1, 2. The sets Y₁, Y₂ are disjoint, so the two conditions can be met independently for a given X ∩ E. ∎

**Lemma 2 (PROVED).** Let 𝒩 be a class of matroids containing U₀,₁ and all U₁,ₙ. The class ⟨𝒩⟩ of matroids with a presentation by nodes from 𝒩 is closed under direct sums, duals, contraction of a non-loop, deletion of a non-coloop, 2-sums, and induction through a bipartite graph onto bases. It contains all gammoids.

*Proof.* Let M have presentation (A, C) on E ∪ Y.

- *Direct sum.* Take unions.
- *Contraction and deletion.* Move z into Y and add to C the node U₁,₁ or U₀,₁ on {z}.
- *Dual.* Take a copy e′ of each e. Let A′ = C ⊕ ⨁ₑ U₁,{e,e′} on Y ∪ E ∪ E′ and C′ = A on E ∪ Y. A set satisfying both contains exactly one of e, e′, and its part in E runs over the bases of M. So its part in E′ runs over the complements.
- *2-sum of M₁, M₂ along p₁, p₂* (neither loops nor coloops). Move p₁, p₂ into Y and add the node U₁,{p₁,p₂} to C₁ ⊕ C₂. The sets are B₁ ∪ B₂ − {p₁,p₂} with exactly one of p₁ ∈ B₁, p₂ ∈ B₂, which are the bases of the 2-sum.
- *Induction.* Let Γ join E to the ground set F of M, and let N have as bases the sets matched in Γ onto a base of M (we assume there is one). For every edge et of Γ take a new element (e,t), for every t ∈ F an element t̄ and for every e ∈ E an element fₑ. Put
  A′ = A ⊕ ⨁ₜ U₁,{t̄}∪{(e,t)}ₑ ⊕ ⨁ₑ U₁,{e,fₑ} and
  C′ = C ⊕ ⨁ₜ U₁,{t,t̄} ⊕ ⨁ₑ U₁,{fₑ}∪{(e,t)}ₜ.
  Then e is chosen iff fₑ is not, iff exactly one (e,t) is chosen. Also t is chosen iff t̄ is not, iff exactly one (e,t) is chosen. So the chosen edges match the chosen subset of E onto a base of M.
- *Gammoids.* Every gammoid is T/Z with T transversal, presented by r(T) sets, and Z independent in T. T is induced onto the base of a free matroid, a sum of nodes U₁,₁. Elements of Z are contracted one at a time and are never loops. ∎

**Lemma 3 (projection, PROVED).** Let N̂₁, N̂₂ be matroids on Ê ⊇ E, Q = B(N̂₁) ∩ B(N̂₂), π the projection to the coordinates E. Let x̂ be a vertex of the fibre {ŷ ∈ Q : π(ŷ) = x} and let x̂ be in the relative interior of a saturated simplex with vertices W, common bases of N̂₁, N̂₂. Then π(W) is a saturated simplex containing x.

*Proof.* Let F be the minimal face of Q containing x̂. Then W ⊆ F. If π were not injective on aff F, x̂ could be moved both ways inside F and the fibre, and would not be a vertex. So π is injective on the linear span of F × {1}, and π(W) is affinely independent.

Let (z,k) be integral in the span of the (π(w),1), w ∈ W, say (z,k) = Σ c_w (π(w),1). Adding a large integral multiple of Σ(w,1) we may assume all c_w ≥ 0. Put ŷ = Σ c_w w ∈ kF. The set R = {ŷ′ ∈ kQ : π(ŷ′) = z} is an intersection of two integral base polyhedra with an integral box, so R has integral vertices (Edmonds, Frank). F arises from Q by making some integral valid inequalities tight. Hence R ∩ kF is a face of R, and it is the single point ŷ by injectivity. So ŷ is integral. As W is saturated, all c_w are integers. ∎

## 3. The class 𝒦 and Theorem C

For a set S and a matroid G on the same ground set, the *wall* of G at S is B(G) ∩ {y(S) = r_G(S)}.

**Ray condition for N relative to a class 𝒢.** For every base v of N, every point p ≠ v of B(N) satisfies one of:

- (cell) p ∈ B(G) for some G ∈ 𝒢 with bases(G) ⊆ bases(N);
- (wall) p lies on a segment from v to a point of the wall of such a G at some S with |v ∩ S| = r_G(S) + 1;
- (facet) p lies on a segment from v to a point y ∈ B(N) with y(S) = r_N(S) and |v ∩ S| = r_N(S) − 1 for some S, or with y_e = 0 for some e ∈ v.

**Star condition.** For every base v of N and every facet y(S) = r_N(S) of B(N) with |v ∩ S| ≤ r_N(S) − 2, every point q of that facet lies in B(G) for some G ∈ 𝒢 with bases(G) ⊆ bases(N) and r_G(v) ≥ r − 1.

**Lemma 4 (PROVED).** The star condition implies the ray condition.

*Proof.* Let p ∈ B(N), p ≠ v, and let q be the last point of B(N) on the ray from v through p. Some facet inequality is tight at q and not at v. If it is y_e ≥ 0, or y(S) ≤ r_N(S) with |v ∩ S| = r_N(S) − 1, we are in case (facet). Otherwise take G for this facet and q. Since r_G(v) ≥ r − 1, some base b of G has |v ∩ b| ≥ r − 1. So |v ∩ S| ≤ |b ∩ S| + 1 ≤ r_G(S) + 1 for all S. If p ∉ B(G), then G has bounds violated at v, all by exactly one, and the segment from p to q enters B(G) at a point w where one of them becomes tight. A bound tight at w and violated just before is violated at v. So w is in the wall of G at S with |v ∩ S| = r_G(S) + 1, and p is between v and w. ∎

**Definition.** 𝒦₀ is the class of gammoids. 𝒦ⱼ₊₁ consists of 𝒦ⱼ and all matroids N satisfying the ray condition relative to ⟨𝒦ⱼ⟩. 𝒦 is the union of the 𝒦ⱼ.

**Theorem C (PROVED).** Any two matroids M₁, M₂ ∈ ⟨𝒦⟩ on the same set have WUC, hence affine ICP in every degree.

**Covered matroids.** If B(M) is a union of polytopes B(N) with N ∈ ⟨𝒦ⱼ⟩ and bases(N) ⊆ bases(M), then M satisfies the ray condition through case (cell) alone, so M ∈ 𝒦ⱼ₊₁. In particular every GC matroid is in 𝒦₁, and Theorem C contains [Theorem GC](vconj_REPORT.md).

*Proof.* Take presentations by nodes of 𝒦. Replace every gammoid node other than U₀,₁, U₁,ₙ by its presentation from Lemma 2. Substituting a presentation for a node is allowed on either side: the new sets go to Y, and the part C to the other side. By Lemma 1 the common bases of M₁, M₂ are the projections of those of a pair (N̂₁, N̂₂) of node sums, where each node is U₀,₁, some U₁,ₙ, or has a level j ≥ 1. By Lemma 3 it suffices to prove:

(∗) *every point x of Q = B(N̂₁) ∩ B(N̂₂) lies in the relative interior of a saturated simplex of vertices of Q.*

The vertices of that simplex automatically lie in the minimal face F(x). Vertices of Q are common bases by Edmonds' theorem. We use induction on the multiset of levels of the nodes (a node may be replaced by finitely many nodes of lower levels, a well-founded order), and then on dim F(x).

If x is a common base we are done. Otherwise pick any vertex v of F(x). Then x_e > 0 for e ∈ v, and x_e < 1 for some e ∈ v. For a node N of level j ≥ 1 let p and v_N be the restrictions of x and v.

*Step 0.* Suppose p ≠ v_N and p ∈ B(G), G ∈ ⟨𝒦ⱼ₋₁⟩, bases(G) ⊆ bases(N), for some node N. Replace N by G. The point x lies in the smaller polytope, since both base polytopes contain it. Substitute the presentation of G and choose a vertex x̂ of the fibre over x, which is nonempty because x is a convex combination of common bases and each of them lifts. The multiset of levels has decreased, so (∗) holds for x̂, and Lemma 3 gives a saturated simplex for x. Its vertices are common bases of the old pair.

*Step 1.* Otherwise, for each node N of level ≥ 1 with p ≠ v_N case (wall) or (facet) holds. Write p = λ_N v_N + (1−λ_N) w_N accordingly. Then λ_N < 1. Also λ_N > 0: p = w_N would mean p ∈ B(G) in case (wall), and in case (facet) that a facet contains p but not v_N, contradicting v ∈ F(x). Let λ be the minimum of all λ_N and of all x_e, e ∈ v. So 0 < λ < 1. Put x′ = (x − λv)/(1−λ).

*x′ lies in Q.* It is nonnegative, and all node ranks are right, which is all that nodes of rank ≤ 1 require. For other nodes the restriction of x′ is on the segment from p to w_N, or equals v_N, hence in B(N). **This is where the minimum over all nodes is used, and why every v must be admissible for every node.**

*x′ lies on a wall of height one.*

 (a) If λ = x_e, then x′_e = 0 and v_e = 1. As x is between v and x′ and in the relative interior of F(x), we have x′ ∈ F(x), so F(x′) ⊆ F(x). Moreover v ∉ F(x′), so the dimension drops. By induction x′ has a simplex σ in F(x′), and g(y) = y_e vanishes on σ with g(v) = 1.
 (b) If λ = λ_N in case (facet), the same holds with g(y) = r_N(S) − y(S) or g(y) = y_e.
 (c) If λ = λ_N in case (wall), replace N by G as in step 0. The new pair has a smaller multiset, and x′ belongs to its polytope Q′ since w_N ∈ B(G). So x′ is in the relative interior of a saturated simplex σ of common bases. Since x′(S) = r_G(S) is the maximum over Q′, all vertices of σ satisfy y(S) = r_G(S). Put g(y) = y(S) − r_G(S). Then g = 0 on σ and g(v) = 1.

*Coning.* In every case g, homogenized by the level coordinate, is an integral linear functional with g = 0 on σ and g(v,1) = 1. If (z,k) is integral and in the span of (v,1) and the (w,1), w ∈ σ, the coefficient of (v,1) is g(z,k), an integer. Subtract it. The rest is integral in the span of σ, so has integral coefficients. Hence conv(v, σ) is a saturated simplex, and x = λv + (1−λ)x′ is in its relative interior.

*Base of the induction.* If no node of level ≥ 1 is left, only alternative (a) is needed, and it is always available. So the argument is complete. ∎

If p = v_N for a node, its restriction stays v_N along the ray and the node imposes nothing. Hence the ray condition is needed only for p ≠ v.

**Remark.** Steps never use a relation between the two partners. This is the generalization of Theorem GC (all cells, no walls) and of the total unimodularity argument for gammoids (no nodes).

## 4. Rank three: Theorem R3

Let N be a simple matroid of rank three. A *long line* has at least three points. For a long line l and s ∈ l let ∼ₛ be the equivalence relation on T = E − l generated by t ∼ₛ t′ if the line through t, t′ meets l in a point other than s.

**Theorem R3 (PROVED).** Suppose that for every long line l and every base v disjoint from l there is s ∈ l such that v is not inside one class of ∼ₛ. Then N ∈ 𝒦₁. By Lemma 2 this extends to parallel extensions, duals and all other constructions listed there.

*Proof.* We check the star condition. B(N) is given by 0 ≤ y_e ≤ 1, y(E) = 3 and y(l) ≤ 2 for long lines. The bounds y_e ≤ 1 have height at most one from any base, and y(l) ≤ 2 has height 2 − |v ∩ l|. So only facets y(l) = 2 with v ∩ l = ∅ matter.

Take s as in the hypothesis and group the classes of ∼ₛ into two sets T₁, T₂, both met by v. Let G be the rank-three matroid on E in which T₁ and T₂ are parallel classes, the points of l are simple, and the only lines with more than two classes are l and T₁ ∪ T₂ ∪ {s}. This is a parallel connection at s of the line l and a three-point line, with parallel elements added. It is therefore a gammoid: it is obtained from uniform matroids of rank two by a parallel extension of s, a 2-sum and parallel extensions.

*Bases of G are bases of N.* A base of G has at most two points in l. If it has two, p and p′, its third point is outside l, so it is a base of N. If it has one, p, the others are t₁ ∈ T₁ and t₂ ∈ T₂, and p ≠ s. Since t₁ and t₂ are not equivalent, the line t₁t₂ does not contain p. A base of G inside T₁ ∪ T₂ does not exist.

*The facet is covered.* Let q ∈ B(N) with q(l) = 2. It is a convex combination of bases with two points p, p′ in l and one t ∉ l. All of these are bases of G: at most one of p, p′ is s, so they do not lie on the second line. So q ∈ B(G).

*Height.* The set v meets T₁ and T₂, so r_G(v) ≥ 2 = r − 1. ∎

## 5. P7 by hand

P7 is the simple rank-three matroid on 0,…,6 with long lines 014, 025, 135, 126, 346. The point 1 is on three of them. Write these as 1aa′, 1bb′, 1cc′ with L = {a,b,c} = {0,5,2} and L′ = {a′,b′,c′} = {4,3,6}. The other two long lines are L and L′, and they are disjoint. The symmetries of this picture exchange L with L′ and permute the three pairs, so there are two cases.

**Theorem P7 (PROVED).** P7 satisfies the hypothesis of R3.

*Case l = 1cc′.* Here T = {a, b, a′, b′}. Take s = 1. The lines meeting l away from 1 are L (at c), which joins a and b, and L′ (at c′), which joins a′ and b′. The classes are {a,b} and {a′,b′}. A base v ⊆ T has three points, so it meets both.

*Case l = L* (or L′ by symmetry). Here T = {1} ∪ L′. The lines meeting L are 1aa′, 1bb′, 1cc′, and L′ does not meet L. Since L′ is not a base, v = {1, a′, b′} after renaming. Take s = a. Then 1 ∼ b′ ∼ c′ and a′ is alone. So v meets both classes. ∎

With Theorem C this proves all three parts announced in the summary. P7* is in ⟨𝒦⟩ by Lemma 2. GC matroids are in 𝒦₁ as noted above.

**EXACT.** `rank3.py` rebuilds every G from the criterion and checks on base lists that G is a matroid, that its bases are bases of N, that it contains the facet, and that r_G(v) ≥ 2.

**Example of the algorithm (SAMPLING).** `construct.py` runs the proof on ⊕P7 against ⊕P7 with random relabelling, using exact fractions. All nodes of P7 are treated as in the proof. Once a node is a gammoid the program looks for steps of height one by search in place of the lift of Lemma 2. It returned an index-one simplex, checked from the original data, for 3,000 of 3,000 points with one copy on each side (7 elements, rank 3), 700 of 700 with two (14 elements, rank 6) and 100 of 100 with three (21 elements, rank 9). This tests the construction. It is not part of the proof.

## 6. Eight elements

**Theorem E8 (COMPUTER-ASSISTED).** Let M be a connected SBO matroid with at most eight elements that is not one of the following or a dual of one of them. Then M ∈ ⟨𝒦⟩.

| exception | rank | nonbases |
|---|---|---|
| X₇ | 3 | 015, 026, 136, 456, 127, 047, 357 |
| X₈ | 3 | 014, 025, 135, 126, 346, 037, 247, 567 |
| Y₈ | 4 | 0126, 0346, 1356, 0237, 1347, 1257, 2467, 0567 |

*Proof.* Matroids of rank at most two are gammoids, and duality leaves ranks three and four. The number of connected types and how they are settled:

| elements, rank | connected SBO types | star condition, gammoid cells | star condition, also cells from P7, P7* | ray condition | left |
|---|---|---|---|---|---|
| 7, 3 | 46 | 46 | | | 0 |
| 8, 3 | 153 | 151 | | | 2 |
| 8, 4 | 449 | 431 | 10 | 7 | 1 |

On at most six elements every connected SBO type of rank three is GC ([gcnine](../code/gcnine/README.md)). `star.cpp` and `ray.cpp` find the cells. `verify.cpp`, which shares no code with them, recomputes every cell from its presentation, checks that its bases are bases of M, and proves the covering statement for every base v. Each empty region has an exact Gordan certificate. Each cell is an induced and contracted matroid from a free matroid, P7 or P7*, or a dual of one, so it is in ⟨𝒦₁⟩. ∎

So any two matroids of equal rank assembled from these and from gammoids have WUC, for example two trees of 2-sums with any number of eight-point nodes. Previously this was known only for the pairs of cell types on nine elements in KG.

The exceptions are three of the ten nodes of KG. The search ended without a certificate. **This proves nothing against them**, neither that they are outside 𝒦 nor that a pair fails. On at most nine elements KG still covers cells from these nodes.

Of the 48 simple SBO types of rank three on eight points, 45 satisfy the criterion of R3. The others are X₇, X₈ and one more, which is covered by the star condition with other cells. On at most seven points all simple types in the SBO lists satisfy it.

## 7. Nine elements

**Corollary N9 (COMPUTER-ASSISTED).** 1,227 of the 2,714 rigid types lie in 𝒦.

*Proof.* The 942 GC types are in 𝒦₁. KG covers 462 further types by cells from ten nodes. Seven of these nodes are in ⟨𝒦⟩ by Theorem E8, namely all except X₇, X₈ and Y₈. A new search allowed only these seven and covered 285 of the 462 types, with 90 to 116 bases. Every cell is in ⟨𝒦⟩ by Lemma 2 and every cover was checked by the independent checker of [gcnine](../code/gcnine/README.md). By the remark on covered matroids the types are in 𝒦. ∎

For the other 177 types the search ended without a cover. For them the pairs in KG still rest on the computation on 4,186 pairs of cell types. For the 1,227 types Theorem C gives an independent proof of KG that uses no pair computation, and it extends to every rank. The 36,830 GC certificates of the census have now all been verified by the independent checker.

**What was tried on the 1,310 other rigid types (EXACT searches, no conclusion).** Four types were given to the star search and five to the ray search with small effort. Four of the latter ended without a certificate and one reached its time limit.

## 8. Where the controls are excluded

- **M(K₄) against the opposite pairs** fails IDP. The partition matroid is a gammoid, so M(K₄) ∉ ⟨𝒦⟩ by Theorem C. In the proof the failure is at the criterion: take l a triangle and v a base disjoint from it, which is the star of the opposite vertex. Any two points of v are on a line meeting l, and the three meeting points are different. Leaving out one of them by the choice of s still joins all of v. **EXACT:** `rank3.py` rejects M(K₄), and both searches stop at the first such facet.
- **C10P** has IDP but not ICP. It is a polytope with ten vertices in five coordinates and not a pair of matroids: it has a facet with normal (1, 1, −2, −1, −2), which is impossible for the common base polytope of two matroids and for coordinate projections of its faces by the [facet lemma](alln_REPORT.md). So Theorem C does not apply.

## 9. Failed attempts

- **Cells of deficit one only.** Asking for cells that every base of P7 enters at height one fails: near the line facets L and L′ only cells of deficit two are available. The bases that are too far, such as {1,0,5}, must be sent through a different facet cell. This led to the star condition, where the cell may depend on v.
- **Choosing a good v.** For one P7 node and gammoids one can always take v avoiding the point 1. With two nodes the partner can force the weight of the bad bases arbitrarily close to one, so no averaging argument gives a good v.
- **Entry times.** The inequality that a good wall is always met before a bad one is false at almost all sampled core points.

## 10. What remains

The question is now about single matroids: is every SBO matroid in ⟨𝒦⟩, or at least covered by members? The definition is recursive, so a proof would show that near a facet at height two or more an SBO matroid has a smaller cell adjacent to v. The exchange property has not been used yet, and M(K₄) shows that it must enter there. The first test cases were X₇, X₈ and Y₈. They are settled as single nodes in [weak nodes](weak_REPORT.md), without deciding whether they are in 𝒦.
