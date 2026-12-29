# One sparse paving node inside the band, next to one outside

## Summary

- **PROVED, Lemma 39.** Let L be a row of a sparse paving node B with threshold b ≥ 2, and A a second sparse paving node. If some base has g = 1 and f_L ≤ b − 1, every base with g = 0 and f_L ≤ b − 2 is within **two exchanges on A** of such a base.
- **PROVED, Lemma 40.** If a base that is blocked on A has room at B, then all bases are close to it on A: at most three exchanges for g = 1 and four for g = 0, with a variant when one row of A has slack below (r − 2)s.
- **PROVED given a hypothesis on minors of bounded size at A, Theorem 41.** Two exceptional nodes, on the same side or on different sides, may be sparse paving SBO matroids A and B of any rank and size, among Proposition 17 partners, if
  - the minors of **A** with |n′ − 2r′| ≤ 1 on **at most 16 elements** are Proposition 17 partners, and
  - all minors of **B** with |n′ − 2r′| ≤ 1 are Proposition 17 partners.

  Then WUC holds, hence affine ICP in every degree and labelling. A itself, and its larger minors, may lie inside the band. (Minors on 15 elements need no hypothesis.)
- **OPEN.** Both nodes inside the band at the same time. The small sizes at A, that is n = 2r with r from 4 to 8 and n = 2r + 1 with r from 4 to 6, up to duality, next to such a node B. The statement for two arbitrary sparse paving SBO nodes, and the general conjecture.

In [Theorem 36](twopaving_REPORT.md) **both** nodes needed the hypothesis for all sizes. Here A needs it only up to a fixed size. As there, we do not show an explicit new member of rank at least four.

[Reproduction](../code/band/README.md). These are internal checks. No external review is claimed.

## 1. Setting

Notation is from [two sparse paving nodes](twopaving_REPORT.md), sections 1 to 4. In particular *bases* are the vertices of the smallest face F containing x, s is the least positive number among all x_e and 1 − x_e, attained by g, and f_K(y) = r − 1 − y(K), δ_K = f_K(x). Units, joint units (i, j) and forbidden traces are as in Lemma 33. x is interior on A and B.

B has |n′ − 2r′| ≥ 2 and a critical row L, unique by section 4 of that report. Let b be the least integer with b ≥ 2 and δ_L < bs. No other row of B blocks any base. So a base with g = 1 and f_L ≤ b − 1 is not blocked on B.

**(s) s < 1/3.** Let ρ′ be the smaller of rank and corank of B. If the corank is larger, the complement of L has at least ρ′ + 2 elements, each with x_e ≥ s, and x adds up to 1 + δ_L < 1 + (ρ′ − 1)s on it. So 3s < 1. In the other case use 1 − x_e on L, which has at least ρ′ + 2 elements and also adds up to 1 + δ_L.

A has rank r and n = 2r or 2r + 1 elements. If n = 2r − 1, complement the whole system. This keeps all heights and slacks. A row K of A is critical if δ_K < (r − 1)s. We use inequality (1) of [Theorem 16](nodecube_REPORT.md#2-setting-for-theorem-16): for different rows

  δ_K + δ_{K′} ≥ (n − 4)s + j(1 − 2s), j = r − 2 − |K ∩ K′| ≥ 0.

Let **W** be the set of bases with g = 1 and f_L ≤ b − 1. It is not empty, because the average of f_L over the bases with g = 1 in a representation of x is at most δ_L/s < b. A member of W that is not blocked on A is good. So from now on:

> No base with g = 1 is good. Then every member of W is blocked by a critical row of A.

## 2. Close to a base in W

**Lemma 39 (PROVED).** Let b ≥ 2, let L be a row of B, and suppose some base t has g(t) = 1 and f_L(t) ≤ b − 1. Let u₀ be a base with g(u₀) = 0 and f_L(u₀) ≤ b − 2. Then some base w with g(w) = 1 and f_L(w) ≤ b − 1 has a trace on A that differs from that of u₀ by at most two exchanges.

*Proof.* If t does, take w = t. So let the traces of t and u₀ differ by at least three exchanges on A. Take the units from u₀ to t, and always exchange the part γ that carries g. One unit raises f_L by at most one. We follow the proof of Lemma 35.

*γ invisible.* The result has the traces of u₀.

*γ pure A.* Let z = u₀ + γ. It is B-ok and f_L(z) ≤ b − 2. If z is A-ok, take w = z. Otherwise at least two further units touch A. If p is a pure one, z + p is A-ok. If not, there are two joint ones, and z + (i, j), z + (i, j′) are A-ok and adjacent on B, so one is B-ok. Both have f_L ≤ b − 1.

*γ pure B.* Let z = u₀ + γ. It has the trace of u₀ on A. If it is B-ok, take w = z. Otherwise call a remaining unit cheap if l ≤ 0 or f_L(z) ≤ b − 2. If f_L(z) = b − 1, the remaining l add up to at most 0, as f_L(t) ≤ b − 1. As t is B-ok, a cheap unit touching B remains. If it is pure B, add it. If it is a joint unit e and a second joint unit remains, z + e and z + a suitable swap (S) are B-ok with f_L ≤ b − 1 and adjacent on A, so one of them is A-ok. If e is the only joint unit, at least two pure A units p remain, and z + e or z + e + p is A-ok and B-ok.

*γ a half*, say i. For the k halves j of the other kind the relaxed bases z_j = u₀ + (i, j) are pairwise adjacent on both nodes, with f_L ≤ b − 1. At most one is not A-ok and at most one is not B-ok. If one is both, we are done. Otherwise k ≤ 2. If k = 2, one of them is B-ok, and a pure A unit p exists because joint units give only two exchanges. Take z_j + p. If k = 1, at least two pure A units and otherwise only pure B units remain. If z_j is not B-ok, add a pure B unit q with f_L ≤ b − 1, which exists because f_L(t) ≤ b − 1. Then add p if the trace on A is still forbidden.

In all cases γ and at most one more unit touching A were exchanged, or two units besides a pure B unit γ. ∎

## 3. The rows of A

Assume that A has at least two critical rows. By (s) and the inequality above:

**(O) n = 2r + 1.** Two critical rows have j(1 − 2s) < s, so j = 0. Each critical row has δ_K > (r − 2)s. So K blocks a base w with g = 1 only if w ∩ K = ∅. This holds for at most one critical row K, since |K ∪ K′| = r + 2 leaves only r − 1 points. If K and K′ block w and w′ in W, then |w ∩ K′| ≤ 2 and |w′ ∩ K| ≤ 2, as |K∖K′| = 2.

**(E) n = 2r.** Two critical rows have j(1 − 2s) < 2s, so j ≤ 1. At most one row H has δ_H < (r − 2)s. It then has δ_H > (r − 3)s and j(H, K) = 0 for all other critical K. H blocks w with g = 1 only if |w ∩ H| ≤ 1. Every other row K blocks w with g = 1 only if w is the complement of K in A. Two adjacent traces are never both complements of rows.

**Two bases at once.** In case (O) let v, w ∈ W be blocked by different rows K, K′ with |w ∩ K| = 1 or |v ∩ K′| = 1. Then the induction step can be made with v and w. By symmetry let |w ∩ K| = 1. Put c = r − 1, so f_K(v) = f_{K′}(w) = c, f_K(w) = c − 1 and f_{K′}(v) ≤ c − 1. This is the situation of [section 3 of the paving report](pavingnode_REPORT.md#3-a-unit-change-in-just-one-of-the-two-rows-suffices), with the polygon

  α, β ≥ 0, α + β ≤ s, cα + (c − 1)β ≤ δ_K, (c − 1)α + cβ ≤ δ_{K′}.

It contains (s − p, p) with p = (r − 1)s − δ_K, because δ_K + δ_{K′} ≥ (2r − 3)s. That section finds a point of the polygon with integral recovery, for any number of Proposition 17 partners. We only have to see that the other rows of A and the rows of B cause no new case. Other rows of A do not block v or w, and have slack above (r − 2)s, or at least (r − 1)s if they are not critical. So they hold in the whole polygon. A row of B other than L has slack at least (ρ′ − 1)s and holds too. If b ≥ 3, then δ_L ≥ (b − 1)s, and L holds. If b = 2, L has heights at most one at v and w. It is then treated like a partner facet with such heights: two heights one give a cap on α + β with an integral sum equation, and heights one and zero are covered by the single-ray step. The cell test is only needed for facets with both heights at least two.

So in case (O) we also assume:

> **(R)** If v, w ∈ W are blocked by different rows K, K′, then |w ∩ K| ≠ 1.

As w ∩ K is not empty by (O), and |K∖K′| = 2, we get |w ∩ K| = 2. So for every critical K₁ that blocks a member of W, each member of W meets K₁ in 0 or 2 points.

## 4. A base in W with room at B

**Lemma 40 (PROVED).** Let v ∈ W with f_L(v) ≤ b − 2, blocked by K₁.

1. In case (O), and in case (E) if no row H exists: every base u with g(u) = 1 differs from v by at most three exchanges on A, and every base with g(u) = 0 by at most four.
2. In case (E) with a row H, suppose v ∩ H ≠ ∅ or f_L(v) ≤ b − 3. Then every base u with g(u) = 1 has |u ∩ H| ≤ 4, and every base with g(u) = 0 has |u ∩ H| ≤ 5.

*Proof.* Take the units from v to u without the part γ that carries g, if g(u) = 0. We call these available. Let I and J be the available halves that remove and add a point on A. If γ is a half, one of these sets is smaller by one. We exchange pure A units and **at most one** joint unit. Then f_L ≤ b − 1. So if the result is A-ok and B-ok, it is a base in W. Pure A units do not change the trace on B, so they keep it B-ok.

*Part 1, case (E).* Here v = A∖K₁, and every unit touching A brings in a point of K₁. After a single exchange the trace is not a complement of a row, as such complements are at distance at least two. So after a single unit the trace is forbidden on A or on B. In particular all v + p with p pure A are forbidden on A.

- *At most two pure A units are available.* With three, the traces after two of them are adjacent to forbidden ones, so they are A-ok, in W, and complements of rows. A is SBO, so the traces of a three-cube do not alternate between bases and nonbases ([section 3 of Theorem 16](nodecube_REPORT.md#3-exchange-with-the-exceptional-node-omitted)). As all three single exchanges are forbidden and the start is not, the triple exchange is not forbidden. So it is in W and a complement of a row, adjacent to another one. Contradiction.
- *If I and J are not empty, |I| ≤ 2 and |J| ≤ 2.* For fixed j the v + (i, j) are pairwise adjacent on A and on B. All are forbidden on one of them. So there are at most two. The same holds for fixed i.
- *If two pure A units p, p′ are available, then |I| ≤ 1 or |J| = 0, and |J| ≤ 1 or |I| = 0.* Suppose v + (i, j) is B-ok, so not A-ok. As in the first item, with (i, j) as third unit, exchanging p, p′ and (i, j) gives an A-ok trace. It is B-ok, so in W, and adjacent to v + p + p′, which is in W too. Both are complements of rows, a contradiction. So all v + (i, j) are forbidden on B, and those with a common half are adjacent.

The number of available joint exchanges is at most min(|I|, |J|), apart from one half that is left for γ. So at most three available units touch A, and γ adds at most one exchange.

*Part 1, case (O).* Here v = A∖K₁∖{z} for a point z. At most one available unit or half brings in z. All others that touch A bring in a point of K₁. By (R) no member of W meets K₁ in exactly one point, and by (O) none in three or more. So exchanging one unit that brings in a point of K₁ gives a trace forbidden on A or on B.

- *Pure A units.* If p brings in z and p′ a point of K₁, then v + p′ is forbidden on A and v + p + p′ is A-ok, in W, and meets K₁ once. Contradiction. Three that bring in points of K₁ give, by the three-cube as before, a member of W that meets K₁ in three points. Contradiction. So at most two pure A units are available, and if there are two, both bring in points of K₁.
- *Joint units.* Let J₁ be the halves in J that bring in points of K₁. If J₁ and I are not empty, |I| ≤ 2, by the adjacent v + (i, j) with fixed j ∈ J₁. If J₁ is empty, |J| ≤ 1.
- *Two pure A units p, p′ and j ∈ J₁.* If v + (i, j) is B-ok, the three-cube gives a member of W that meets K₁ in three points. So all v + (i, j) are forbidden on B, and |I| ≤ 1.

So again at most three available units touch A.

*Part 2.* All members of W meet H in at most two points: those blocked by H in at most one, and a complement of another row K in |H∖K| = 2 points. We may assume that |v ∩ H| is 1 or 2, or that v ∩ H = ∅, f_L(v) ≤ b − 3 and no exchange of one available unit, for any u, gives a base. Indeed if v ∩ H = ∅, then v is the complement of H, every unit touching A brings in one point of H, and a base obtained by one unit has g = 1, f_L ≤ b − 2 and one point in H, so it can replace v.

First let h = |v ∩ H| ∈ {1, 2}. Let P be the set of available pure A units that raise |· ∩ H|, I₀ the available i that do not remove a point of H, and J₁ the available j that bring in a point of H. Only these can raise the intersection. If I₀ is empty, the joint units do not raise it, except by one when γ is a half.

- *|P| ≤ 3 − h.* Otherwise 3 − h of them give three points in H, and one more gives an adjacent trace with four. One of the two is A-ok, so in W. Contradiction.
- *|P| = 3 − h.* Exchanging all of P gives three points of H, so this trace is forbidden on A. Adding (i, j) with i ∈ I₀, j ∈ J₁ gives an A-ok trace with four points. So it is forbidden on B for all such pairs. Those with fixed i are adjacent, so |J₁| ≤ 1. In total at most 3 + 1 points.
- *|P| = 2 − h.* Now exchanging P and (i, j) gives three points. So each result is forbidden on A or B, and |J₁| ≤ 2. In total at most 2 + 2.
- *|P| = 0, h = 1.* The v + (i, j) have two points in H. Each is forbidden on A or on B or is the complement of a row. For fixed i each of the three happens at most once, so |J₁| ≤ 3. In total at most 1 + 3.

γ adds at most one point.

Now let v ∩ H = ∅ with the assumptions above. After one unit the trace is forbidden on A or B. As in part 1, |I|, |J| ≤ 2 if both are not empty. There are at most two pure A units: three would give an A-ok triple exchange by the three-cube, with three points of H. So at most 2 + 2 points, and γ adds at most one. ∎

**Consequence.** Let v be as in Lemma 40.

*Part 1.* K₁ ⊆ A∖v, so averaging the number of exchanges over a representation of x gives

  4 − s ≥ x(A∖v) ≥ x(K₁) = r − 1 − δ_{K₁} > (r − 1)(1 − s).

For r ≥ 7 this is false, as 6(1 − s) ≥ 4 − s for s ≤ 2/5.

*Part 2.* 5 − s ≥ x(H) = r − 1 − δ_H > r − 1 − (r − 2)s = (r − 2)(1 − s) + 1. For r ≥ 8 this is false, as 6(1 − s) ≥ 4 − s.

So for r ≥ 8, or r = 7 in part 1, no such v exists.

## 5. No base in W has room at B

It remains that every w ∈ W has f_L(w) ≥ b − 1, or, in case (E) with a row H, that w is the complement of H and f_L(w) = b − 2. Choose a row K₀ of A and numbers a′, c with δ_{K₀} < cs and f_{K₀}(w) ≥ a′ for all w ∈ W:

| case | K₀ | c | a′ |
|---|---|---|---|
| (O) | a row that blocks a member of W | r − 1 | r − 3 |
| (E) with H | H | r − 2 | r − 3 |
| (E) without H, j = 0 for all critical pairs | any critical row | r − 1 | r − 3 |
| (E) without H, otherwise | any critical row | r − 1 | r − 4 |

Here a′ comes from |w ∩ K₀| ≤ 2, and ≤ 2 + j ≤ 3 in the last row. Write f₀ = f_{K₀}, and e(w) = f_L(w) − (b − 1) for bases with g = 1.

**f₀(w) ≥ a′ − 2e(w) for all bases w with g(w) = 1.** For w ∈ W with e(w) = 0 this is the choice of a′. If e(w) = −1, w is the complement of H and f₀(w) = r − 1 = a′ + 2. Let e(w) ≥ 1. If all bases with g = 1 have f₀ ≥ a′, there is nothing to show. Otherwise [Lemma 34](twopaving_REPORT.md#3-the-two-heights-add-up) applies to K₀ and L with thresholds a′ and b, because a base with g = 1 and f_L ≤ b − 1 is in W. So f₀(w) ≥ a′ + b − 2 − f_L(w) = a′ − 1 − e(w) ≥ a′ − 2e(w).

**Bases with g = 0.** If f_L(u₀) ≤ b − 2, Lemma 39 gives w ∈ W within two exchanges on A. So f₀(u₀) ≥ a′ − 2.

**Averaging.** Take a representation of x. Let E be the sum of e(w) over the bases with g = 1, with their weights, and X, Y the sums of f_L and f₀ over the bases with g = 0. Then (b − 1)s + E + X = δ_L < bs, so **E + X < s**. As e ≥ −1 only in case (E) with H and e ≥ 0 otherwise, 0 ≤ X < 2s in that case and 0 ≤ X < s otherwise. Further

  Y = δ_{K₀} − Σ_{g=1} f₀ < cs − a′s + 2E < (c − a′ + 2)s − 2X.

The bases with g = 0 have weight 1 − s, and those among them with f_L ≥ b − 1 ≥ 1 have weight at most X. So Y ≥ (a′ − 2)(1 − s − X). Together

  G(X) := (a′ − 2)(1 − s − X) + 2X − (c − a′ + 2)s < 0.

G is linear in X. We check it at the ends, with 1 − s > 2s and 1 − 2s > s.

- At X = 0: G > (2(a′ − 2) − (c − a′ + 2))s, which is at least 0 if 3a′ ≥ c + 6.
- At X = s: G > ((a′ − 2) − (c − a′))s, which is at least 0 if 2a′ ≥ c + 2.
- At X = 2s, with H, where c − a′ = 1: G = (a′ − 2)(1 − 3s) + s > 0.

Both conditions hold for a′ = r − 3 and c ≤ r − 1 if r ≥ 7, and for a′ = r − 4, c = r − 1 if r ≥ 9. So G ≥ 0 on the whole range, a contradiction. ∎

**Result of sections 3 to 5.** *If A has at least two critical rows, B has a critical row, and r ≥ 7 for n = 2r + 1 or r ≥ 9 for n = 2r, then some base with g = 1 is good, or two bases satisfy the condition for the step with two bases.*

## 6. The theorem

Let 𝒢 be the class of partner nodes of [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). It contains all gammoid-covered matroids, P7 and P7*, and is contained in 𝒦ˢ.

**Theorem 41 (PROVED).** Let M₁, M₂ be matroids on the same set with presentations in which all nodes are in 𝒢 except at most two, on the same side or on different sides. Let these be sparse paving SBO matroids A and B such that

- every minor of A of rank r′ on n′ ≤ 16 elements with |n′ − 2r′| ≤ 1 is in 𝒢, and
- every minor of B of rank r′ on n′ elements with |n′ − 2r′| ≤ 1 is in 𝒢.

Then M₁, M₂ have WUC, hence affine ICP in every degree. The same holds with duals.

*Proof.* We use the induction of Proposition 17: on the multiset of levels of the partner nodes, then on the total size of the exceptional nodes, then on dim F. Both hypotheses pass to minors. If x is on a facet of A or B, this node is replaced by a smaller sparse paving node or by uniform matroids. If A or B gets into 𝒢 or x is a vertex on it, at most one exceptional node is left. Then use Proposition 17, which allows one sparse paving SBO node of any size. So let x be interior on A and B, neither in 𝒢. Then B has |n′ − 2r′| ≥ 2.

*A outside the band.* Section 5 of the previous report gives a good base. That argument only uses that both nodes are outside the band.

*A in the band.* Up to duality n ≤ 2r + 1, and as A is not in 𝒢, n ≥ 17. So r ≥ 9 for n = 2r and r ≥ 8 for n = 2r + 1. (The argument also works for n = 15, r = 7.)

If B has no critical row, all its rows have slack at least (ρ′ − 1)s and hold whenever weight at most s is removed from bases with g = 1. So sections 4 and 5 of [Theorem 16](nodecube_REPORT.md), which only use SBO for the nodes other than A, give a good base or two adjacent traces for the step with two bases. The rest is Proposition 17.

If B has a critical row L and A has none, a base with g = 1 and f_L ≤ δ_L/s exists and is good. If A has exactly one, [Proposition 38](twopaving_REPORT.md#5-the-theorem) applies. If no base were good, a noncritical row would block a base on A. Then inequality (b) there, with f ≤ r − 1, gives δ_K ≥ s(n − 4 − f) ≥ (r − 3)s for the critical row K of A. So its threshold is at least r − 2 ≥ 3, and Proposition 38 gives s > 1/3, against (s).

If A has at least two critical rows, use the result above.

A good base or the step with two bases makes the induction work: partner nodes are treated as in Proposition 17, and the first event on a ray from a good base has height one on A and B as well. ∎

## 7. Checks

**EXACT, abstract model.** `bound.py beta` takes the facts used in Lemma 40 (forbidden traces are not adjacent, traces of a three-cube do not alternate, complements of rows are not adjacent, the allowed intersections) and decides by a complete search whether a given number of available units is possible. All bounds in the proof are confirmed, 17 patterns closed and 8 open as expected. The bound for case (O) is even slightly better than stated when a half brings in z.

**EXACT.** `bound.py near` confirms Lemma 39 for all costs with at most 3 pure A units, 2 pure B units and 2 pairs of halves, and with 3 pairs and at most 2 pure units. These are 3,185 patterns without exception. `bound.py numbers` checks the final inequalities of sections 4 and 5 in rational arithmetic for r ≤ 60 on a grid of s, and finds that each of them fails for some s < 1/3 just below the stated ranks.

**SAMPLING, real systems.** `near.cpp`, which shares no code with `bound.py`, tests Lemma 39 on common bases of random systems with overlapping and disjoint nodes. In 14,972 systems 731,297 bases satisfied the hypothesis. The distance was never above two, and two was needed 18,357 times.

**Not tested.** Theorem 41 starts at rank eight and seventeen elements for A, next to at least eight elements for B. We did not sample such systems. For the small sizes that remain open we looked at 45 targets with two critical rows at A and found a good base each time. This is too little to suggest anything.

**Controls.** M(K₄) with the opposite pairs fails IDP. It has n = 2r = 6, is not SBO, and is not in 𝒢, so the first hypothesis excludes it as A, as a minor of A and as B, and the strong orderings exclude it as a partner. The three-cube fact is where SBO of A enters. C10P is not a pair of matroids and has no nodes, so nothing here applies to it.

## 8. What remains

1. The small sizes at A listed in the summary. Lemmas 39 and 40 hold there, only the averages do not suffice. For r = 4 and n = 8 the node is Y₈, and with a rank-three node of three-point lines this is [Theorem 11](y8pair_REPORT.md).
2. **Both nodes in the band.** **UPDATE:** [Theorem 45](bothband_REPORT.md) settles this when both nodes have more than 163 elements, and needs a hypothesis only for band minors up to that size, also at B. Then s can be close to 1/2, a critical pair can have large j, and a base with room at B is no longer described by one row L. Lemma 39 does not need |n − 2r| ≥ 2 and can be used for a single row there.
