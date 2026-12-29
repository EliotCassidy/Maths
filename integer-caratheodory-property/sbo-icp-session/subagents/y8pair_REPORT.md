# Y₈ next to a weak node, and three weak nodes

## Summary

[Several weak nodes](multiweak_REPORT.md) settles two weak nodes of rank three by exchange paths. This report extends the method to rank four, starting with Y₈, and to three nodes of rank three. The new ingredient is simple: **every** base in a representation of the target must be bad, not only those on the side of the smallest coordinate.

𝒯 is the class of simple SBO matroids of rank three on at least eight points whose long lines all have three points, for example X₇, X₈, AG(2,3) and the Pappus matroid. 𝒦ˢ is the class of nodes from [Theorem 7](multiweak_REPORT.md#5-two-weak-nodes-an-exchange-proof). It contains all gammoids, P7, P7* and every connected SBO matroid on at most eight elements except X₇, X₈, Y₈ and duals.

- **PROVED up to the finite check on seven points in Theorem T3, Theorem 10.** If all nodes of two matroids are in 𝒦ˢ except **at most three** in 𝒯, on either side, they have WUC and affine ICP in every degree, in any rank and labelling.
- **COMPUTER-ASSISTED, Theorem 11.** The same holds if all nodes are in 𝒦ˢ except **one Y₈ and at most one node in 𝒯**, on the same side or on different sides. The finite part has 8,501 cases with exact certificates, checked by a second program that shares no code with the first.
- **PROVED, Lemma 9.** In a node of 𝒯 with a critical line l, a base that meets l is never bad because of another line.
- **COMPUTER-ASSISTED, second proof.** The statement for a single Y₈ no longer needs the 38 cells of [Theorem Y8](weak_REPORT.md#5-y₈), which rested on one program. One linear certificate in each of 575 cases is enough. This uses SBO of the partner, which Theorem Y8 did not.
- **OPEN.** Y₈ with two nodes of 𝒯. **UPDATE:** two copies of Y₈ are settled in [Theorem 25](twonode_REPORT.md). Four or more nodes of 𝒯. Nodes with longer lines, and larger nodes of rank four. The general SBO conjecture.

[Reproduction](../code/y8pair/README.md). These are internal checks. No external review is claimed.

## 1. All bases of a representation are bad

Notation is from [several weak nodes](multiweak_REPORT.md), sections 1 and 5. N₁, N₂ are sums of nodes, x lies in both base polytopes, F(x) is the smallest face of B(N₁) ∩ B(N₂) containing x, and *bases* are vertices of F(x). s is the least positive number among all x_h and 1 − x_h, and g is the functional y_h or 1 − y_h with g(x) = s.

For a node N and a flat S let f_S(y) = r(S) − y(S) and δ_S = f_S(x). The ray from a base v through x reaches the facet S at λ = δ_S / f_S(v), the functional y_e at x_e if e ∈ v, and 1 − y_e at 1 − x_e if e ∉ v. Call f_S(v) the height. Coordinates have height one.

**Good bases.** Call v *good* if some first event on its ray, over all weak nodes, has height one, and *bad* otherwise. So v is bad if and only if some facet S of a weak node has f_S(v) ≥ 2 and δ_S / f_S(v) is **strictly less** than the λ of every event of height one. The proof of Proposition 1 uses only that the first event can be chosen of height one. So it gives:

**Proposition 8 (PROVED).** If x is interior or a vertex on every weak node and some base is good, the induction step of Proposition 1 applies. If no base is good, x is a convex combination of bad bases.

In Theorem 6 only the bases with g = 1 were used. A base with g(v) = 1 is good if δ_S ≥ f_S(v)·s for every facet S with f_S(v) ≥ 2.

**Lemma 9 (PROVED).** Let N ∈ 𝒯, x interior on N, and l a long line with δ_l < 2s. If a base v meets l, no other line m of N is met strictly before all events of height one.

*Proof.* Suppose v ∩ m = ∅ and δ_m/2 is less than x_e for e ∈ v and less than 1 − x_e for e ∉ v. Let T be the set of points off l. Then |T| ≥ 5 and x(T) = 1 + δ_l. Choose a ∈ v ∖ l, so a ∈ T ∖ m and δ_m < 2x_a.

*Case m ∩ l = {q}, m = {q, b, c}.* Put β = x_b + x_c, so δ_m = 2 − x_q − β. As q ∉ v, δ_m < 2 − 2x_q, that is, x_q < β. Besides a, b, c there are two more points in T, so x_a + β ≤ 1 + δ_l − 2s < 1. Then 2 − x_q − β = δ_m < 2x_a < 2 − 2β, that is, β < x_q. Contradiction.

*Case m ∩ l = ∅.* Then m ⊂ T, x(m) = 2 − δ_m, and T has a further point besides m and a. So 1 + δ_l ≥ x_a + 2 − δ_m + s > 2 − δ_m/2 + s, hence δ_m/2 > 1 + s − δ_l > 1 − s ≥ x_a. Contradiction. ∎

## 2. Three nodes of rank three

**Theorem 10 (PROVED up to the finite check on at most seven points in Theorem T3).** Let M₁, M₂ be matroids on the same set with presentations in which all nodes are in 𝒦ˢ except **at most three in total**, which are in 𝒯. Then they have WUC, hence affine ICP in every degree. The same holds with duals of members of 𝒯 and after adding loops and parallel elements to them.

*Proof.* Use the induction in the proof of Theorem 7. It does not increase the number of nodes in 𝒯. Suppose x is interior or a vertex on each of them and no base is good. A node has at most one critical line l_j, meaning δ_j := δ_{l_j} < 2s. Bases with g = 1 that meet all critical lines are good. So Theorem 6 applies, with a minimal set J of nodes.

If |J| ≤ 2, the last part of the proof of Theorem 7 gives a contradiction. It uses only J.

If |J| = 3, every node in 𝒯 has a critical line. Let w be a base. It is bad through a line m of some node j. By Lemma 9 w misses l_j, so f_j(w) = 2. Averaging over a representation of x gives δ₁ + δ₂ + δ₃ ≥ 2. So 6s > 2 and s > 1/3. But 5s ≤ x(T_j) = 1 + δ_j < 1 + 2s, so s < 1/3. Contradiction. ∎

**Why not four.** With four nodes, J may have three elements while the fourth node has no critical line. Bases with g = 0 can then be bad because of the fourth node, and the average gives nothing.

## 3. Y₈ and one node of rank three

Y₈ is the sparse paving matroid of rank four on 0,…,7 with circuit-hyperplanes 0126, 0346, 1356, 0237, 1347, 1257, 2467, 0567. For a circuit-hyperplane K let f_K(v) = 3 − |v ∩ K| and T_K = E ∖ K. A base has f_K(v) ≤ 2 for all K, except that f_K(T_K) = 3 for the six K for which T_K is a base.

**At most one K has δ_K < 2s.** If |H ∩ K| = i ≤ 2, then also i points lie outside H ∪ K, and δ_H + δ_K = 2 − x(H ∩ K) + x(E ∖ (H ∪ K)) ≥ 2 − i + 2is ≥ 4s, since 2s ≤ 1. Two circuit-hyperplanes meet in at most two points.

So a trace v ∈ B(Y₈) can make a base with g = 1 bad in two ways: f_H(v) ≥ 2 for the one H with δ_H < 2s, or v = T_K with δ_K < 3s.

**Theorem 11 (COMPUTER-ASSISTED).** Let M₁, M₂ be matroids on the same set with presentations in which all nodes are in 𝒦ˢ except one node Y₈ and at most one node in 𝒯, on any sides. Then they have WUC, hence affine ICP in every degree. The same holds with the dual of the node in 𝒯, and after adding loops and parallel elements to it.

*Proof.* We use the same induction. A facet of Y₈ gives an SBO matroid on seven elements, possibly with a coloop, or U₃,₄ ⊕ U₁,₄. These have nodes in 𝒦ˢ by Theorem E8. If x is a vertex on Y₈, that node imposes nothing. So Theorem 7 applies unless x is interior on Y₈. Suppose this, and that no base is good. If there is a node N ∈ 𝒯 on which x is interior, and it has a critical line, call that line l, let φ(w) = f_l(w), and T the set of points off l.

Call a trace *good at s* if it does not make a base with g = 1 bad. Let J be a minimal subset of {Y₈, N} such that no base with g = 1 is good on all nodes of J. J is not empty, as bases with g = 1 have weight s. J = {N} contradicts Theorem 6 with one node, as in Theorem 7. There remain J = {Y₈} and J = {Y₈, N}.

**Occurring traces.** Let S be the set of K such that some base with g = 1 has trace T_K and, if J = {Y₈, N}, also φ ≤ 1. These K have δ_K < 3s, or K = H. Let 𝒢 be the set of traces v with f_H(v) ≤ 1 that are not T_K with K ∈ S, together with T_H if H ∉ S. Then **no base with g = 1 (and φ ≤ 1) has a trace in 𝒢**: it would be good on J, or it would be a T_K that does not occur.

**Rule (E), exchange.** Let v, u be bases, g(v) = 1. If J = {Y₈, N}, let φ(v) + φ(u) ≤ 1. Take exchange paths as in Theorem 6 with node j = Y₈. They pair the points of the traces v ∖ u and u ∖ v, and at most one pair is not free, none if g(u) = 1. The result of an exchange along free paths has g = 1. By Lemma 5 it has φ ≤ 1, because one of the two bases has φ = 0. If its trace is a base of Y₈, it is a base. So there must be a pairing, and one pair to leave out if g(u) = 0, such that no exchange along a nonempty set of the other pairs has a trace in 𝒢. For each two traces this is a finite check. In particular every base with φ = 0 must be compatible in this sense with all T_K, K ∈ S.

**Case A, J = {Y₈}.** The bases with g = 1 all have traces outside 𝒢. We use nothing about bases with g = 0. Consider the weights of the traces (v, g). They satisfy the linear conditions g(x) > 0, s ≤ x_e ≤ 1 − s, 2s ≤ 1, δ_K > 0, δ_H < 2s, δ_K ≥ 2s for K ≠ H, δ_K < 3s for K ∈ S, and all bases are compatible with T_K for K ∈ S. For every H (or none) and every S these conditions are contradictory. **EXACT:** 575 cases, each with one integer certificate. For H absent and S = ∅ there is nothing to prove, since J would be empty.

**Case B, J = {Y₈, N} and S ⊆ {H}.** There is an H, since otherwise J = {N}. The only bad traces at s are those with f_H ≥ 2. Then Theorem 6 holds for J with f_H in place of a line, for the node j = N. Its proof uses the other node only through Lemma 5 and through "f ≤ 1 is met", and all counts in step 5 use only f_H(w) ≥ 2 for a missed node. So Σ := δ_H + δ_l is at least 4s or at least 1 + s. The first contradicts δ_H, δ_l < 2s. The second gives s > 1/3, but 5s ≤ x(T) = 1 + δ_l < 1 + 2s gives s < 1/3.

**Case C, J = {Y₈, N} and S ⊄ {H}.** By Lemma 9 every base is bad through l, with φ = 2, or through some K with f_K ≥ 2. Record for each base its type: the trace, g, φ ∈ {0, 1, 2} and the facet S₀ that makes it bad. Each type requires strict linear inequalities on x, namely f_{S₀}(v)·ψ(x) > δ_{S₀} for every functional ψ of height one at v. We use for ψ the coordinates on Y₈, δ_K if f_K(v) = 1, δ_l if φ = 1, and g if g(v) = 1. In addition we have the conditions of case A, 0 < δ_l < 2s and Σ(φ + 1) = x(T) ≥ 5s.

If there is an H, this together with rule (E) is contradictory.

If there is no H, we also use steps 1 to 4 of Theorem 6 with j = N. Let v₂ be a base with g = 1, trace in 𝒢 and φ = 2. It exists because J is minimal. For traces a, b write a → b *safe* if some strong ordering from a to b in Y₈ has all its mixes in 𝒢, including b, and *almost safe* if this holds for all mixes except possibly b. As Y₈ is a direct summand we may choose this ordering in the exchange paths.

- *Case C0: some base u with g = 0, φ = 0 has v₂ → u safe for some such v₂.* Steps 1 and 2 give an exchanged set X₁ with g = 1, a trace a ∈ 𝒢, and a collinear triple {h, α, z} in N with z ∈ l and h, α ∉ l. Record for each base which of h, α it contains. Then
  1. a base with g = 1, φ = 2, trace v ∈ 𝒢 and a → v safe contains h and α;
  2. a base with g = 0 and a → v safe contains h or α;
  3. any other base with g = 1 and a → v almost safe contains h or α;
  4. if A has g = 1, φ = 2, trace in 𝒢, and U has φ = 0, then the point of U off l is in A, provided the traces are safe if g(U) = 0, or almost safe if g(U) = 1.

  *Proofs.* (1) If h ∉ v, exchange h in X₁ along its path. All paths are free. The new triple is {α, z, c} with c ∉ {h, α, z}. The line of α, z is {h, α, z}, so it is a base meeting l, with trace in 𝒢. The same for α. (2) If both are missing, one of their paths is free. Exchange along it. (3) If both are missing, exchange along a path of h or α that does not use all pairs of Y₈. One of the two is such a path, or the traces are equal. (4) For g(U) = 0 this is step 1. For g(U) = 1 all paths are free. Let U have points q, q′ ∈ l and h′, and suppose h′ ∉ A. If the path to h′ uses a pair of Y₈, exchange the paths to q and q′. The trace is a proper mix, and the triple contains q, q′ and a point off l. If it uses none, one of the paths to q, q′, say to q, does not use all pairs. Exchanging it alone, and together with the path to h′, gives {q, d, d′} and {q, h′, d} for two points d, d′ of A. Both must be collinear, so q lies on a line with four points. ∎

  Moreover x_h, x_α ∈ [s, 1 − s] and the other points of T, at least three, have total at least 3s. The points h, α give further functionals of height one.
- *Case C1: there is no such pair.* Fix the trace a of one v₂. Then no base with g = 0, φ = 0 has a safe trace seen from a, and no base of type v₂ is safe with a base with g = 0, φ = 0.

The program goes through all H, all S, and in C0 and C1 all traces a ∈ 𝒢.

**EXACT.** In all cases the conditions are contradictory:

| case | choices | cases | systems | largest tree |
|---|---|---:|---:|---:|
| A | all H or none, all S | 575 | 575 | 1 |
| C, no H | all S ≠ ∅, C0 and C1, all a | 7,428 | 7,798 | 41 |
| C, with H | all H, all S ⊄ {H} | 498 | 142,648 | 8,627 |

This contradiction proves the theorem. For the last sentence use Lemma 2 of [coning](coning_REPORT.md) as in Theorem 7. ∎

**The search and the check.** `search.cpp` branches on two kinds of statements. Either a linear inequality q(x) > 0 holds, or it fails and all types that need it are absent. Or a type occurs and all types incompatible with it are absent, or it does not occur. Each leaf is a nonnegative integer combination of the conditions, with a positive weight on a strict one, that is at most zero on every remaining type. A floating-point simplex method proposes it, and it is then verified in integers. `check.py` builds the types, the conditions and the exchange tables a second time from the definitions, in Python integers, shares no code, and checks every branch and every leaf. It also checks that Y₈ is SBO and that no case is missing. Both programs implement the rules stated above. So an error in a rule would not be found by comparing them.

**Independent test of the conclusion (SAMPLING).** `sample.py` uses none of the rules. It takes Y₈ with X₇ or X₈, or Y₈ alone, against random partition matroids, and targets built from few bases that miss chosen facets. It enumerates all common bases in integers. In 189,664 targets, 81,294 with a critical facet and 943 with one in each node, a good base always existed. The smallest fraction of good bases was 1/3. Partition matroids are only a small part of the partners covered by the theorem.

## 4. Controls

- **M(K₄) against opposite pairs** fails IDP. M(K₄) is not in 𝒦ˢ or 𝒯, and only three points lie off a line. So Lemma 9, which needs five, and Theorem 6 do not apply. It is not SBO either.
- **C10P** has IDP but not ICP. It is a polytope with ten vertices in five coordinates and not a pair of matroids: it has a facet with normal (1, 1, −2, −1, −2), which is impossible for the common base polytope of two matroids and for coordinate projections of its faces by the [facet lemma](alln_REPORT.md). So Theorems 10 and 11 do not apply. The proofs use the two matroids from the start, for the exchange paths and for the faces.
- **Without exchange** (`NOEXCHANGE=1`) the search ends `OPEN` in cases A and C. So the argument uses SBO, not only the facets of Y₈.
- Proofs with a missing case or a wrong leaf are rejected by `check.py`.

## 5. Errors found and failed attempts

- **A cell list that was too large.** A first version replaced Y₈ by smaller SBO matroids inside it. For 11 disconnected ones the list of inequalities omitted an equation, so the region was too large. The independent checker rejected it. The final proof uses no cells.
- **A missing reference trace.** In case C1 both programs first used only one trace a. This was found when the proof was written out, not by the checker. All traces are now used.
- **Only the bases with g = 1.** Without "every base is bad", the conditions in case C could be satisfied, even with cells at both nodes, with X₇ or X₈ in place of a general node, and with exchange paths through both nodes at once.
- **Only the facets of Y₈.** Without exchange the condition fails at interior points of Y₈, as noted in [weak nodes](weak_REPORT.md).

## 6. What remains

1. **Two copies of Y₈.** Without the bases T_K the argument of case B gives 3s for the node of rank four, and 4s are needed. HEURISTIC searches never found a total below 5s. The method of case C should be tried with both nodes recorded in full. **UPDATE:** this works, see [two copies of Y₈](twonode_REPORT.md).
2. **Y₈ with two nodes of 𝒯, and four nodes of 𝒯.** The obstacle is the one stated after Theorem 10.
3. **Other single nodes.** **UPDATE:** done for every SBO matroid on at most nine elements in [one arbitrary node](onenode_REPORT.md). Case A uses only the facets of the node and SBO of the partner, and it needed one certificate per case. The same computation can be tried for SBO matroids of rank four on nine elements that are not known to be in 𝒦ˢ. This is the next step toward the general conjecture.
4. The general SBO conjecture.
