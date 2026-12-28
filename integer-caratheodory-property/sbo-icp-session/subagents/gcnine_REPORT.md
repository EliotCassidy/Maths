# Covering a strongly base orderable matroid by smaller cells

## Summary

Write B(M) for the base polytope of M. A matroid is **gammoid-covered (GC)** if B(M) is the union of polytopes B(G) over gammoids G on the same ground set whose bases are bases of M. By [Theorem GC](vconj_REPORT.md) a pair of GC matroids has a weak unimodular cover (WUC) on every face, and affine ICP in every degree, in every rank.

- **PROVED, Theorem CL (every rank).** The class GC is closed under minors, duals, direct sums, truncation, induction through bipartite graphs (hence matroid union and principal, free and parallel extension), 2-sums and relaxation of stressed hyperplanes.
- **PROVED, Theorem SP (every rank).** M is GC if and only if B(M) is the union of the B(S) with bases(S) ⊆ bases(M), S a direct sum of loops, coloops and **series-parallel networks**. So the whole gammoid route rests on series-parallel pairs.
- **PROVED, Theorem T (every rank).** Let a matroid be induced from a matroid K through a bipartite graph and then contracted. Its base polytope is a union of base polytopes of direct sums of 2-sum trees whose nodes are circuits, cocircuits and connected minors of K.
- **PROVED, Theorem P7.** The rank-three matroid P7 below is SBO but not GC. No matroid with a minor P7 or P7* is GC. This covers all three non-gammoid types certified in KF, so gammoid cells alone cannot settle the general question.
- **COMPUTER-ASSISTED, Theorem KG.** On nine elements there is an explicit list 𝒜 of 1,404 of the 2,714 rigid rank-four types of [KF](nine_REPORT.md) such that **every pair of members of 𝒜, in every relative labelling, has a WUC, hence affine ICP in every degree**. There is no bound on the numbers of bases or common bases. The list contains 942 GC types and 462 for which we need further cells (424 of these are proved not GC), with base counts from 82 to 117. All twelve types with at most 91 bases are in it, and 1,392 of its members have at least 92. The dual rank-five statement follows.
- **EXACT search.** Of the 52,092 3-connected SBO types of rank four on nine elements, 36,830 are GC, 14,347 have a P7 or P7* minor and so are not, and 915 are undecided. Any two of the 36,830 satisfy WUC in every labelling by Theorem GC, with no pair computation. The certificates come from the exact prover. The independent checker has since verified all 36,830 of them (2,128,350 presentations, no failures).
- **UPDATE.** [One arbitrary node](onenode_REPORT.md) settles every nine-element SBO type against every GC matroid.
- **OPEN.** The general conjecture. On nine elements 1,310 rigid types are not covered by our cells. A pair with such a type is settled only in the ranges of KF. In higher rank nothing here shows that every SBO matroid is covered by a manageable class of cells.

[Reproduction](../code/gcnine/README.md). These are internal checks. No external review is claimed.

## 1. Why cells

KF treats a pair at a time. The number of labelled pairs of rigid types is far too large for that, and [KF-P](nine_REPORT.md) shows that removal of one base to the boundary can fail on an open set. The remedy is to look **inside** the polytope. The barrier point of KF-P (type 7 against its copy under 013458267, degree 24) lies in B(G₁) ∩ B(G₂) for gammoids G₁, G₂ with bases among those of the two partners, so Theorem GC gives a saturated simplex at once. The barrier belongs to the boundary of the large polytope, not to the point.

**Principle (PROVED).** Suppose p ∈ B(N₁) ∩ B(N₂), bases(Nᵢ) ⊆ bases(Mᵢ), and p lies in a unimodular simplex of common bases of N₁, N₂. That simplex also consists of common bases of M₁, M₂. So conditions on M₁ and M₂ **separately** (each is covered by cells from a fixed class) reduce all pairs to pairs of cells. This is what groups cases without comparing partners.

## 2. Closure of GC: Theorem CL

P(M) denotes the independence polytope {x ≥ 0 : x(S) ≤ r(S)}, the down-closure of B(M). Minors, duals and direct sums are in [vconj](vconj_REPORT.md).

**Truncation.** Let p ∈ B(TM), so p ∈ P(M) and p(E) = r−1. Choose x ∈ B(M) with p ≤ x and a gammoid G with x ∈ B(G), bases(G) ⊆ bases(M). Then p ∈ P(G) and p(E) = r(G)−1, so p ∈ B(TG). Bases of TG are independent in G, hence in M. A truncation of a gammoid is a gammoid. ∎

**Bipartite induction.** Let Γ join E to the ground set F of M, and let Δ(M) be the matroid on E whose independent sets are matched into independent sets of M. Rado's formula is r_Δ(M)(S) = min over T ⊆ S of r_M(Γ(T)) + |S−T|. Let p ∈ B(Δ(M)). Average matchings of bases to get a flow on Γ with row sums p and column sums y ∈ P(M). Take x ∈ B(M), x ≥ y, and a gammoid G as above with x ∈ B(G). Then y ∈ P(G). For T ⊆ S we have p(T) ≤ y(Γ(T)) ≤ r_G(Γ(T)) and p(S−T) ≤ |S−T|. So p(S) ≤ r_Δ(G)(S) for all S. Moreover p(E) = r(Δ(M)) ≥ r(Δ(G)) ≥ p(E). Hence p ∈ B(Δ(G)), the ranks agree, and bases(Δ(G)) ⊆ bases(Δ(M)). Gammoids are closed under this induction (prepend Γ to a linkage). ∎

Matroid union is induction from a direct sum. The principal extension M +_F z is induction with each e joined to its copy and z joined to F: X+z is independent exactly if X+f is, for some f ∈ F. Taking F = E or F a point gives free and parallel extension.

**2-sum.** Let eᵢ be neither a loop nor a coloop of Mᵢ. Put F = {e₁, e₂}. In ((M₁ ⊕ M₂) +_F z)/z \ {e₁, e₂} a base is a set X of size r₁+r₂−1 such that X+e₁ or X+e₂ is a base of M₁ ⊕ M₂. These are the bases of the 2-sum. All operations used preserve GC. ∎

**Relaxation.** Let H be a stressed hyperplane of M of rank r−1 (all its r−1 subsets are independent) and let M′ have the r-subsets of H as further bases. Let Λ be the laminar matroid {B : |B−H| ≤ 1}. Its bases are bases of M′. We claim B(M′) = B(M) ∪ B(Λ). Let p ∈ B(M′). If p(H) ≥ r−1 then p(E−H) ≤ 1 and p ∈ B(Λ). If p(H) ≤ r−1, compare ranks. If r_M(S) < r_M′(S) then S contains an r-subset of H and r_M(S) = r−1, so S ⊆ cl(H) = H and p(S) ≤ p(H) ≤ r−1 = r_M(S). Thus p ∈ B(M). Laminar matroids are gammoids. ∎

Consequently, in every rank, WUC and ICP hold for all pairs built by these operations from gammoids and other GC matroids. The result includes non-representable matroids. **EXACT:** 22 of the GC rigid nine-element types violate Ingleton's inequality.

## 3. Forests: Theorems SP and T

**Theorem T.** Let K be a matroid on F, Γ bipartite between E ∪ Z and F, r(Δ_Γ(K)) = r(K), Z independent in Δ_Γ(K), and N = Δ_Γ(K)/Z. Every p ∈ B(N) lies in B(N′) for some N′ with bases(N′) ⊆ bases(N) that is a direct sum of loops, coloops and iterated 2-sums along trees whose nodes are circuits, cocircuits and connected minors of K.

*Proof.* Put p′ = (p, 1 on Z) ∈ B(Δ_Γ(K)). Consider the polytope of all flows f ≥ 0 on the edges of Γ with row sums p′ and vector of column sums in B(K). It is nonempty (average matchings). Let f be a vertex and q ∈ B(K) its column sums. Let Φ be the minimal face of B(K) containing q. It is the base polytope of a direct sum K_Φ = ⊕Kᵢ of connected minors of K on blocks Tᵢ partitioning F. Since q is in the relative interior of Φ, q + εd ∈ Φ for small |ε| whenever d(Tᵢ) = 0 for all i.

Contract every block to one node in the support of f. If the result had a cycle, including two edges from one label into the same block, alternate ±ε along it. Row sums and block sums do not change, so both signs stay in the polytope, contradicting that f is a vertex. Hence the contracted support is a simple forest.

Let Γ′ be the support and N₀ = Δ_Γ′(K_Φ). For T ⊆ S we have p′(T) ≤ q(Γ′(T)) ≤ r_Φ(Γ′(T)), and p′ ≤ 1. By Rado p′(S) ≤ r_{N₀}(S). Also p′(E ∪ Z) = r(K), so p′ ∈ B(N₀). Every base of N₀ is matched to a base of K_Φ, which is a base of K, so bases(N₀) ⊆ bases(Δ_Γ(K)).

It remains to read N₀ as a 2-sum forest. Give a label e of degree d in Γ′ the circuit C_e = U_{d,d+1} on e and its d edges, and a target t with m ≥ 1 neighbours the cocircuit D_t = U_{1,m+1} on t and its m edges. Glue D_t to the block of t along t, and D_t to C_e along the edge et. In a 2-sum exactly one side uses the glued element. A base of a block uses t exactly if D_t omits t, that is, uses exactly one edge et. That edge is then omitted by C_e, whose base is e with all its other edges. If e is not in the base, C_e uses all its edges and no D_t uses any of them. So bases of the composition are precisely the sets matched to a base of K_Φ. The gluing graph is the forest just found. Labels of degree zero are loops. A target without neighbours has q_t = 0 and is a loop block.

Every base in a convex decomposition of p′ in B(N₀) contains Z. Put N′ = N₀/Z. Each z ∈ Z occurs only in C_z. For d ≥ 2 contracting it leaves the circuit U_{d−1,d}. For d = 1 it leaves a loop, and a 2-sum with a loop at g is contraction of g on the other side, which again replaces nodes by minors. Likewise a coloop gives deletion. ∎

**Theorem SP.** *Proof.* Series-parallel networks are gammoids, so one direction is clear. Conversely every gammoid is a contraction T/Z of a transversal matroid with Z independent, that is, of the form N above with K free. All connected minors of a free matroid are coloops, and the forest is a forest in the usual sense. So N′ is a direct sum of 2-sum trees of circuits and cocircuits, which are series-parallel networks. ∎

A second proof shows why no other binary matroid arises. A forest has at most one perfect matching on given vertices, so its 0/1 incidence matrix has all relevant determinants 0 or ±1. The matroid is therefore binary, and as a gammoid it has no M(K₄) minor. A connected binary matroid without that minor is a series-parallel network.

**Where the control is excluded.** M(K₄) is not GC. Otherwise Theorem GC applied to it and the partition matroid of opposite pairs of edges would give a WUC, hence IDP, which is known to fail. **EXACT:** the prover indeed finds no cell containing the uniform point.

## 4. P7 is not gammoid-covered

Let P7 be the simple rank-three matroid on 0,…,6 whose nontrivial lines are 014, 025, 135, 126, 346. It is SBO with 30 bases.

**Theorem P7 (PROVED).** No gammoid with bases among those of P7 has p = (3/7,…,3/7) in its base polytope.

*Proof.* Let N be a matroid with bases(N) ⊆ bases(P7) and p ∈ B(N). Then every rank-one set has at most ⌊7/3⌋ = 2 elements and every rank-two set at most ⌊14/3⌋ = 4. There are no loops. For each of the five lines ℓ, r_N(ℓ) ≤ 2, and it is exactly 2 by the first bound. Let F_ℓ be its closure, so |F_ℓ| ≤ 4. Two distinct lines have a union of at least five points, so the five flats F_ℓ are distinct. Let a be the number of parallel pairs of N. Then N has c = 7−a parallel classes.

Every F_ℓ has three or four elements. Suppose it has only two classes. Their sizes are 1, 2 or 2, 2, and in both cases the three points of ℓ include a whole parallel pair. Two points of P7 lie on at most one of the five lines, so different such ℓ use different pairs. Hence at most a of the five flats have two classes. The others have at least three. In the simplification of N, summing over lines L, we get Σ(|L|−2) ≥ 5−a > 4−a = c−3.

If N were a gammoid, so would be its simplification, of rank three on c points. By Ingleton and Piff a gammoid of rank at most three is a strict gammoid, and Mason's condition for the whole ground set reads c−3−Σ(|L|−2) ≥ 0. This is a contradiction. ∎

**EXACT.** An enumeration of all 121 loopless matroids N with bases(N) ⊆ bases(P7) finds four containing p. All four violate the count.

GC is closed under minors and duals. So a matroid with a P7 or P7* minor is not GC. Types 7, 9 and 10 of KF have such minors. Among the 2,714 rigid types 1,547 do.

To recognise such minors we use an **EXACT** fact ([p7.py](../code/gcnine/p7.py)). Up to isomorphism there are two sets of five triples on seven points meeting pairwise in at most one point. One is P7. The other has M(K₄) as a deletion, so it is not SBO.

## 5. Cells on at most eight elements

**EXACT classification, connected SBO matroids up to isomorphism.**

| elements, rank | types | GC | not covered by gammoid cells found |
|---|---:|---:|---|
| 7, 3 | 46 | 45 | P7 |
| 8, 3 | 153 | 145 | 8, all with a P7 minor |
| 8, 4 | 449 | 412 | 37: those with a P7 or P7* minor (36), and one self-dual matroid S8 without |

Take as **nodes** P7, P7*, S8 (non-bases 0125, 0136, 0246, 2356, 1247, 0347, 1357, 4567), two rank-three matroids on eight points with seven and eight lines (the second is AG(2,3) minus a point), and five rank-four matroids on eight points. They are kinds 1 to 10 in [cells.cpp](../code/gcnine/cells.cpp), and the rank-four list is closed under duality. **EXACT:** every connected SBO matroid on at most eight elements is covered by gammoids and by matroids Δ_Γ(K)/Z, or duals of such inside the dual, with K a node on no more elements than M. All 662 certificates pass an independent checker (§8).

**Corollary (nine elements).** Suppose B(M) is covered by cells of this kind, M connected of rank four on nine elements. Then B(M) is the union of B(S) over connected S with bases(S) ⊆ bases(M), each S obtained from U₁,₂ or from **one** node by series and parallel extensions.

*Proof.* First let K be a connected SBO matroid on m ≤ 8 elements. We show by induction on m that B(K) is covered by direct sums of 2-sum trees whose nodes are circuits, cocircuits, and nodes of the list or their duals. For m ≤ 5, and for rank or corank at most two, K is a gammoid, and for m = 6 the prover certifies this. If K is in the list the claim is clear. Otherwise take a certified cell containing the point, induced from K′ with at most m elements. By Theorem T the point lies in a 2-sum forest with nodes circuits, cocircuits and connected minors of K′. The matroid K′ itself is in the list. A proper minor of K′ is SBO with fewer than m elements and is covered by induction. A point of B(M₁ ⊕₂ M₂) extends to points of B(M₁), B(M₂) with coordinates at the glued element adding to one, so covers of the nodes give a cover of the 2-sum. When the glued element becomes a loop or coloop of a cell, the 2-sum becomes a direct sum of a deletion and a contraction, and minors of trees are again trees with nodes that are minors, to which the induction applies. The same argument applied to M covers B(M).

A disconnected S has dim B(S) < 8 = dim B(M). The finitely many polytopes of connected S are closed and cover a dense subset, hence everything. A node other than a circuit or cocircuit has at least seven elements. In a tree with two of them, each contributes at least six elements of S on its own side, too many for nine. So S arises from one such node, or none, by replacing elements by series-parallel networks. The rank of a node is at most four, being a minor of S. ∎

**EXACT.** There are **91** such types S: 42 series-parallel networks, and 49 from the ten nodes. They have 6,136,851 labelled copies. For each node the labelled count agrees with an independent generating function ([count.py](../code/gcnine/count.py)). All 91 pass exchange and strong orderings with the existing independent SBO test.

## 6. All pairs of cells

**COMPUTER-ASSISTED, Theorem CC.** Let S₁, S₂ be any two of the 91 types in any relative labelling, with dim(B(S₁) ∩ B(S₂)) = 8. This intersection has a WUC.

The verifier is that of KF, with four changes made and asserted by [mkpairs.py](../code/gcnine/mkpairs.py): the cutoff on common bases is dropped, labellings always act on bases, the uniform interior point is replaced by an exact test for dimension eight, and the exact simplex switches to Bland's rule after 100 pivots. The last change was needed. With the original pivot rule the simplex cycles on the pair 49 × 58, and the first full run stopped there on its iteration guard. It affects termination only: infeasibility is certified in the original variables.

Both matroids are SBO, so the intersection has IDP and [D6](alln_REPORT.md) covers all faces of dimension at most six. The verifier shows that every point in dimension eight and seven reaches the boundary by removing a base from which the first facet met has lattice height one, or proves the pair by the JA coordinate search.

| | |
|---|---:|
| pairs of types | 4,186 |
| relative labellings up to automorphisms | 55,851,106 |
| of dimension below eight, skipped | 1,507,191 |
| settled by the JA fallback | 2,849 |
| failed | 0 |

For series-parallel pairs this repeats what Theorem GC proves. The number of labellings of every pair agrees with an independent double-coset count from cycle types of the automorphism groups ([orbits.py](../code/gcnine/orbits.py)). The record for each pair is in [pairs.txt](../code/gcnine/pairs.txt). There is one verifier for this step. The independent checks of it are the labelling counts and the sampling in §8.

## 7. Theorem KG

**Theorem KG.** Let M₁, M₂ be 3-connected SBO matroids of rank four on nine elements, each with a certified cover as in §5. Then every face of Q = B(M₁) ∩ B(M₂) has a WUC and affine ICP holds in every degree.

*Proof.* If Q is empty there is nothing to prove. Suppose dim Q = 8. For each pair of cells S₁, S₂ from the Corollary either B(S₁) ∩ B(S₂) has dimension eight and has a WUC by Theorem CC, or it is contained in a lower-dimensional set. These finitely many intersections cover Q, and the ones of dimension eight are closed and cover a dense subset. So they cover Q, and their unimodular simplices do. Their vertices are common bases of M₁, M₂. Intersecting the simplices with a face of Q gives the cover of that face.

Suppose dim Q < 8. Some inequality x(S) ≤ rᵢ(S), S proper and nonempty, holds with equality on Q without this following from x(E) = 4 alone. By Farkas there are nonnegative weights, not all zero, on proper subsets with Σλ_S χ_S + Σμ_T χ_T = cχ_E and Σλ_S r₁(S) + Σμ_T r₂(T) = 4c. Let f₁, f₂ be the two sums of indicator functions. If f₁ is constant then so is f₂. Say λ ≠ 0. All S with λ_S > 0 are tight on Q, so Σλ_S r₁(S) = Σλ_S x(S) = 4f₁, and every base B of M₁ has Σλ_S|B∩S| = 4f₁ too. Hence |B∩S| = r₁(S) for every base, so S is a separator of M₁, which is impossible. The case μ ≠ 0 is the same. So f₁ is not constant. Uncross each side to a chain. This keeps f₁, f₂ and does not increase the rank sums. As f₂ = c − f₁, the level sets on side two are complements of those on side one, so the total is a positive combination of numbers r₁(S) + r₂(E−S) − 4 over level sets S, up to the constant. Each is nonnegative because Q is nonempty, and their sum is at most zero. So some proper nonempty S has r₁(S) + r₂(E−S) = 4.

Put a = r₁(S). As Mᵢ is 3-connected on nine elements it is simple and cosimple. For |S| = 1 we get r₂(E−S) = 3, a coloop, impossible, and similarly for |E−S| = 1. Otherwise 3-connectivity gives r₁(E−S) ≥ 6−a and r₂(S) ≥ 2+a. Both ranks are at most four, so a = 2, and r₂(S) = r₁(E−S) = 4. Hence |S| and |E−S| are at least four. Every point of Q has x(S) = 2, so Q is the product of the intersections of (M₁|S, M₂/(E−S)) and (M₁/S, M₂|(E−S)). The factors belong to SBO pairs and have dimension at most four. By D6 their faces have WUCs, and a product of unimodular simplices has a unimodular triangulation. ∎

**EXACT list 𝒜.** Among the 2,714 rigid types, [status.txt](../code/gcnine/status.txt) gives

| status | types |
|---|---:|
| GC, certified | 942 |
| covered with node cells, P7 or P7* minor, so not GC | 424 |
| covered with node cells, no such minor, GC undecided | 38 |
| P7 or P7* minor, so not GC, and no cover found | 1,123 |
| no such minor, no cover found | 187 |

The base counts of covered types run from 82 to 117, and 1,392 have at least 92 bases. A failed search proves nothing: types in the last two rows may still have covers of this kind. The theorem also applies to any 3-connected type with a certificate, rigid or not, in particular to the 36,830 GC types.

Complementing all bases gives the statement in rank five. Pairs involving a type outside 𝒜 remain covered in the ranges of KF.

**What this changes.** KF needs a bound on the pair. KG has a condition on each partner alone and settles every relative labelling, in particular all pairs of types with at least 92 bases inside 𝒜 with any number of common bases. Together with [Theorem 7](onesided_REPORT.md) a 3-connected smallest counterexample of rank four on nine elements must include one of the 1,310 rigid types outside 𝒜 and lie outside the ranges of KF.

## 8. Checks and controls

- **Baseline.** The census was regenerated: 52,092 SBO types, 1,748 product, 47,630 cut, 2,714 rigid, and the first twelve agree with [small.txt](../code/nine/small.txt). The KF-P point passes. Not rerun: the full SBO audit of the census, and the full KF sweep.
- **Outside KF directly.** For type 7 against type 12 (90 and 92 bases) shards 0 and 1 of 8 ran without the cutoff: 22,680 labellings each, no failure. The other six shards and 12 × 12 were not run because KG made them unnecessary for types in 𝒜.
- **Certificates.** [check.cpp](../code/gcnine/check.cpp) shares no code with the prover. It recomputes the bases of each cell with augmenting paths from node bases entered separately, checks that they are bases of M, and proves the covering with a different exact simplex in overflow-checked integers with Gordan certificates. It accepts all 942 gammoid and all 462 node certificates of rigid types, and all 662 for connected types on six, seven and eight elements. A Python version with fractions agrees on the 45 GC certificates on seven points.
- **Negative controls.** Deleting the last presentation from a certificate makes the checker fail. M(K₄) is rejected at its uniform point. C10P fails WUC. It is a polytope and not a pair of matroids, by the [facet lemma](alln_REPORT.md), so Theorem GC does not apply to it. The place where a universal argument must exclude it is the hypothesis that both partners are covered.
- **SAMPLING.** [sample.py](../code/gcnine/sample.py) shares no code with the verifier and uses no linear programming and not D6. For 9,000 random triples of cell pair, labelling and rational point it found nine common bases with positive weights recovering the point and determinant ±4, which is index one.

## 9. Failed attempts

- Removing a base inside each pair of gammoid cells (rather than in Q) and landing on a common facet. The lemma is correct but many sampled labellings of types 7, 9, 10 and 12 stay unresolved or hit the search limit. The program is not included.
- The first full run over cell pairs, on 63 types, aborted at 49 × 58 when the simplex cycled. It is not counted. The run reported here started from the beginning with the corrected pivot rule.
- A first guided search for cells only tried incidences completing an augmenting path in one step. It left a seven-point matroid uncovered although it is a minor of a covered one. Results before the correction were discarded.
- Gammoid cells with up to three contracted labels leave 225 of the 1,167 rigid types without P7 or P7* minor. We do not know whether these are GC. Node cells cover 38 of them.

## 10. What is open

- **CONJECTURE** (would settle the question together with a WUC for pairs of nodes): there is a class of SBO matroids, closed under minors and duals, whose 2-sum trees cover every SBO matroid and whose pairs have WUCs. On at most eight elements ten nodes suffice. We have no bound on the nodes needed in general, and by Theorem P7 gammoid cells alone cannot suffice. For S8 the failure of our search is evidence only: we have no proof that S8 is not GC.
- The 1,310 rigid nine-element types outside 𝒜 would need nodes on nine elements. Against such a node all labelled partners have to be checked again, so the gain from grouping is lost unless few of them are irreducible.
- A proof by hand of Theorem CC for node trees. For series-parallel pairs total unimodularity does it. For P7 trees we have only the computation.
