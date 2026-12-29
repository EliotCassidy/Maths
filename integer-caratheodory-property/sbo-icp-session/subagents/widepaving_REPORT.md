# Two paving nodes with one critical row each

## Summary

Call a paving matroid of rank r on n elements **wide** if n ≤ 2r − 2, or if any two hyperplanes with at least r points have together at most n − 2 points.

- **PROVED, Lemma 46.** The sum inequality of [Lemma 34](twopaving_REPORT.md#3-the-two-heights-add-up) holds for **all paving** nodes, not only sparse paving ones. The new proof is shorter.
- **PROVED, Lemma 47.** A wide paving node has at most one critical row, and then no other row of it blocks any base.
- **PROVED given a hypothesis on minors, Theorem 48.** Two exceptional nodes, on the same side or on different sides, may be paving SBO matroids of any rank and size, or their duals, among nodes of the class 𝒦ˢ, if all their minors that are **not** wide are in 𝒦ˢ. Then WUC holds, hence affine ICP in every degree and labelling.
- **COMPUTER-ASSISTED through Theorem E8, Corollary 49.** The hypothesis holds for every paving SBO matroid of corank three. In corank four and any rank it only concerns Y₈ and minors of rank five on nine elements.
- **OPEN.** Paving nodes that are not wide, where a node can have several critical rows. More than two nodes, other SBO nodes, and the general conjecture.

For sparse paving matroids wide means |n − 2r| ≥ 2, so Theorem 48 contains [Theorem 36](twopaving_REPORT.md#5-the-theorem). In corank three the nodes are the duals of the rank-three matroids of [Theorem 7](multiweak_REPORT.md), so nothing is new there. We do not show an explicit new member in higher corank.

[Reproduction](../code/widepaving/README.md). These are internal checks. No external review is claimed.

## 1. Setting

Notation is from [two sparse paving nodes](twopaving_REPORT.md), sections 1 and 2, with A and B now paving. The *rows* of A are its hyperplanes H with |H| ≥ r. Put f_H(y) = r − 1 − y(H) and δ_H = f_H(x). Different hyperplanes meet in at most r − 2 points. A trace is *forbidden* if it is a nonbasis, that is, contained in a row. The row is then unique. x is interior on A and B, so bases of F are the relaxed bases with allowed traces on A and B, and [Lemma 33](twopaving_REPORT.md#2-cutting-at-both-nodes) holds without change. As there, *halves* of the first kind, denoted i, remove a point a_i from the trace on A, and halves of the second kind, j, add a point c_j.

Forbidden traces can now be adjacent. Two facts replace the old one:

**(A)** *Two adjacent forbidden traces are contained in the same row*, since they have r − 1 points in common.

**(C)** *Let w be an allowed trace and c ∉ w. At most one of the sets w + c − a, a ∈ w, is forbidden.* Two of them would be contained in one row by (A). This row would contain their union w + c, so also w.

## 2. The two heights add up

**Lemma 46 (PROVED).** Let A and B be paving, K a row of A, L a row of B, and a, b ≥ 1. Suppose

1. every base w with g(w) = 1 has f_K(w) ≥ a or f_L(w) ≥ b;
2. some base with g = 1 has f_K ≤ a − 1, and some base with g = 1 has f_L ≤ b − 1.

Then f_K(w) + f_L(w) ≥ a + b − 2 for every base w with g(w) = 1.

*Proof.* Suppose not. All bases in this proof have g = 1. Consider pairs (v, u) of bases such that

- f_K(v) + f_L(v) ≤ a + b − 3 and f_K(v) ≥ a, and
- f_K(u) ≤ a − 1,

and the same with A, K, a and B, L, b interchanged. By (1) and (2) such pairs exist. Choose one with |v △ u| minimal, and by symmetry let it be of the first type.

**(M)** *Every base z obtained from v by exchanging some but not all units between v and u has f_K(z) ≥ a and f_K(z) + f_L(z) ≥ a + b − 2.* Otherwise (v, z) or (z, u) would be a closer pair.

Put D = f_K(v) − a + 1 ≥ 1. Then f_L(v) ≤ b − 2 − D, and f_L(u) ≥ b by (1). So the changes l of f_L add up to at least D + 2 ≥ 3. Every pure or joint unit has h, l ∈ {−1, 0, 1}. Let k be the number of halves of each kind.

**At most one pure B unit exists.** For a pure B unit q the relaxed base u − q (undo q) has f_K = f_K(u) ≤ a − 1 and an allowed trace on A. By (M) its trace on B is forbidden. Let S_q be its row. Then S_q contains all points of the trace of u except the one that q brings in. So S_q ≠ S_{q′} for q ≠ q′. The trace of u − q − q′ is adjacent to those of u − q and u − q′, so by (A) it is allowed. As its f_K is still at most a − 1, this contradicts (M).

So the sum of the l is at most k + 1, and k ≥ 2.

**Which pairs are forbidden.** On A the half i contributes 0 or 1 to h, and j contributes 0 or −1. Let X be the set of the i that contribute 0, Y the set of the j that contribute −1, x = |X| and y = |Y|. Then h(i, j) = −1 exactly on X × Y. By (M):

- **(V)** for (i, j) ∈ X × Y the relaxed base v + (i, j) is forbidden on A or on B, since f_K + f_L changes by −1 + l ≤ 0;
- **(U)** for (i, j) ∉ X × Y the relaxed base u − (i, j) is forbidden on A or on B, since its f_K is at most f_K(u) ≤ a − 1.

By (C) only few pairs are forbidden on one node. On A, v + (i, j) brings in c_j, and u − (i, j) brings in a_i. So *on A at most one i for each j is forbidden at v, and at most one j for each i at u.* If A and B are on different sides, a half has the same sign on both nodes, and the same holds on B. If they are on the same side, the signs are opposite, and *on B at most one j for each i is forbidden at v, and at most one i for each j at u.*

**k ≥ 3, different sides.** By (U) and the last paragraph each i has at most two j with (i, j) ∉ X × Y. As k ≥ 3, every i is in X, and Y is not empty. For j ∈ Y all k ≥ 3 pairs (i, j) are forbidden at v, but at most two can be. Contradiction.

**k ≥ 3, same side.** (V) gives xy ≤ x + y, that is, (x − 1)(y − 1) ≤ 1. (U) gives k² − xy ≤ 2k.

- x = 0 or y = 0: k² ≤ 2k, a contradiction.
- x = 1: k² − y ≤ 2k with y ≤ k gives k = 3 and y = 3. The pairs outside X × Y are the six with i ∉ X. On A at most one is forbidden at u for each of the two i, on B at most one for each of the three j. This gives only five. The case y = 1 is symmetric.
- x = y = 2: k² − 4 ≤ 2k gives k = 3. The four pairs of X × Y are forbidden at v, on A at most one for each j ∈ Y, on B at most one for each i ∈ X. So each bound is attained and no pair is counted twice. The two pairs forbidden on A have different j. They also have different i, because each i ∈ X has a pair forbidden on B. So they are (i₁, j₁) and (i₂, j₂), and (i₁, j₂), (i₂, j₁) are forbidden on B. The row containing the trace of v + (i₁, j₁) on A contains all points of the trace of v except the one removed by i₁, and similarly for (i₂, j₂). So the two rows are different. The trace of v + (i₁, j₁) + (i₂, j₂) on A is adjacent to both, so it is allowed by (A). The same argument on B uses the other two pairs, and halves can be paired freely. So z = v + (i₁, j₁) + (i₂, j₂) is a base. It has h = −2 and l ≤ 2, so f_K(z) + f_L(z) ≤ f_K(v) + f_L(v). This contradicts (M), as k = 3.

**k = 2.** The l add up to at least D + 2 and at most k + 1 = 3. So D = 1, there is exactly one pure B unit q, and f_K(v) = a. Let S be the row containing the trace of u − q on B. It does not contain the point d that q brings in, since u is allowed.

*For each pair (i, j) one of v + (i, j) and v + (i, j) + q is allowed on B.* Suppose the first is forbidden. Its trace on B is adjacent to that of u − q, in which both joint units are exchanged and q is not. So it is contained in S, by (A). The second trace is adjacent to it and contains d ∉ S. By (A) it is allowed.

The pure A units do not change the trace on B. So by (M), without any condition on B,

- if the trace of v + (i, j) on A is allowed, then h(i, j) ≥ 0;
- if the trace of u − (i, j) on A is allowed, then h(i, j) = −1.

So on A alone all pairs in X × Y are forbidden at v, and all others at u. By (C) each i has at most one j with (i, j) ∉ X × Y. So every i is in X, and Y is not empty. But then for j ∈ Y both pairs (i, j) are forbidden at v, contradicting (C). ∎

**Remark.** That K is a row is not used, any subset would do. SBO is used for the other nodes, in Lemma 33, but not for A and B.

## 3. At most one critical row

For a row H put m_H = min(r, n − |H|). For an r-set w we have f_H(w) + 1 = |w∖H| ≤ m_H. Call H *critical* if δ_H < (m_H − 1)s. If H is not critical, it blocks no base with g = 1.

**Lemma 47 (PROVED).** Let A be wide and x interior on A. Then A has at most one critical row. If K is critical, no base is blocked by another row of A.

*Proof.* Let K ≠ K′ be rows, j = r − 2 − |K ∩ K′| ≥ 0, I = K ∩ K′ and O the complement of K ∪ K′. For all y with y(A) = r

  f_K(y) + f_{K′}(y) = j + Σ_I (1 − y_e) + Σ_O y_e.  (1)

Put c = r − 2 + j + |O| = 2r − 4 + n − |K| − |K′|. *If A is wide, then c ≥ m_K + m_{K′} − 2.* For n ≤ 2r − 2 use m_K ≤ n − |K| and m_{K′} ≤ n − |K′|. Otherwise c ≥ 2r − 2, and both m are at most r.

*First claim.* As j ≥ 0 and 1 ≥ 2s, (1) gives δ_K + δ_{K′} ≥ j + s(|I| + |O|) ≥ s(2j + r − 2 − j + |O|) = cs. If both rows were critical, the sum would be less than (m_K + m_{K′} − 2)s.

*Second claim.* Let K be critical and let K′ block a base w. Put f = f_{K′}(w) ≤ m_{K′} − 1 and t = δ_{K′}/f. By the definition of blocking t < x_e for e ∈ w and t < 1 − x_e for e ∉ w, for all e in A. As w has a point in A, t < 1 − s. By the first claim K′ is not critical, so tf ≥ (m_{K′} − 1)s ≥ fs and t ≥ s. At w the two sums in (1) count m = f_K(w) + f − j elements. For these the term at x is larger than t, for the others it is at least s. So

  δ_K ≥ j + tm + s(|I| + |O| − m) − tf = j(1 − t + s) + (t − s)f_K(w) + s(|I| + |O| − f).

Here 1 − t + s > 2s and f_K(w) ≥ 0. So δ_K ≥ s(2j + |I| + |O| − f) = s(c − f) ≥ s(m_K − 1), and K is not critical. Contradiction. ∎

## 4. The theorem

Let 𝒫 be the class of paving SBO matroids all of whose minors that are not wide are in [𝒦ˢ](multiweak_REPORT.md). It is closed under minors.

**Theorem 48 (PROVED).** Let M₁, M₂ be matroids on the same set with presentations in which all nodes are in 𝒦ˢ except at most two in total, on the same side or on different sides, which are in 𝒫 or duals of members of 𝒫. Then M₁, M₂ have WUC, hence affine ICP in every degree.

*Proof.* We use the induction of [Theorem 36](twopaving_REPORT.md#5-the-theorem). A dual node is moved to the other side. Members of 𝒫 of rank or corank at most two, disconnected ones and those that are not wide are in 𝒦ˢ. If x lies on a coordinate facet of an exceptional node, the node is replaced by a deletion or contraction, which is in 𝒫. If x lies on a row H, then y(H) = r − 1 on F, and the face of the node is a sum of two uniform matroids by (1), because then no other row can be violated. So the number of exceptional nodes never grows. It remains to find a good base when x is interior on each exceptional node and these are wide.

If no node has a critical row, every base with g = 1 is good. If exactly one has, let K be this row, unique by Lemma 47. The average of f_K over the bases with g = 1 in a representation of x is at most δ_K/s, so one of them has f_K ≤ δ_K/s and is good.

Let K on A and L on B be critical. Suppose no base is good. Let a ≥ 2 be least with δ_K < as, and b ≥ 2 least with δ_L < bs. A base with g = 1, f_K ≤ a − 1 and f_L ≤ b − 1 is good, so (1) of Lemma 46 holds. The averages of f_K and f_L over the bases with g = 1 are less than a and b, so (2) holds. Hence f_K + f_L ≥ a + b − 2 on all bases with g = 1. By Lemma 47 every base is blocked by K or by L, and a blocking row has height at least two. So f_K + f_L ≥ 2 on all bases. Averaging over a representation of x,

  (a + b)s > δ_K + δ_L ≥ (a + b − 2)s + 2(1 − s) = (a + b)s + 2 − 4s ≥ (a + b)s,

as s ≤ 1/2. Contradiction. ∎

**Corollary 49 (COMPUTER-ASSISTED, through Theorem E8).** The class 𝒫 contains every paving SBO matroid of corank at most three. It also contains every paving SBO matroid of corank four, of any rank, that has no minor Y₈ and whose minors of rank five on nine elements are in 𝒦ˢ.

*Proof.* A minor of rank r′ and corank c′ that is not wide has r′ + c′ ≥ 2r′ − 1, so r′ ≤ c′ + 1. For c′ ≤ 3 it has at most seven elements. For c′ = 4 it has at most eight, or rank five and nine elements. A connected SBO matroid on at most eight elements is in 𝒦ˢ by [Theorem E8](coning_REPORT.md) unless it is X₇, X₈, Y₈ or a dual of these. X₇ and X₈ have rank three and corank five. Their duals have rank five on eight elements and are wide. Disconnected paving matroids are gammoids. ∎

The dual of a paving matroid of corank four is a matroid of rank four in which every plane has at most four points. It may have lines of three points. So this goes beyond sparse paving matroids, which is Corollary 37.

## 5. Checks

**EXACT, abstract model.** `model.cpp` has one variable for each r-set of the points where v and u differ, on both nodes. It uses only that v and u are allowed and that an (r + 1)-set with two forbidden r-sets has only forbidden ones, which characterizes paving matroids. It decides by a complete search if all relaxed bases with f_K ≤ a − 1 and f_L ≤ b − 1 can be forbidden, for both side arrangements and all costs. It does not use the minimal pair.

| pure A, pure B, halves at most | patterns | possible |
|---|---|---|
| 2, 2, 2 | 444 | 0 |
| 2, 1, 3 | 904 | 0 |
| 1, 2, 3 | 1,376 | 0 |
| 3, 0, 3 | 262 | 0 |
| 0, 3, 2 | 132 | 0 |
| 0, 1, 4 | 556 | 0 |
| control 2, 2, 2 with a + b − 1 in place of a + b − 2 | 1,612 | 334 |

A first version had variables only for the traces of relaxed bases. It found covers, because (A) then loses information. The proof uses that forbidden traces lie in a common row.

**SAMPLING, real systems.** `real.cpp` tests Lemma 46 on common bases of random systems with overlapping and disjoint paving nodes. In 32,563 systems 97,197 hypotheses were met, 3,635 of them nontrivial, equality occurred 2,103 times, and there was no violation.

**SAMPLING, the theorem.** `sample.py` takes two wide paving nodes, at least one with a row of more than r points, among partition matroids. In exact integers it looked at 6,697 targets where both nodes have a critical row. No node had two critical rows, no other row blocked a base, and there was always a good base with g = 1. The largest s was 0.31.

**Controls.** M(K₄) with the opposite pairs fails IDP. It is paving with n = 6 = 2r and two lines with 3 + 3 > n − 2 points, so it is not wide, and it is not in 𝒦ˢ. So it is excluded as a node and as a minor of one, and the strong orderings in Lemma 33 exclude it as a partner. `sample.py` finds no good base for it. C10P is not a pair of matroids and has no nodes, so nothing here applies to it.

## 6. What remains for two paving nodes

A paving matroid that is not wide has n ≥ 2r − 1 and two large hyperplanes that nearly cover it, up to their common points. For one node, [Theorem 19](pavingnode_REPORT.md) shows that then the step with two bases works, except on at most nine points. For two sparse paving nodes [Theorem 45](bothband_REPORT.md) needs this only for minors of bounded size. **UPDATE:** [Theorem 51](mixedpaving_REPORT.md) combines them if one node is sparse paving and the other is wide. For two nodes that are neither, two things are missing:

1. In Lemmas 43 and 44 forbidden traces are never adjacent. For paving nodes (A) and (C) take this place. They bound the forbidden pairs at a given base, but not yet on cubes.
2. Without a bound on hyperplane sizes a critical row can have low threshold and s can be small at the same time as a second row is critical.
