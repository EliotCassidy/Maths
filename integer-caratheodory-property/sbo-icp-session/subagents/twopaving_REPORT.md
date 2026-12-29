# Two sparse paving nodes of any size

## Summary

- **PROVED, Lemma 33.** An exchange rule that cuts all paths at both exceptional nodes. Between two common bases every change splits into independent unit steps. It sharpens [Lemma 27](twonode_REPORT.md) when both nodes are relaxed to uniform matroids.
- **PROVED, Lemma 34.** Let one row be chosen on each of two sparse paving nodes, with thresholds a and b. If every common base with g = 1 has height at least a on the first row or at least b on the second, and both rows are needed, then the two heights add up to at least **a + b − 2** for every such base. No case lists.
- **PROVED given the hypothesis on small minors, Theorem 36.** All nodes are in 𝒦ˢ except **at most two, on the same side or on different sides, of any rank and size**. These two are sparse paving SBO matroids whose minors of rank r′ on n′ elements with |n′ − 2r′| ≤ 1 are in 𝒦ˢ. Then WUC holds, hence affine ICP in every degree, in every labelling.
- **COMPUTER-ASSISTED through Theorem E8, Corollary 37.** In rank four the hypothesis only concerns minors on eight and nine elements: no minor Y₈, and all rank-four minors on nine elements in 𝒦ˢ.
- **PROVED, Proposition 38.** What the argument gives inside the band |n − 2r| ≤ 1.
- **OPEN.** Two arbitrary sparse paving SBO nodes. The missing case is exactly a node with |n − 2r| ≤ 1 that either has two or more critical rows or has the noncritical blocker described in Proposition 38. So the theorem for two sparse paving nodes **without** a hypothesis on minors is not proved. The general conjecture is open.

[Reproduction](../code/twopaving/README.md). These are internal checks. No external review is claimed.

**Relation to earlier results.** Theorems 16, 21–24 and 29–32 allow a single exceptional node and use that each base has one blocker. With two nodes a base may be blocked at either, and moving away from one blocker can run into the other. Lemma 34 controls this. In rank three Theorem 36 gives [Theorem 7](multiweak_REPORT.md) again for lines of three points. For one node outside the band it is [Theorem SP](weak_REPORT.md).

## 1. Setting

N₁ and N₂ are direct sums of SBO nodes on the same set, x is in both base polytopes, F is the smallest face of B(N₁) ∩ B(N₂) containing x. *Bases* are vertices of F. A and B are two sparse paving nodes on which x is interior, on the same or on different sides, of ranks r and r′ on n and n′ elements, all these numbers and coranks at least three. Let s be the least positive number among all x_e and 1 − x_e, and g the function y_e or 1 − y_e with g(x) = s. So s ≤ 1/2, and the bases with g = 1 have total weight s in every representation of x.

For a nonbasis K of A (|K| = r) let f_K(y) = r − 1 − y(K) and δ_K = f_K(x) > 0. Bases have f_K ≥ 0. Among r-sets only K itself has f_K < 0. Put ρ = min(r, n − r). For an r-set w we have f_K(w) + 1 = |w∖K| ≤ min(r, n − r), so f_K(w) ≤ ρ − 1. Call K *critical* if δ_K < (ρ − 1)s. The same notation is used for B.

A base w is *blocked* by K if f_K(w) ≥ 2 and f_K(w)·ψ(x) > δ_K for all functions ψ of height one at w, that is ψ(w) = 1, among y_e and 1 − y_e on both nodes, their rows, and g and 1 − g. A base is *good* if it is not blocked. As in [Proposition 8](y8pair_REPORT.md), a good base allows the induction step. If g(w) = 1 and f_K(w)·s ≤ δ_K for all rows K of A and B with f_K(w) ≥ 2, then w is good.

## 2. Cutting at both nodes

A *relaxed base* is a vertex of the face obtained when A and B are replaced by uniform matroids of the same rank, all other conditions of F being kept. As x is interior on A and B, bases of F are the relaxed bases whose traces on A and B are bases of A and B. A trace that is a nonbasis is called *forbidden*. Two forbidden traces on one node are never adjacent, that is, they never differ by exchanging one pair, because distinct nonbases meet in at most r − 2 points.

**Lemma 33 (PROVED).** Let v and u be relaxed bases. Their traces can be split into the following units.

- *Pure A units*: one point leaves the trace on A and one enters. The trace on B does not change.
- *Pure B units*, likewise.
- k *halves of the first kind* and k *halves of the second kind*. A half of the first kind removes one point from the trace on A. A half of the second kind adds one. On B each half also changes one point: all halves of one kind remove one, all of the other kind add one.

Every choice of pure units together with equally many halves of both kinds can be exchanged in v, and the result is a relaxed base. If g(v) = g(u), it has the same value of g. If g(v) ≠ g(u), one unit or half, or a change that is invisible on both nodes, carries g. The value of g changes exactly when it is exchanged.

*Proof.* Let R₁ and R₂ be the sums of all other nodes on the two sides, taken on the face. They are SBO, being sums of minors of SBO matroids. Take strong orderings of R₁ and R₂ between the parts of v and u. Join each point of v∖u to its partner in u∖v.

*Same side.* Say A and B are on side 1. Side 2 is R₂ and covers every point. Points of A and B have one edge, all others two. So the components are cycles, and paths that begin and end with an edge of side 2. The ends of a path are one point of v and one of u, both in A ∪ B. Paths with both ends in A or both in B are the pure units. A path from a point of v in A to a point of u in B is a half of the first kind, and one from B to A a half of the second kind. As v and u have equally many points in A, there are equally many of both.

*Different sides.* Now points of A have no edge of side 1 and points of B none of side 2. A point in both is a component by itself. A path with both ends in A begins and ends with an edge of side 2, so it has ends in v and u and is a pure A unit. The same holds for B. A path with one end in A and the other in B has an even number of edges, so both ends are in v or both are in u. These, with the single points in both nodes, are the halves. Those in v remove a point from both traces, those in u add one to both.

If a union of components is exchanged, all pairs of both orderings are exchanged completely, so the bases of R₁ and R₂ stay bases. The sizes of the traces on A and B are kept if equally many halves of both kinds are used. The element of g is in v △ u if and only if g(v) ≠ g(u), and then lies in one component. ∎

Halves can be **paired freely**. A *joint unit* (i, j) is a half i of the first kind with a half j of the second. Exchanging (i, j) or (i, j′) gives adjacent traces on A and also on B, and the same holds for (i, j) and (i′, j).

Write h and l for the change of f_K and f_L caused by a unit, for fixed rows K of A and L of B. Both are additive. A pure A unit has h ∈ {−1, 0, 1} and l = 0. A pure B unit has h = 0 and l ∈ {−1, 0, 1}. For a joint unit h and l are in {−1, 0, 1}. On each node the half that removes a point contributes 0 or 1 and the half that adds one contributes 0 or −1.

**(S) Swaps.** Let e = (i, j) and e′ = (i′, j′) be joint units without common halves. If h(e) ≤ 0, so that h(e) + h(e′) ≤ 1, one of the swaps (i, j′), (i′, j) has h ≤ 0. Indeed the two swaps have the same sum, and two integers with sum at most 1 are not both positive. Each swap is adjacent to e on both nodes. The same holds for l.

## 3. The two heights add up

**Lemma 34 (PROVED).** Let K be a row of A, L a row of B, and a, b ≥ 1. Suppose

1. every base w with g(w) = 1 has f_K(w) ≥ a or f_L(w) ≥ b;
2. some base with g = 1 has f_K ≤ a − 1, and some base with g = 1 has f_L ≤ b − 1.

Then **f_K(w) + f_L(w) ≥ a + b − 2** for every base w with g(w) = 1.

*Proof.* Suppose the base v has g(v) = 1 and f_K(v) + f_L(v) ≤ a + b − 3. By symmetry let f_K(v) ≥ a. Put D = f_K(v) − (a − 1) ≥ 1. Then f_L(v) ≤ b − 2 − D. Let u be a base with g(u) = 1 and f_K(u) ≤ a − 1. By (1) f_L(u) ≥ b. Take the units between v and u, with some pairing of the halves.

Call a relaxed base with g = 1, f_K ≤ a − 1 and f_L ≤ b − 1 *low*. By (1) every low relaxed base has a forbidden trace on A or on B. We write A-ok and B-ok if the trace is not forbidden. So no low relaxed base is both.

The changes h of all units add up to at most −D. Hence at least D units have h = −1. Let S be the result of exchanging D of them in v. Then f_K(S) = a − 1 and f_L(S) ≤ b − 2, so S is low. For the units that remain, the sum of h is f_K(u) − (a − 1) ≤ 0. So **S + e is low for one remaining unit e with h(e) ≤ 0**, and more generally for sets with h ≤ 0 and l ≤ 1 in total. We say that a unit touches A if it is pure A or joint.

*Case 1: S is B-ok, so not A-ok.* As u is A-ok, some remaining unit touches A. Those that touch A have h ≤ 0 in total, so one of them has h ≤ 0. If p is pure A with h(p) ≤ 0, S + p is low, A-ok and B-ok, a contradiction. So all remaining pure A units have h = 1, and there is a joint unit e with h(e) ≤ 0. S + e is low and A-ok, so it is not B-ok.

Suppose another joint unit e′ remains. As h(e) ≤ 0, we have h(e) + h(e′) ≤ 1. Take the swap with h ≤ 0 from (S). Added to S it is A-ok, being adjacent to S, and B-ok, being adjacent to S + e. This is a contradiction. So e is the only joint unit that remains.

All other remaining units are pure. S + e is not B-ok and u is, so there is a pure B unit q. S + e + q is A-ok and B-ok, so it is not low. As f_L(S) ≤ b − 2, this forces f_L(S) = b − 2 and l(e) = l(q) = 1. Now f_L(v) ≤ b − 2 − D shows that each of the D units exchanged in S has l = 1. They also have h = −1, so they are joint. Consider the D + 1 joint units formed by them and e, and let Z = S + e. Z is A-ok and not B-ok. All of these units have l = 1, so on B one kind of halves contributes only 1 and the other only 0. Thus every pairing has l = 1. On A the D units contribute 0 by the half that removes and −1 by the half that adds. The unit e has contributions (0, −1), (0, 0) or (1, −1). Omit from Z one joint unit (i, j), where

- i and j are arbitrary if e has (0, −1);
- i is arbitrary and j is the half of e if e has (0, 0);
- i is the half of e and j is arbitrary if e has (1, −1).

What remains has D units with h = −D and l = D in total. So it is low. It is adjacent to Z on B, so B-ok, and therefore not A-ok. As D + 1 ≥ 2, there are two such choices with a common half. They give adjacent traces on A, both forbidden. This is a contradiction.

*Case 2: S is A-ok, so not B-ok.* If a pure B unit q remains, S + q is low, A-ok and B-ok, a contradiction. So none remains, and as u is B-ok, some joint unit does.

*Some remaining joint unit e has h(e) ≤ 0.* S + e is low and B-ok, so not A-ok. A second joint unit gives a contradiction as in case 1, with A and B interchanged: the swap from (S) is adjacent to S on B and to S + e on A. So all other remaining units are pure A. If one of them, p, has h(p) ≤ 0, S + e + p is low, A-ok and B-ok. So all have h = 1. There is at least one, as u is A-ok, and at most one, as the sum of h is at most 0. Hence u = S + e + p, and f_L(u) ≤ b − 2 + 1 < b, a contradiction.

*All remaining joint units have h = 1.* Let e be one. As the sum of h is at most 0, a pure A unit p with h(p) = −1 remains. S + e + p is low and B-ok, so not A-ok. If a further pure A unit p′ with h(p′) ≤ 0 remains, S + e + p + p′ is low, B-ok and A-ok, a contradiction. So p is the only pure A unit with h ≤ 0. As the sum is at most 0, nothing remains besides e and p. So u = S + e + p, which is not A-ok, a contradiction.

*Case 3: S is neither.* A joint unit e with h(e) ≤ 0 gives S + e, which is low, A-ok and B-ok. So all remaining joint units have h = 1. Some remaining units touch A and their h add up to at most 0, so a pure A unit p with h(p) ≤ 0 remains, with h(p) = −1 if there is a joint unit. If a pure B unit q remains, S + p + q is low, A-ok and B-ok. So none does, and there is a joint unit e because u is B-ok. Now S + e is A-ok and B-ok, and S + e + p is low and B-ok, so not A-ok. The end of case 2 applies word for word. ∎

**UPDATE:** [Lemma 46](widepaving_REPORT.md) proves this for all paving nodes, with a shorter proof.

**Remark.** The lemma uses SBO for all other nodes. For A and B only sparse paving is used. The constant 2 cannot be replaced by 1 in the abstract model of section 6.

**Lemma 35 (PROVED).** Assume (1) and (2) of Lemma 34 with a ≥ 3 and b ≥ 2. Then no base with g = 0 has f_K = f_L = 0.

*Proof.* Let u₀ be such a base. By (2) and (1) there is a base t with g(t) = 1, f_L(t) ≤ b − 1 and f_K(t) ≥ a ≥ 3. Take the units from u₀ to t and exchange always the part γ that carries g. *Low* and *ok* are as before. Each exchange raises f_K and f_L by at most one.

*γ is invisible on both nodes.* The result is low and has the traces of u₀.

*γ is pure A.* Let z = u₀ + γ. It is B-ok with f_K ≤ 1 and f_L = 0, so not A-ok. At least two further units touch A. If p is a pure one, z + p is low, A-ok and B-ok. Otherwise there are two joint ones, (i, j) and (i′, j′). Then z + (i, j) and z + (i, j′) are low and A-ok, and adjacent on B, so one of them is B-ok.

*γ is pure B.* Let z = u₀ + γ. It is A-ok with f_K = 0, f_L ≤ 1, so not B-ok. At least three units touch A. If f_L(z) = b − 1, the remaining l add up to at most 0. Otherwise f_L(z) ≤ b − 2, and we need no condition on l. Call a remaining unit *cheap* if l ≤ 0 or f_L(z) ≤ b − 2. As t is B-ok, a cheap unit that touches B remains. If it is pure B, adding it to z gives a contradiction. So it is a joint unit e, and all cheap units that touch B are joint. Suppose a second joint unit e′ remains. If every unit is cheap, add e or a swap to z. Otherwise l(e) ≤ 0, and we add e or the swap of (S) with l ≤ 0. In both cases we get two low relaxed bases that are B-ok and adjacent on A, so one of them is A-ok. So e is the only joint unit, and at least two pure A units p remain. z + e is low and B-ok, so not A-ok, and has f_K ≤ 1. Then z + e + p is low, A-ok and B-ok.

*γ is a half*, say i of the first kind. For each of the k halves j of the second kind let z_j = u₀ + (i, j). These are low with f_K, f_L ≤ 1 and pairwise adjacent on A and on B. So at most one is not A-ok and at most one is not B-ok, and k ≤ 2. If k = 2, one of them, z, is not A-ok but B-ok. As f_K(t) ≥ 3, there is a pure A unit p, and z + p is low, A-ok and B-ok. If k = 1, at least two pure A units and otherwise only pure B units remain. If z = z_j is B-ok, use z + p. If not, a pure B unit q remains with f_L(z + q) ≤ b − 1, because f_L(t) ≤ b − 1. One of z + q and z + q + p is A-ok, and both are low and B-ok. ∎

## 4. At most one row matters outside the band

Let n ≥ 2ρ + 2, that is, |n − 2r| ≥ 2.

**(a)** A has at most one critical row. This is the inequality of [Theorem SP](weak_REPORT.md#4-sparse-paving-matroids), applied to A or to its dual.

**(b) If A has a critical row K, no base is blocked by another row K′ of A.** Let w be blocked by K′, f = f_{K′}(w), t = δ_{K′}/f. Then t < x_e for e ∈ w and t < 1 − x_e for e ∉ w, for all e in A. Let j = r − 2 − |K ∩ K′| ≥ 0, I = K ∩ K′ and O the complement of K ∪ K′ in A. Then |I| + |O| = n − 4 − 2j, and

  f_K(y) + f_{K′}(y) = j + Σ_I (1 − y_e) + Σ_O y_e  for all y with y(A) = r.

At w the last two sums count m = f_K(w) + f − j elements. For these the term at x is larger than t, for the others it is at least s. So

  δ_K ≥ j + tm + s(n − 4 − 2j − m) − tf = j(1 − t − s) + (t − s) f_K(w) + s(n − 4 − f).

Here t < 1 − s, as w has a point e in A and x_e ≤ 1 − s. By (a) K′ is not critical, so tf ≥ (ρ − 1)s and t ≥ s, because f ≤ ρ − 1. Hence δ_K ≥ s(n − 4 − f) ≥ s(n − 3 − ρ) ≥ s(ρ − 1), and K is not critical. Contradiction. ∎

## 5. The theorem

Let 𝒮 be the class of sparse paving SBO matroids all of whose minors of rank r′ on n′ elements with |n′ − 2r′| ≤ 1 are in 𝒦ˢ. It is closed under minors.

**Theorem 36 (PROVED).** Let M₁, M₂ be matroids on the same set with presentations in which all nodes are in 𝒦ˢ except at most two in total, on the same side or on different sides, which are in 𝒮. Then M₁, M₂ have WUC, hence affine ICP in every degree. The same holds with duals of members of 𝒮.

*Proof.* We use the induction of Theorems [C](coning_REPORT.md), [7](multiweak_REPORT.md) and [25](twonode_REPORT.md). A dual node is moved to the other side. Members of 𝒮 of rank or corank at most two, disconnected ones and those with |n − 2r| ≤ 1 are in 𝒦ˢ. The facets of any other member give its deletions and contractions, which are in 𝒮, and sums of two uniform matroids. So the number of exceptional nodes never grows. A node at which x is a vertex imposes nothing. It remains to find a good base when x is interior on each exceptional node, and these have |n − 2r| ≥ 2.

If no exceptional node has a critical row, every base with g = 1 is good. If exactly one has, let K be its critical row, unique by (a). In a representation of x the bases with g = 1 have total weight s, and f_K ≥ 0 on the others. So some base with g = 1 has f_K ≤ δ_K/s, and it is good.

Now let both have critical rows, K on A and L on B, unique by (a). Suppose no base is good. Let a be the least integer with a ≥ 2 and δ_K < as, and b the same for δ_L. A base with g = 1, f_K ≤ a − 1 and f_L ≤ b − 1 is good. So (1) of Lemma 34 holds. The averages of f_K and f_L over the bases with g = 1 in a representation of x are at most δ_K/s < a and δ_L/s < b, which gives (2). By Lemma 34 f_K + f_L ≥ a + b − 2 on all bases with g = 1. By (b) every base is blocked by K or by L. So f_K + f_L ≥ 2 on **all** bases. Averaging over a representation of x gives

  (a + b)s > δ_K + δ_L ≥ (a + b − 2)s + 2(1 − s) = (a + b)s + 2 − 4s ≥ (a + b)s,

as s ≤ 1/2. Contradiction. So some base is good, and the induction step applies. ∎

**Corollary 37 (COMPUTER-ASSISTED, through Theorem E8).** Let A and B be sparse paving SBO matroids of rank or corank four, on any number of elements, without a minor Y₈ and with all minors of rank four on nine elements (or their duals) in 𝒦ˢ. They can be the two exceptional nodes in Theorem 36.

*Proof.* The minors in question have at most eight elements or are of rank four on nine elements, up to duality. A sparse paving matroid of rank r′ on n′ ≤ 8 elements with |n′ − 2r′| ≤ 1 is in 𝒦ˢ by [Theorem E8](coning_REPORT.md) unless it is Y₈. X₇ and X₈ have rank three on eight elements. ∎

**Proposition 38 (PROVED), inside the band.** Let A and B be sparse paving nodes of any size, x interior on both, each with **exactly one** critical row, K and L, and a, b as above. If no base is good, then

- some base with g = 0 and f_K + f_L ≤ 1 is blocked by a noncritical row of a node with |n − 2r| ≤ 1, and
- s > 1/3 or a = b = 2.

*Proof.* Lemma 34 applies as before. If all bases had f_K + f_L ≥ 2, the last computation would give a contradiction. So some base has f_K + f_L ≤ 1. It has g = 0, because a + b − 2 ≥ 2. It is blocked by another row, and by (b) this row belongs to a node in the band. (Its proof uses only that K is critical and K′ is not.) If a ≥ 3 or b ≥ 3, Lemma 35 gives f_K + f_L ≥ 1 on all bases with g = 0. So (a + b)s > (a + b − 2)s + 1 − s, and s > 1/3. ∎

**How much this covers.** In rank and corank three the hypothesis always holds. In rank four and higher it is a condition on finitely many small minors for each rank, and we do not show an explicit member of 𝒮 of rank at least four that is outside 𝒦ˢ.

**What is missing.** Inside the band a node can have two critical rows, already for Y₈. Then bases may be blocked by either, and Lemma 34 does not apply, since moving away from K can end at a base blocked by the second row. For one node with n = 2r + 1 this is why [Theorem 16](nodecube_REPORT.md) removes two bases at once. For two nodes the matching step is not known here. As members of larger ranks have minors in the band, this case is needed for all pairs of sparse paving nodes. **UPDATE:** [Theorem 41](band_REPORT.md) settles it for one node in the band next to one outside, except for band sizes of at most 16 elements.

## 6. Checks

**EXACT, abstract model.** The proofs of Lemmas 34 and 35 only use the units of Lemma 33, their costs, and that forbidden traces are pairwise not adjacent. For bounded numbers of units the statement is a finite list of 2-SAT problems. `units.cpp` goes through all costs, and `units.py`, which shares no code, repeats the smallest sizes with a different algorithm.

| statement | pure A, pure B, halves of each kind at most | cost patterns | violated |
|---|---|---:|---:|
| Lemma 34 | 3, 3, 3 | 10,910 | 0 |
| Lemma 35, a = 3, b = 2 | 3, 2, 3 | 83,224 | 0 |
| Lemma 35, a = 4, b = 3 | 3, 2, 2 | 4,265 | 0 |
| Lemma 34 with a + b − 1 instead (control) | 2, 2, 2 | 806 | 32 |
| Lemma 35 with a = b = 2 (control) | 2, 2, 2 | 10,922 | 613 |

Both programs agree on the four cases with bounds 2, 2, 2. A violated pattern shows that the argument needs the stated constants. It is not a pair of matroids.

**SAMPLING, real systems.** `real.cpp` shares no code with the other programs. It draws two sparse paving nodes, on one side or on different sides with overlapping ground sets, partition matroids for the rest and a random face, and lists all common bases. For all pairs of rows and all thresholds that satisfy (1) and (2) it tests Lemma 34. In 101,629 systems the hypotheses held 568,702 times, and 22,926 times with a + b − 2 > min(a, b). There was no violation, and equality occurred 11,280 times.

**SAMPLING, the theorem.** `sample.py` works in exact integers from the definitions of section 1, with nodes of rank and size (3,8), (3,9), (4,10), (5,8), (6,10). It keeps only targets at which both nodes have a critical row. At each of 3,962 such targets there was a good base with g = 1. No node had two critical rows and no other row blocked a base. The systems are random and the nodes are not tested for SBO, which section 3 does not need for A and B. The search stops after a fixed time, so repeated runs give other counts.

**Controls.** M(K₄) with the opposite pairs fails IDP. At the target 1/2 `sample.py k4` finds that every base is blocked. M(K₄) has n = 2r and is not SBO, so it is excluded as an exceptional node by the band and by SBO, and as any other node by the strong orderings in Lemma 33. C10P is a ten-vertex polytope that is not a pair of matroids. It has no nodes and no exchange paths, so nothing here applies to it.
