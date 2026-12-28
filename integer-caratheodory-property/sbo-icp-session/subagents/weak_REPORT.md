# Weak nodes: the last eight-element types, rank three, sparse paving matroids

## Summary

This continues [coning over cells](coning_REPORT.md). There ⟨𝒦⟩ is a class of matroids, containing all gammoids, P7 and all gammoid-covered matroids, any two of which have WUC (hence affine ICP in every degree). Its Theorem E8 left three types on eight elements undecided: X₇, X₈ (rank three) and Y₈ (rank four).

- **PROVED, Theorem W (every rank, every labelling).** There is a larger class 𝒲, defined by a weaker condition on one matroid at a time, such that every matroid built with **at most one** node from 𝒲 and any number of nodes from 𝒦 has WUC with every member of ⟨𝒦⟩.
- **PROVED up to a finite check on at most seven points, Theorem T3.** Every rank-three matroid without an M(K₄) minor, on any number of elements, is in 𝒲 up to loops and parallel elements. This includes **every SBO matroid of rank three**, and by duality corank three. X₇, X₈, AG(2,3) and the Pappus and non-Pappus matroids are examples.
- **PROVED, Theorem SP.** A sparse paving matroid of rank r on n elements is in 𝒲 if its minors of rank r′ on n′ elements with |n′ − 2r′| ≤ 1 are. Outside this narrow band nothing has to be checked, in any rank.
- **COMPUTER-ASSISTED, Theorem Y8.** Y₈ is in 𝒲.
- **Consequence (COMPUTER-ASSISTED), Corollary E8′.** Every SBO matroid on at most eight elements has WUC and affine ICP in every degree with every member of ⟨𝒦⟩ of the same rank, in every labelling, also after building larger matroids around it. The three undecided types are settled in this sense.
- **OPEN.** Pairs in which 𝒲-nodes outside 𝒦 occur more than once, for example two sums of several copies of X₈. Whether X₇, X₈ or Y₈ are in 𝒦. The general conjecture.

[Reproduction](../code/coning/README.md#weak-nodes). These are internal checks. No external review is claimed.

## 1. Why the ray condition was too strong

The ray condition asks that from **every** base v of a node the ray through the target p meets a wall of height one first. X₈ seems to fail it. **SAMPLING:** with all 116 loopless SBO matroids of rank three inside X₈ allowed as cells, 6,178 of 20,000 random points have some base for which this fails. For none of them did it fail for all bases. The bases that fail are those disjoint from a line l with p(l) close to 2.

If the other nodes accept every base, we may choose v ourselves. This is why one weak node is allowed.

## 2. Theorem W

All notation is from [coning](coning_REPORT.md), sections 2 and 3. For a base v of N and p ∈ B(N), p ≠ v, call v **good** at p (relative to a class 𝒢 of matroids) if case (wall) or case (facet) of the ray condition holds, and **bad** otherwise.

For a class 𝒩 write ⟨𝒦;𝒩⟩ for the matroids with a presentation in which all nodes are in 𝒦 except at most one, which is in 𝒩.

**Definition.** 𝒲₀ = ∅. 𝒲ⱼ₊₁ consists of 𝒲ⱼ and all N such that every p ∈ B(N) that is not a vertex satisfies one of:

- (cell) p ∈ B(G) for some G ∈ ⟨𝒦;𝒲ⱼ⟩ with bases(G) ⊆ bases(N);
- (weight) p is not a convex combination of bases of N that are bad at p relative to ⟨𝒦⟩.

𝒲 is the union of the 𝒲ⱼ.

**Theorem W (PROVED).** Let M₁ ∈ ⟨𝒦;𝒲⟩ and M₂ ∈ ⟨𝒦⟩ be matroids on the same set. Then M₁, M₂ have WUC, hence affine ICP in every degree.

*Proof.* We follow the proof of Theorem C and prove (∗) for pairs of node sums that contain at most one node N of 𝒲. Induction is on the level of N (zero if there is none), then on the multiset of levels of the other nodes, then on dim F(x).

Let x be in Q, not a common base, and write x as a convex combination of vertices of F(x). Let p be the restriction of x to N.

If p is a vertex of B(N), then p = v_N for every vertex v of F(x), and N imposes nothing along any ray. Take any v.

If p is in a cell G as in (cell), replace N by the presentation of G and lift x by Lemma 3, as in step 0 of Theorem C. The level of the weak node drops and all other nodes are in 𝒦.

Otherwise (weight) holds. The restrictions v_N of the bases in the combination of x have p as a convex combination, so one of them is good at p. Choose this v. Then v ≠ p on N, and N has a wall or facet event at height one on this ray. All other nodes satisfy the ray condition for every base, in particular for this v.

Now steps 0 and 1 of Theorem C apply without change. If the first event is a coordinate or facet, the dimension of F drops. If it is a wall of a cell in N, then N is replaced by a member of ⟨𝒦⟩ and no weak node is left. If it is a wall in another node, that node is replaced by nodes of lower level and N stays. The coning argument is the same. ∎

**Remarks.** (1) ⟨𝒦;𝒲⟩ is closed under the constructions of Lemma 2 in which the other matroids are in ⟨𝒦⟩, including duals. 𝒲 itself is closed under duals, since B(N*) = 1 − B(N) and height is preserved. (2) If all points of a facet lie in a direct sum of matroids of which at most one is in 𝒲ⱼ and the rest are in ⟨𝒦⟩, they satisfy (cell). So only points off such facets need attention. (3) The restriction to one weak node is used once: the good base chosen for N may be bad for a second weak node.

**The slack inequality.** For p ∈ B(N) put s = min over e of p_e and 1 − p_e. Let g be the functional y_e or 1 − y_e with g(p) = s. For a facet y(S) ≤ r(S) write f_S(y) = r(S) − y(S) and δ_S = f_S(p). Along the ray from v the facet S is reached at λ = δ_S / f_S(v), and the coordinate functional g at λ = s if g(v) = 1. We use two facts for p = Σ w_v v with w_v > 0:

- (a) the bases with g(v) = 1 have total weight s;
- (b) the bases with f_S(v) ≥ j have total weight at most δ_S / j.

If g(v) = 1 and δ_S ≥ s·f_S(v) for every S with f_S(v) ≥ 2, then v is good at p, because some functional of height one is reached first.

## 3. Rank three

**Theorem T3.** Let N be a simple rank-three matroid without M(K₄) restriction. Then N ∈ 𝒦 or N ∈ 𝒲.

By Lemma 2 (2-sums with rank-one uniform matroids, direct sums with loops) every rank-three matroid without M(K₄) minor is in ⟨𝒦;𝒲⟩. An SBO matroid has no M(K₄) minor.

*Proof.* Induction on n. A long line has at least three points. Facets to consider are y_e ≥ 0, y_e ≤ 1 and y(l) ≤ 2 for long lines l. On them N is replaced by N∖e, which is simple without M(K₄) or of the form line plus coloop, by N/e ⊕ U₁,₁ of rank at most two and one, or by N|l ⊕ N/l of ranks two and one. Matroids of rank at most two are gammoids. So by induction and remark (2) only points p in the interior matter: 0 < p_e < 1 and δ_l > 0. Then 0 < s ≤ 1/2.

**Step 0, n ≤ 7 (COMPUTER-ASSISTED).** There are 32 types (2, 4, 8, 18 on 4, 5, 6, 7 points). All satisfy the criterion of Theorem R3, so N ∈ 𝒦.

**Step 1. Two long lines l, m leave at most one point outside l ∪ m.** Then N satisfies the criterion of R3 and is in 𝒦, for every n. Recall the criterion: for every long line k and base v disjoint from k there is a point t ∈ k such that v is not in one class of the relation on E − k that joins points whose line meets k away from t.

*(1a) l, m meet at f, no outside point.* A further long line would have at most one point on each of l and m, so there is none. For k = l take t = f. The only other long line is m, which passes through f, so every class is a single point.

*(1b) l, m meet at f, one outside point a.* Every further long line is {a, pᵢ, qᵢ} with pᵢ ∈ l, qᵢ ∈ m, not f. Two of these with l and m form M(K₄) on f, p₁, p₂, q₁, q₂, a. So there is at most one, {a, p, q}. For k = l take t = f: the classes are {a, q} and single points, and v has three points. The case k = m is the same. For k = {a, p, q} take t = p: the only line meeting k away from p is m, at q. So m − q is a class and all other points are single. A base v is not inside m.

*(1c) l, m disjoint, at most one outside point a.* Further long lines are {a, pᵢ, qᵢ}, pairwise meeting only in a. If there is no outside point there are none. For k = l the only lines meeting k are these. The line m does not meet l. So for t = pᵢ the only class with more than one point consists of a and the qⱼ with j ≠ i. A base v disjoint from l is {a, q, q′} with q, q′ ∈ m, since m is a line. If q = qᵢ for some i take t = pᵢ. If q is on no line through a and a point of l, any t works. In both cases q is alone in its class. For k = m the argument is the same. For k = {a, pᵢ, qᵢ} take t = a: only l and m meet k away from a, so the classes are l − pᵢ and m − qᵢ. A base is in neither.

**Step 2. n ≥ 8 and any two long lines leave at least two points outside.** We show (weight) using facets only. Call l a *window* if δ_l < 2s. A base v with g(v) = 1 that is disjoint from no window is good by the slack inequality.

*Two disjoint lines are not both windows.* Here p(l) + p(m) ≤ 3 − 2s, so δ_l + δ_m ≥ 1 + 2s ≥ 4s, as s ≤ 1/2.

*Two lines meeting at f with at least three outside points are not both windows.* Here p(l) + p(m) ≤ 3 − 3s + p_f ≤ 4 − 4s, so δ_l + δ_m ≥ 4s.

*At most one window l.* By (b) the bases disjoint from l have weight at most δ_l/2 < s. By (a) some base v of the combination has g(v) = 1 and meets l, so it is good.

*Two windows l, m.* Then they meet at a point f and the outside is O = {a, b}. We have 1 − p_f + p_a + p_b = δ_l + δ_m < 4s, hence 1 − p_f < 2s and p_f > 1 − 2s ≥ 0. So some bases of the combination contain f. Suppose all bases of the combination are bad. Let v = {f, u, u′} be one of them. A functional of height two is reached strictly before all coordinate functionals, so there is a long line k disjoint from v with

 δ_k / 2 < min(p_f, p_u, p_u′).

As f ∉ k, the line k is neither l nor m and has at most one point on each of them. So |k| ≤ 4, with equality only if a, b ∈ k.

- *|k| = 3.* From δ_k < p_u + p_u′ we get p(k) + p_u + p_u′ > 2. The remaining n − 6 ≥ 2 points have total at least 2s. So p_f < 3 − 2 − 2s, which contradicts 1 − p_f < 2s.
- *|k| = 4.* There is only one such line, since it contains a and b. By the previous case all bases of the combination containing f are disjoint from this k. By (b) their weight p_f is at most δ_k/2. But p(k) ≥ 4s, so δ_k/2 ≤ 1 − 2s < p_f. Contradiction.

So some base of the combination is good, and N ∈ 𝒲. ∎

**Why M(K₄) is excluded.** On six points steps 1b and 2 both fail. At the centre of M(K₄) every slack is 1/2 and the point is the mean of the four bases disjoint from a triangle, all bad. **EXACT:** the program of section 5 stops with exactly such a combination.

**Checks.** **EXACT:** `lines.py` enumerates all simple types without M(K₄) on up to nine points (2, 4, 8, 18, 48, 218). It confirms step 0, and step 1 on the 12 and 18 types with a close pair on eight and nine points. Without the M(K₄) test it finds 2, 4, 9, 23, 68 types, the known numbers of linear spaces apart from the single line. Only 3 types on eight points and 29 on nine fail the criterion of R3. **EXACT:** the interior statement of step 2 is proved again for X₇ and X₈ by two programs with different case splits and different linear programming code. For all 29 types on nine points it was proved for two of the 18 coordinate functionals each. **SAMPLING:** the inequalities of step 2 hold at 13,543 random points with two windows.

**X₇ and X₈.** All their long lines have three points. Two of them leave three points outside if they meet and two if not, so there is at most one window and the short case of step 2 suffices. Both are in 𝒲, with N∖e and N/e on seven points in 𝒦. There is also a direct relation: 234 is the only three-point set that can be added as a line to X₇, and the result is X₈. So X₇ is a relaxation of X₈, and B(X₇) is the union of B(X₈) and a gammoid polytope.

## 4. Sparse paving matroids

A matroid of rank r is sparse paving if every non-basis H of size r is a circuit and a hyperplane. Equivalently any two of these sets meet in at most r − 2 elements. The class is closed under minors and duals.

**Theorem SP (PROVED).** Let N be sparse paving. If every minor of N of rank r′ on n′ elements with |n′ − 2r′| ≤ 1 is in 𝒦 or 𝒲, so is N.

*Proof.* Induction on n. If r ≤ 2 or n − r ≤ 2, N is a gammoid. If N is disconnected it is a gammoid: a loop forces r ≤ 1. Otherwise let the components have ranks r₁ ≥ r₂ ≥ 1. All circuits have at least r elements, so a component with a circuit has rank at least r − 1. For r ≥ 3 this leaves a uniform matroid plus a coloop. So let N be connected with r, n − r ≥ 3, and |n − 2r| ≥ 2. By duality assume n ≥ 2r + 2.

The polytope is given by 0 ≤ y_e ≤ 1, y(E) = r and y(H) ≤ r − 1 for the circuit-hyperplanes H. On its facets N becomes N∖e, N/e ⊕ U₁,₁ or N|H ⊕ N/H, which is U_{r−1,r} ⊕ U_{1,n−r}. The first two are covered by induction and the last is a gammoid. So let p be in the interior.

*At most one H has δ_H < (r − 1)s.* Let H, K be two of them with |H ∩ K| = i = r − 2 − d, d ≥ 0. The n − 2r + i elements outside H ∪ K have total at least (n − 2r + i)s, and p(H ∩ K) ≤ i(1 − s). So

 δ_H + δ_K = 2r − 2 − p(H ∪ K) − p(H ∩ K) ≥ 2r − 2 − r − i + (n − 2r + 2i)s = d + (n − 4 − 2d)s.

Subtract 2(r − 1)s. The result is d(1 − 2s) + (n − 2r − 2)s ≥ 0.

*Conclusion.* We have f_K(v) ≤ r − 1 for all K and v. If no H is as above, every v with g(v) = 1 is good. If there is one, let j be the least integer with δ_H < js, so 1 ≤ j ≤ r − 1. By (b) the bases with f_H(v) ≥ j have weight at most δ_H/j < s. By (a) some base of the combination has g(v) = 1 and f_H(v) ≤ j − 1. Then δ_H ≥ (j − 1)s ≥ s·f_H(v), and δ_K ≥ (r − 1)s ≥ s·f_K(v) for all other K. So v is good. ∎

**Corollary SP4 (COMPUTER-ASSISTED).** An SBO sparse paving matroid of rank four, on any number of elements, is in 𝒦 or 𝒲 if all its restrictions of rank four to nine elements are.

*Proof.* The band consists of (r′, n′) with n′ = 7, 8, 9 for r′ = 4 and 5, 6, 7 for r′ = 3, and smaller ranks. On at most eight elements use E8 and Theorem Y8. ∎

The bound is sharp for this method. For n = 2r and 2r + 1 the inequalities 0 < s ≤ p_e ≤ 1 − s allow two such sets H, K. **EXACT** for ranks 3 to 6 (`windows.py`). M(K₄) has n = 2r.

## 5. Y₈

**Theorem Y8 (COMPUTER-ASSISTED).** Y₈ ∈ 𝒲.

*Proof.* Y₈ is sparse paving of rank four on eight elements. Its facets lead to minors on seven elements, which are in 𝒦 or duals of such by E8, and to U₃,₄ ⊕ U₁,₄. For interior points we use 38 cells inside Y₈, each induced and contracted from a free matroid, P7 or P7*, or a dual of one. So they are in ⟨𝒦⟩. They come from the search of E8, closed under the symmetries and dualities of Y₈, with only maximal cells kept.

It remains to show that an interior point p outside all cells is not a convex combination of bad bases. `weak.cpp` fixes the functional g attaining s and branches on systems of linear inequalities in the weights w_v:

- if the system has no solution, it checks an exact certificate from the original rows;
- otherwise it takes a solution and its point p. If p is in a cell, it branches on the cell's inequalities. If a base v of the support is good at p, it takes the cone of points where v is good for the same reason. Outside this cone it branches on the violated inequality, and inside it w_v = 0;
- if neither applies, it prints the combination and stops. This would refute the statement for these cells.

There are 16 functionals g. The two automorphisms and two isomorphisms to the dual of Y₈ act on them with four orbits, represented by y₀, y₁, y₄, y₆. The set of cells is invariant. All four were proved.

| g | systems |
|---|---|
| y₀ | 6,084 |
| y₁ | 11,474 |
| y₄ | 48,520 |
| y₆ | 1,942 |

1 − y₀ and 1 − y₆, which are in the orbits of y₁ and y₄, were also proved directly. ∎

This part rests on one program, whose certificates are checked in exact arithmetic inside the same run. **UPDATE:** for SBO partners a [second proof](y8pair_REPORT.md) uses exchange instead of cells and is checked by a separate program. **SAMPLING:** a separate numerical maximization, sharing no code, never found bad bases of total weight above 0.905 at a point outside the cells.

Facets alone are not enough for Y₈, nor for P7. In both cases there are interior points where all bases of some combination are bad. Cells are needed there.

**Controls (EXACT).** The program stops with a combination of four bases for M(K₄). It stops for P7 without cells and succeeds for P7 with its seven gammoid cells.

## 6. Eight elements, and what follows for nine

**Corollary E8′ (COMPUTER-ASSISTED).** Every SBO matroid on at most eight elements is in ⟨𝒦;𝒲⟩.

*Proof.* The components of a matroid on eight elements are on at most seven elements unless it is connected. E8 covers all connected SBO matroids on at most eight elements except X₇, X₈, Y₈ and duals. ∎

By Theorem W each of them can be paired in every labelling with every gammoid, every gammoid-covered matroid, every sum or tree built from P7 and the 599 types, and it can be a node in a larger matroid on one side.

**Corollary N9′ (COMPUTER-ASSISTED).** All 1,404 rigid rank-four types on nine elements treated in [KG](gcnine_REPORT.md) are in ⟨𝒦;𝒲⟩.

*Proof.* 942 of them are gammoid-covered. The other 462 are covered by cells, each induced from a single one of ten nodes. Each node is in ⟨𝒦⟩ or is X₇, X₈ or Y₈. So (cell) holds at every point. ∎

For the 177 types not known to be in ⟨𝒦⟩ this gives WUC with every member of ⟨𝒦⟩ in every rank. Pairs among the 177 still rest on the pair computation of KG.

## 7. Several weak nodes

Theorem W has no version for two or more weak nodes. The bases good for one node may all be bad for another. **UPDATE:** [several weak nodes](multiweak_REPORT.md) proves it for two weak nodes of rank three whose long lines have three points, on either side. [Three such nodes, and one next to Y₈](y8pair_REPORT.md), are settled too. For more it reduces the rank-three case to a statement about common bases, with exact examples showing how close the bound is.

**SAMPLING.** We searched for a target at which every common base is bad for some node. For X₈ against relabelled copies of X₈, at least 15 of 41 common bases were good at the worst target found. For two and three copies of X₈ on one side against random partition matroids, the fraction of good common bases never fell below about 47 percent. So no obstruction was found, and nothing is proved. (These were random systems. The later report constructs systems in which no common base meets all chosen lines. No target with slacks as small as needed was found for any of them.)

X₈ against X₈ on eight elements in every labelling is covered by KG. The case of sums of several copies in higher rank is open. With t weak nodes each has at most two windows, but the bounds of section 2 add up over the nodes and may exceed s. An exchange argument between common bases, or IDP for the pair, is the natural place for the SBO property to enter.

## 8. Controls

- **M(K₄) against the opposite pairs** fails IDP. The partition matroid is a gammoid, so M(K₄) cannot be in ⟨𝒦;𝒲⟩ by Theorem W. The failure is located at the centre, see section 3. In Theorem SP it is in the band.
- **C10P** has IDP but not ICP. It is a polytope with ten vertices in five coordinates and not a pair of matroids: it has a facet with normal (1, 1, −2, −1, −2), which is impossible for the common base polytope of two matroids and for coordinate projections of its faces by the [facet lemma](alln_REPORT.md). So Theorem W does not apply. Its proof uses the two matroids from the start, for the lift and for the faces.

## 9. Failed attempts and a correction

- **Ray condition with more cells.** Allowing all loopless SBO cells of rank three did not help for X₇ and X₈ (sampling, section 1). For Y₈, six searches with all seven earlier nodes ended without a certificate at the base 0123.
- **Slack without cells for Y₈.** It fails at interior points because three circuit-hyperplanes can be close at once. For example it fails when bases complementary to circuit-hyperplanes carry the weight, at height three.
- **Correction to the search programs.** In `star.cpp` and `ray.cpp` the list of proven nodes wrongly contained Y₈ itself. A run with `KINDS` ≥ 6 could have used Y₈ as a cell of itself. All published runs used `KINDS` ≤ 3, so no published certificate is affected. The list is corrected.

## 10. What remains

1. Theorem W with several weak nodes. For rank three this would settle all sums of SBO matroids of rank three.
2. The band |n − 2r| ≤ 1 for sparse paving matroids, starting with rank four on nine elements. This is where SBO must be used.
3. Matroids that are not sparse paving in rank four and more.
