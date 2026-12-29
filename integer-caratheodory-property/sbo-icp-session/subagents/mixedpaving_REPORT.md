# A sparse paving node with several critical rows next to a paving node

## Summary

- **PROVED, Lemma 50.** Let A be a sparse paving node with |n − 2r| ≤ 1 and high thresholds, and B a paving node on which only one row L blocks bases with g = 1. If there is neither a good base nor a usable pair, then any base v with g = 1 that is not blocked on B is close on A to all bases u for which f_L(u) is not too large.
- **PROVED given a hypothesis on minors, Theorem 51.** Two exceptional nodes, on the same side or on different sides, among Proposition 17 partners, may each be one of the following, or a dual:
  - a sparse paving SBO matroid whose minors with |n′ − 2r′| ≤ 1 on at most 163 elements are Proposition 17 partners;
  - a paving SBO matroid whose minors that are not [wide](widepaving_REPORT.md) are Proposition 17 partners.

  Then WUC holds, hence affine ICP in every degree and labelling.
- **OPEN.** A paving node that is not sparse paving and has several critical rows, next to a second exceptional node. More than two exceptional nodes, other SBO nodes, and the general conjecture.

Theorem 51 contains [Theorem 45](bothband_REPORT.md), where both nodes are of the first kind, and [Theorem 48](widepaving_REPORT.md) with 𝒢 in place of 𝒦ˢ, where both are of the second kind. The new case is one node of each kind. As before we do not show an explicit new member of either class of high rank.

[Reproduction](../code/mixedpaving/README.md). These are internal checks. No external review is claimed.

## 1. Setting

Notation is from [the band report](bothband_REPORT.md) and [the report on wide paving nodes](widepaving_REPORT.md). G is the set of bases with g = 1. A member of G that no row blocks is good.

**A** is sparse paving with |n − 2r| ≤ 1, and ρ is the smaller of its rank and corank. Assume ρ ≥ 62, that A has a critical row, and that A is *deep* in the sense of [section 1 there](bothband_REPORT.md#1-setting). So a row K of A blocks w ∈ G only if f_K(w) ≥ ρ − 2, and

- *A odd:* K blocks w only if f_K(w) = ρ − 1;
- *A even:* at most one row H blocks traces with at most one point in H, and all other blocked traces are complements of rows.

**B** is paving, and at most one of its rows, L, blocks members of G. If L exists, let b ≥ 2 be least with δ_L < bs. Then w ∈ G is blocked on B if and only if f_L(w) ≥ b. If L does not exist, put b = ∞ and f_L = 0 below. Assume that all other rows of B have slack at least s(m − 1), where m − 1 is their greatest height. By [Lemma 47](widepaving_REPORT.md#3-at-most-one-critical-row) all this holds if B is wide.

**Usable pairs.** Let v, w ∈ G be adjacent on A, blocked by different rows of A, and not blocked on B. This is possible for odd A only. Then the induction step can be made with v and w. This is [Lemma 42](bothband_REPORT.md#2-two-bases-blocked-on-both-nodes), where the rows of B need a remark. Rows other than L hold in the whole polygon, as they have slack at least s times their greatest height. If f_L(v) or f_L(w) is at least two, then b ≥ 3 and δ_L ≥ (b − 1)s, so L holds as well. If both are at most one, L is treated like a partner facet with such heights: heights one and one bound the total and give the equation of the sum, heights one and zero do not cut the polygon. Condition (2) of Lemma 42 holds because both blocking rows belong to A.

**Facts on forbidden traces of B.** Let w be an allowed trace.

- **(C)** *For c ∉ w at most one of the sets w + c − a, a ∈ w, is forbidden.* This is (C) in the report on wide nodes.
- **(D)** *If w − y₁ + z₁ is allowed and z₂ is another point outside w, at most one of the sets w − y₁ + z₁ + z₂ − y, y ∈ w, y ≠ y₁, is forbidden.* This is (C) for w − y₁ + z₁.
- **(E)** *Let q₁, q₂, q₃ be exchanges of three disjoint pairs of points. After two of them, or after all three, the trace is allowed.* If w + q₁ and w + q₂ are forbidden, the rows containing them are different, since a common one would contain w. The trace w + q₁ + q₂ is adjacent to both, and adjacent forbidden traces lie in the same row. So it is allowed. The same holds for any two, and for any allowed trace in place of w. So we may assume that at most one of the w + q_i is forbidden, and that w′ = w + q₁ is allowed. If w′ + q₂ and w′ + q₃ are both forbidden, w′ + q₂ + q₃ is allowed.

## 2. Close on A

**Lemma 50 (PROVED).** Suppose there is no good base and no usable pair. Let v ∈ G with f_L(v) ≤ b − 1.

1. If f_L(v) ≤ b − 3, then every base u differs from v by at most 12 exchanges on A.
2. Every base u with f_L(u) ≤ b + 3 differs from v by at most 24 exchanges on A.

*Proof.* Take the units from v to u without the part γ that carries g if g(u) = 0. As before we call them available. Every base obtained from v with them is in G. So if it is allowed on both nodes and f_L ≤ b − 1, it is blocked on A.

**At most four pure A units are available.** They do not change the trace on B. So this is [Lemma 43](bothband_REPORT.md#3-every-base-is-close-on-one-of-the-nodes), part 3.

**Halves.** On B some halves remove a point and the others add one. Call them *removers* y and *adders* z. On A the removers all have one sign and the adders the other, depending on the sides of the nodes. The contribution to f_L is 0 or 1 for a remover, and 0 or −1 for an adder.

**(∗)** *Let Y be a set of at least 8 available removers and Z a set of at least 5 available adders. Suppose that two removers in Y and two adders in Z, and also one of each, can always be exchanged with f_L ≤ b − 1. This is impossible.*

*A even.* As in Lemma 44 (b), at most three halves of each kind are not clean for A. So Y has five clean members and Z has two, z₁ and z₂. By (C) there is a clean y₁ ∈ Y such that v + (y₁, z₁) is allowed on B. Exchange y₁, z₁, z₂ and one of the other clean y ∈ Y. This gives at least four bases that are pairwise adjacent on A. By (D) at most one of them is forbidden on B. On A at most one is forbidden, H blocks none, and at most one is the complement of a row. So one is good.

*A odd.* By Lemma 44 (a) there is z ∈ Z such that among the bases v + (y, z), y ∈ Y, each row of A blocks at most two. These at least eight bases are pairwise adjacent on A. At most one is forbidden on A, and by (C) at most one on B. The other six are blocked by at least three different rows of A. Two of them are a usable pair. This proves (∗).

*1.* Two joint units raise f_L by at most two. So (∗) applies to all available halves if there are at least 8 of each kind. Hence one kind has at most 7. With γ, joint units give at most 8 exchanges on A, and there are at most 4 others.

*2.* If f_L(v) ≤ b − 3 use part 1. So let f_L(v) ≥ b − 2, and suppose that at least 20 available halves of each kind exist. Then

- at most 7 removers contribute 0. Otherwise take them as Y and all adders as Z in (∗): no pair raises f_L;
- at most 4 adders contribute −1. Otherwise take them as Z and all removers as Y in (∗).

If there are N ≥ 20 removers, the halves together change f_L by at least N − 7 − 4 ≥ 9. On the other hand f_L(u) − f_L(v) ≤ 5, and γ contributes at least −1. So all available units together change f_L by at most 6, and the pure B units by at most −3. So there are three pure B units that each lower f_L by one. By (E) two or all three of them can be exchanged in v so that the trace on B is allowed. The result v′ has the trace of v on A, g(v′) = 1 and f_L(v′) ≤ f_L(v) − 2 ≤ b − 3. From v′ to u at least 20 halves of each kind are still available. This contradicts what was shown in part 1.

So one kind has at most 19 available halves. With γ, joint units give at most 20 exchanges on A, and there are at most 4 others. ∎

## 3. The averages

**Proposition.** *In the setting of section 1 there is a good base or a usable pair.*

*Proof.* Suppose not. In a representation of x the bases with g = 1 have total weight s. If L exists, the average of f_L over them is at most δ_L/s < b. So some member of G has f_L ≤ b − 1. Choose v ∈ G with f_L(v) minimal and write f_L(v) = b − M, 1 ≤ M ≤ b. As v is not blocked on B, a row K of A blocks it. Put F = f_K(v). So F ≥ ρ − 2 ≥ 60 and δ_K < Fs ≤ F/2.

*M ≥ 3, or L does not exist.* By part 1 of Lemma 50 all bases have f_K ≥ F − 12. So F − 12 ≤ δ_K < F/2 and F < 24. Contradiction.

*M ≤ 2.* Let y be the weight of the bases with f_L ≥ b + 4 in a representation of x. All bases with g = 1 have f_L ≥ b − M, those with g = 0 have f_L ≥ 0, and b + 4 = (b − M) + (M + 4). So

  bs > δ_L ≥ (b − M)s + y(M + 4),

and y < Ms/(M + 4) ≤ s/3 ≤ 1/6. By part 2 of Lemma 50 all other bases have f_K ≥ F − 24, and f_K ≥ 0 on all. So

  F/2 > δ_K ≥ (1 − y)(F − 24) ≥ (5/6)(F − 24),

which gives F < 60. Contradiction. ∎

## 4. The theorem

Let 𝒢 be the class of [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). Let 𝒮* be the class of sparse paving SBO matroids whose minors of rank r′ on n′ ≤ 163 elements with |n′ − 2r′| ≤ 1 are in 𝒢, and 𝒫* the class of paving SBO matroids whose minors that are not wide are in 𝒢.

**Theorem 51 (PROVED).** Let M₁, M₂ be matroids on the same set with presentations in which all nodes are in 𝒢 except at most two, on the same side or on different sides, each of which is in 𝒮* or 𝒫* or is a dual of a member of 𝒫*. Then M₁, M₂ have WUC, hence affine ICP in every degree.

*Proof.* We use the induction of Theorem 45. Both classes are closed under minors, and 𝒮* under duality. Duals of members of 𝒫* are moved to the other side. Faces of these nodes are minors or sums of two uniform matroids, as in Theorems 45 and 48. If at most one exceptional node is left, use [Theorem 18](pavingnode_REPORT.md). So let x be interior on two exceptional nodes, neither of them in 𝒢. We need a good base or a step with two bases.

A member of 𝒫* outside 𝒢 is wide. A member of 𝒮* outside 𝒢 is wide too, unless |n − 2r| ≤ 1 and n ≥ 164. So there are three cases.

*Both nodes are wide.* The argument for [Theorem 48](widepaving_REPORT.md#4-the-theorem) gives a good base.

*Both are sparse paving with |n − 2r| ≤ 1 and at least 164 elements.* Use [Theorem 45](bothband_REPORT.md#5-the-theorem).

*A is sparse paving with |n − 2r| ≤ 1 and n ≥ 164, and B is wide.* Then ρ ≥ 82. By Lemma 47 B has at most one critical row L, and noncritical rows block no member of G.

- *A has no critical row.* If L does not exist, every member of G is good. Otherwise one with f_L ≤ δ_L/s is.
- *A has a critical row and is deep.* Use the proposition in section 3.
- *A is shallow.* Then it has exactly one critical row K, with threshold a ≤ ρ − 3 for even and a ≤ ρ − 2 for odd A. If L does not exist, some member of G has f_K ≤ δ_K/s and is good. Otherwise suppose that no base is good. As in Theorem 48, [Lemma 46](widepaving_REPORT.md#2-the-two-heights-add-up) gives f_K + f_L ≥ a + b − 2 on G. If f_K + f_L ≥ 2 held on all bases, the averages in Theorem 48 would give a contradiction. So some base has f_K + f_L ≤ 1. It is not good, so it is blocked by a row K′ other than K and L. By Lemma 47 K′ belongs to A, and it is not critical. By inequality (b) in [section 4 of the first report](twopaving_REPORT.md#4-at-most-one-row-matters-outside-the-band), whose proof applies here, δ_K ≥ s(n − 4 − (ρ − 1)). This is (ρ − 3)s for even and (ρ − 2)s for odd A. So a ≥ ρ − 2 or a ≥ ρ − 1. Contradiction. ∎

## 5. Checks

Every step has a proof by hand. The programs test the finite facts.

- **EXACT, `facts.py sat`.** Facts (C), (D) and (E) with one variable for each r-set, by a complete search in small ranks.
- **EXACT, `facts.py count`.** The case distinction in part 2 of Lemma 50 for all numbers of halves of each cost, which gives 19, and the last inequality, which fails from F = 60. Other bounds in place of b + 3 do not give a better value than 60.
- **SAMPLING, `nodes.cpp`,** which shares no code with `facts.py`, on random paving matroids. The lines in (∗) had the stated properties in 5,127,510 tests with sparse paving A in ranks 8 to 10 and paving B in ranks 8 to 11. A forbidden or blocked member occurred 1,320,649 times. Fact (E) held in 700,000 tests. In 179,896 of them all three pairs of exchanges were forbidden, so that all three were needed.

**A mistake that was found.** A first version of (E) claimed that among four exchanges some *pair* gives an allowed trace. `facts.py` refuted it, although random tests did not. The proof had used that w + q₁ + q₂ and w + q₁ + q₃ are adjacent, which is false. The present (E) replaces it, and the control in `facts.py` keeps the counterexample.

**Not tested.** Theorem 51 on actual pairs. New cases have at least 164 elements at A.

**Controls.** M(K₄) with the opposite pairs fails IDP. M(K₄) is sparse paving with n = 2r = 6, not wide, not SBO and not in 𝒢. So it is excluded as a node of either kind and as a minor of one, and the strong orderings in Lemma 33 exclude it as a partner. SBO of A enters through the three-cube in Lemma 43. C10P is not a pair of matroids and has no nodes, so nothing here applies to it.

## 6. What remains for paving nodes

Only pairs in which a node is paving, not sparse paving and not wide. Then neither nearly complementary traces nor a single critical row describe what is blocked. What is available:

- (C), (D), (E) and Lemma 46 hold for all paving nodes.
- For two critical rows K, K′ of a paving node with thresholds a, a′ one has a + a′ ≥ r − 1 + j + |O|, by (1) in the report on wide nodes. So at most one threshold is below (r − 1)/2.
- For a single exceptional node this case is [Theorem 18](pavingnode_REPORT.md). There the last step is a computation on at most nine points.

The missing part is a row with a low threshold next to rows with high ones, on the same node.
