# Two sparse paving nodes, both inside the band

## Summary

- **PROVED given a hypothesis on minors of bounded size, Theorem 45.** Two exceptional nodes, on the same side or on different sides, may be sparse paving SBO matroids of any rank and size, among Proposition 17 partners. The only hypothesis is that their minors of rank r′ on n′ **≤ 163** elements with |n′ − 2r′| ≤ 1 are Proposition 17 partners. Then WUC holds, hence affine ICP in every degree and labelling.
- **PROVED, Lemma 42.** The step with two bases works when both nodes block, as long as the two bases have no blocking row in common and two "deficits" add up to at most s.
- **PROVED, Lemmas 43 and 44.** Suppose neither a good base nor a pair as in Lemma 42 exists, and both nodes are in the band with large rank. Then any base is within 16 exchanges of any given base with g = 1, on A or on B.
- **OPEN.** The finitely many sizes n′ ≤ 163 as exceptional nodes, two sparse paving SBO nodes without hypothesis, more than two such nodes, other SBO nodes, and the general conjecture.

This removes the condition in all sizes from [Theorem 36](twopaving_REPORT.md) and from node B of [Theorem 41](band_REPORT.md). It is still a condition. The bound 163 is not optimized. As before, we do not show an explicit new member of rank at least four, so we cannot say how many pairs are new.

[Reproduction](../code/bothband/README.md). These are internal checks. No external review is claimed.

## 1. Setting

Notation is from [two sparse paving nodes](twopaving_REPORT.md), sections 1 to 4. *Bases* are the vertices of the smallest face F containing x, 0 < s ≤ 1/2 is the least positive number among all x_e and 1 − x_e, and g attains it. For a row K of A or B, f_K(y) = r − 1 − y(K) and δ_K = f_K(x). ρ is the smaller of rank and corank of a node. All heights f_K of bases are at most ρ − 1.

Let **G** be the set of bases with g = 1. A row K blocks w ∈ G if f_K(w) ≥ 2 and f_K(w)s > δ_K. Then δ_K < (ρ − 1)s, that is, K is critical. A member of G that is not blocked is good.

x is interior on A and B. In sections 1 to 4 both nodes satisfy |n − 2r| ≤ 1 and **ρ ≥ 82**. A node with n = 2r is called *even*, the others *odd*. For different rows of one node

  δ_K + δ_{K′} ≥ (2ρ − 4)s (even), ≥ (2ρ − 3)s (odd),  (1)

by inequality (1) of [Theorem 16](nodecube_REPORT.md#2-setting-for-theorem-16) and duality.

**Shallow and deep.** If a node has exactly one critical row K, let a ≥ 2 be least with δ_K < as. Call the node *shallow* if a ≤ ρ − 3 (even) or a ≤ ρ − 2 (odd). A node with a critical row that is not shallow is *deep*.

**(s) If a node is shallow, then s < 1/3.** Up to duality n ≥ 2r. The complement of K has ρ elements (even) or ρ + 1 (odd), each with x_e ≥ s, and x adds up to 1 + δ_K < 1 + as on it. So (ρ − a)s < 1 or (ρ + 1 − a)s < 1, and the factor is at least 3.

**What blocks on a deep node.** All rows have δ_K ≥ (ρ − 3)s, by (1) or by the definition.

- *Odd.* All δ_K ≥ (ρ − 2)s. So K blocks w only if f_K(w) = ρ − 1. For n = 2r + 1 this says w ∩ K = ∅. For n = 2r − 1 it says that w contains the complement of K. No trace w is blocked by two rows K and K′. For n = 2r + 1 it would lie outside K ∪ K′, which leaves at most r − 1 points, and the case n = 2r − 1 is dual.
- *Even.* At most one row H has δ_H < (ρ − 2)s. It blocks w only if |w ∩ H| ≤ 1. Any other row K blocks w only if w is the complement of K. Two different complements of rows are never adjacent, as |K ∪ K′| ≥ r + 2.

**Deficits.** For a critical row K of an odd node put ε_K = (ρ − 1)s − δ_K > 0. By (1) two rows of one node have ε_K + ε_{K′} ≤ s. So at most one row on each node is *large*, meaning ε_K > s/2.

## 2. Two bases blocked on both nodes

**Lemma 42 (PROVED).** Let every node that has a critical row be deep. Let v, w ∈ G have equal or adjacent traces on A, and also on B. Let S_v and S_w be the sets of rows that block v and w, both nonempty and disjoint. Suppose all these rows belong to odd nodes and

  max ε over S_v + max ε over S_w ≤ s.  (2)

Then the induction step can be made with v and w, for any number of Proposition 17 partners.

*Proof.* Write c_K = ρ − 1 for the node of K. A row K ∈ S_v has f_K(v) = c_K. As K does not block w, the traces on this node are adjacent and f_K(w) = c_K − 1. The same holds with v and w exchanged. Let D be the polygon

  α, β ≥ 0, α + β ≤ s, c_Kα + (c_K − 1)β ≤ δ_K (K ∈ S_v), (c_K − 1)α + c_Kβ ≤ δ_K (K ∈ S_w).

On the line α + β = t the rows of S_v say α ≤ c_K s − ε_K − (c_K − 1)t, and those of S_w bound β in the same way. For t = s they are α ≤ s − ε_K and β ≤ s − ε_K. With p the first maximum in (2), the point (s − p, p) is in D. So D meets every line α + β = t with 0 ≤ t ≤ s, and an endpoint of the intersection is given by the sum and **one** row K or an axis. The coefficients of K differ by one, so together with the sum they have determinant ±1.

All other rows R of A and B satisfy f_R(v)s ≤ δ_R and f_R(w)s ≤ δ_R: if the height is at least two because R does not block, and otherwise because δ_R ≥ (ρ − 3)s ≥ s. So they hold in all of D.

The rest is the proof of [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes). We go through the places where the polygon enters. The first row met on the ray from v has λ_v = δ_K/c_K for some K ∈ S_v, and λ_v < s. The rows of S_w hold up to there, since (c − 1)s ≤ cs − ε. If an earlier event occurs on one of the two rays, we use the step with one base. A partner facet with heights h_v > h_w, h_w ≤ 1, does not cut D, because h_w/h_v ≤ 1/2 ≤ (c_K − 1)/c_K and therefore

  h_vα + h_wβ ≤ (h_v/c_K)(c_Kα + (c_K − 1)β) ≤ h_vλ_v

for the row K with λ_v = δ_K/c_K. The case h_w > h_v is symmetric. Facets of equal height one bound the total. Facets with both heights at least two lead to a cell, with conditions α ≥ A, β ≥ B, α + β ≥ C, and the choice of a point is as before, with endpoints as just described. All equations used hold on the residual face. ∎

Call two bases as in Lemma 42 a **usable pair**. Condition (2) holds if all rows involved belong to one node, or if none of them is large. From now on:

> There is no good base and no usable pair, and every node with a critical row is deep.

## 3. Every base is close on one of the nodes

Let v ∈ G and let u be any base. Take the units from v to u ([Lemma 33](twopaving_REPORT.md#2-cutting-at-both-nodes)), without the part γ that carries g if g(u) = 0. We call these units and halves *available*. Exchanging available pure units and equally many available halves of both kinds in v gives a relaxed base with g = 1. If its traces are allowed on A and on B, it is in G, so it is blocked.

Let P and Q be the numbers of available pure A and pure B units.

**Lemma 43 (PROVED).**

1. Let p pure A units be available, with p = 5 if A is even and p = 4 if A is odd. Among the 2^p traces on A obtained from them there is one that is allowed and not blocked on A, or two adjacent allowed ones that are blocked by different rows of A, neither of them large.
2. So P ≤ 4 or Q ≤ 4.
3. If v is not blocked on B, then P ≤ 4.

*Proof.* 1. By [section 3 of Theorem 16](nodecube_REPORT.md#3-exchange-with-the-exceptional-node-omitted) the traces of a three-cube never alternate between allowed and forbidden, because A is SBO. An independent set of four corners in a three-cube is one of the two parity classes: a set with one, two or three corners of one parity leaves at most one, none and none of the other. So **at most three corners of each three-cube are forbidden**, since forbidden traces are not adjacent.

*A even.* If there is a row H as in section 1, let h be the number of points of the starting trace in H. We find a three-cube all of whose corners have at least two points in H. The units that take a point out of H number at most h. The units that bring in a point outside H also number at most h, because the complement of H has r points and r − h of them are in the trace. We exchange some units in advance and leave three free. A free unit costs one point only if it lowers |· ∩ H|.

- h ≥ 5: any three units.
- 2 ≤ h ≤ 4: at most h of the five units lower the number, so three units can be chosen of which at most h − 2 do.
- h = 1: if one unit lowers it, the other four raise it. Exchange one of these in advance and leave three free. If none lowers it, at most one unit takes a point from H to H and at most one goes from outside to outside. So at least three raise it. Exchange one of these in advance and leave three others free.
- h = 0: all five raise it. Exchange two in advance.

In this cube only complements of rows can be blocked. They are pairwise nonadjacent, so at most four corners are blocked, and at most three are forbidden. One corner is left.

*A odd.* The allowed traces blocked by one row are pairwise adjacent. (For n = 2r + 1 they are r-sets in a set with r + 1 elements, for n = 2r − 1 dually.) So in a cube one row blocks at most two corners, which then form an edge. Take a three-cube in the four-cube that contains no corner blocked by the large row. Suppose the claim fails. Then each allowed corner of the three-cube is blocked and has at most one allowed neighbour, because allowed neighbours are blocked by the same row. So it has at least two forbidden neighbours. With f forbidden corners, 3f ≥ 2(8 − f), so f ≥ 4. Contradiction.

2. Otherwise take the cubes from part 1 on both nodes. Pure A units do not change the trace on B and conversely, so traces from both cubes can be combined. Two unblocked traces give a good base. An unblocked trace on one node and a pair on the other give a usable pair. So do two pairs: combine the first members and the second members. No row is large, so (2) holds.

3. Combine the trace of v on B with the cube on A. ∎

**Lemma 44 (PROVED).** At most 11 available halves are of the first kind, or at most 11 of the second.

*Proof.* Suppose there are at least 12 of each. Denote them by i and j. For a fixed choice of all other halves, the bases obtained with different j are pairwise adjacent on both nodes. We call them a *line*. At most one member is forbidden on A and at most one on B.

**(a) Odd nodes.** *Fix i, or i₁, i₂ and j₁, and consider the line of the remaining j. For all choices of i (or of i₂) but at most one, each row of the odd node blocks at most two members.* Up to duality let n = 2r + 1. The traces of the line are T + c_j with |T| = r − 1, or T − a_j with |T| = r + 1, and they are blocked by K if they lie in the complement of K, which has r + 1 points. In the first case at most two c_j are possible. In the second, if T is not the complement of K, at most one a_j is possible, namely the only point of T in K. For different i the sets T differ, and they have r points in common. Two complements of rows have at most r − 1 points in common, as |K ∪ K′| ≥ r + 2. So T is the complement of a row for at most one i.

**(b) Even nodes.** Let H be the row of section 1, if it exists, and h the number of points of v in H. If h ≤ 3, call a half *clean* for this node if it does not take a point out of H and does not bring in a point outside H. As in Lemma 43, at most h ≤ 3 halves of each kind are not clean. If h ≥ 4 or H does not exist, all halves are clean. *If two i and two j, all clean, are exchanged, the trace has at least two points in H.* For h ≤ 3 it has h + 2, for h ≥ 4 at least h − 2. So H does not block it. In a line of such bases at most one is blocked on this node, being the complement of a row, and at most one is forbidden.

*Both nodes even.* At least 6 halves of each kind are clean for both nodes. Fix two clean i and one clean j, and vary the second clean j. The line has at least 5 members, and at most 4 are forbidden or blocked. One is good. Contradiction.

*One node even, say A.* At least 9 halves of each kind are clean for A. Fix a clean i₁ and j₁, and choose a clean i₂ which is not the exception in (a) for B. The line has at least 8 members. At most 2 are forbidden or blocked on A and at most one is forbidden on B. The other 5 or more are blocked on B only. Each row blocks at most two of them, so two are blocked by different rows of B. They are a usable pair. Contradiction.

*Both nodes odd.* There is an i which is not an exception in (a), for either node. The line has at least 12 members, and at least 10 are bases in G, blocked by a row of A, of B, or by one of each. At most two are blocked by the large row of A and at most two by that of B. So at least 6 are blocked by rows that are not large. Any two of these have a common row, otherwise they are a usable pair. Take three of them. A row blocks at most two members, so the three common rows of the three pairs are different. Each of the three bases is blocked by two of these rows, one from A and one from B. So among three rows any two are on different nodes. Contradiction. ∎

**Consequence.** Write d_A(v, u) and d_B(v, u) for the number of exchanges between the traces. If there are at most 11 available halves of one kind, joint units and γ together give at most 12 exchanges on a node. So for v ∈ G and every base u:

> **(3)** d_A(v, u) ≤ 16 or d_B(v, u) ≤ 16. If v is not blocked on B, then d_A(v, u) ≤ 16. If v is not blocked on A, then d_B(v, u) ≤ 16.

## 4. The averages

Fix v ∈ G, which exists as g(x) = s > 0, and a representation of x by bases.

**v is blocked on both nodes.** Suppose v is blocked by K on A but not on B. Put M = f_K(v). Then δ_K < Ms and M ≥ ρ − 2, by section 1. By (3) all bases u have f_K(u) ≥ M − 16. So M − 16 ≤ δ_K < M/2 and M < 32. Contradiction. The other case is symmetric.

So let K and L block v on A and B, and put M = f_K(v), N = f_L(v). Then

  δ_K < Ms, δ_L < Ns, M, N ≥ 80.  (4)

**All w ∈ G are within 32 exchanges of v on both nodes.** Suppose d_B(v, w) > 32. By (3) d_A(v, w) ≤ 16. Let u be any base. If d_A(v, u) > 16, then d_B(v, u) ≤ 16, so d_B(w, u) > 16, so d_A(w, u) ≤ 16 by (3) for w. In any case d_A(v, u) ≤ 32. So M − 32 ≤ δ_K < M/2 and M < 64. Contradiction. The other case is symmetric.

**Conclusion.** Bases with g = 1 have weight s, and f_K ≥ M − 32 and f_L ≥ N − 32. Each base with g = 0 has f_K ≥ M − 16 or f_L ≥ N − 16, and the other height is at least 0. With m = min(M, N) ≥ 80,

  2s > δ_K/M + δ_L/N ≥ 2s(1 − 32/m) + (1 − s)(1 − 16/m).

So (1 − s)(m − 16) < 64s. As s ≤ 1/2, this gives m − 16 < 64 and m < 80. Contradiction. ∎

**Result.** *If both nodes are in the band with ρ ≥ 82 and every node with a critical row is deep, there is a good base or a usable pair.* (If no node has a critical row, every member of G is good.)

## 5. The theorem

Let 𝒢 be the class of partner nodes of [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes).

**Theorem 45 (PROVED).** Let M₁, M₂ be matroids on the same set with presentations in which all nodes are in 𝒢 except at most two, on the same side or on different sides. Let these be sparse paving SBO matroids all of whose minors of rank r′ on n′ ≤ 163 elements with |n′ − 2r′| ≤ 1 are in 𝒢. Then M₁, M₂ have WUC, hence affine ICP in every degree. The same holds with duals.

*Proof.* We use the induction of Theorem 41: on the multiset of levels of the partner nodes, then on the total size of the exceptional nodes, then on dim F. The hypothesis passes to minors and duals. As there, we may assume that x is interior on both exceptional nodes A and B and that neither is in 𝒢. We need a good base or one of the steps with two bases.

*Both outside the band.* [Section 5 of the first report](twopaving_REPORT.md#5-the-theorem) gives a good base.

*One node A in the band.* It has more than 163 elements. This is the corresponding case of [Theorem 41](band_REPORT.md#6-the-theorem). There the hypothesis on B was used only for the induction, to exclude that both nodes are in the band.

*Both in the band.* Both have at least 164 elements, so ρ ≥ 82. If every node with a critical row is deep, use section 4. Otherwise let B be shallow with row L and threshold b. By (s) **s < 1/3**. No other row of B blocks a member of G, since only critical rows do.

- *A has no critical row.* Some member of G has f_L ≤ δ_L/s < b, and it is good.
- *A has exactly one critical row K, with threshold a.* Suppose no base is good. By [Proposition 38](twopaving_REPORT.md#5-the-theorem) and s < 1/3 we have a = b = 2, and a noncritical row of A or B blocks a base. By inequality (b) in section 4 of that report the critical row of this node has slack at least s(n − 4 − (ρ − 1)). This is (ρ − 3)s for even and at least (ρ − 2)s for odd nodes. So its threshold is at least ρ − 2 > 2. Contradiction.
- *A has at least two critical rows.* Use [sections 3 to 5 of the previous report](band_REPORT.md#3-the-rows-of-a). From B they use only that L is the one critical row, that other rows of B have slack at least (ρ_B − 1)s, and s < 1/3. The condition on the rank of A holds. For n = 2r − 1 at A complement the whole system first. This keeps heights, slacks and thresholds on B. ∎

**On inequality (b).** It is stated for n ≥ 2ρ + 2, but its proof up to δ_K ≥ s(n − 4 − f) does not use this. It needs a critical row K, a noncritical row K′ that blocks a base with height f, and f ≤ ρ − 1. The same remark is used in Proposition 38. Heights and slacks do not change under complementation, so it also holds for n = 2r − 1.

## 6. Checks

Every step has a proof by hand. The programs test the finite claims.

| claim | `finite.py`, complete search by DPLL | `points.cpp`, enumeration |
|---|---|---|
| Lemma 43, even, five units | 262 patterns, none possible | 135,549 sets of forbidden corners, none possible |
| Lemma 43, odd, four units | none possible | 597 sets, none possible |
| the same with four and three units | possible | possible |
| Lemma 44, both odd: at most six members of a line are blocked without a usable pair | maximum 6 | – |
| Lemma 44 (a) and (b) | – | all rows for r = 4, 5, 6 and r = 5, 6, 7 |
| last inequality of section 4 | – | holds from m = 80, fails for 79 |

The two programs share no code. So five and four units are the right numbers in Lemma 43 as far as these facts go. **EXACT random test:** in 20,000 instances of Lemma 42 in rational arithmetic the polygon has a point of total s, and no partner facet with a height at most one cuts it.

**Not tested.** Theorem 45 on actual pairs of matroids. New cases have at least 164 elements at each node, which is out of reach for sampling.

**Controls.** M(K₄) with the opposite pairs fails IDP. M(K₄) has n′ = 2r′ = 6, is not SBO and not in 𝒢, so it is excluded as a node and as a minor of one, and the strong orderings used in Lemma 33 exclude it as a partner. SBO of the exceptional nodes enters through the three-cube. C10P is not a pair of matroids and has no nodes, so nothing here applies to it.

## 7. What remains for two sparse paving nodes

The hypothesis is about **finitely many matroids**: members of 𝒢 or not, on at most 163 elements. In principle this is a finite problem, but far from one that can be enumerated. Two ways to go on:

1. Lower the bound. The numbers 16 and 32 are crude, and the case distinction of the previous report already works from 17 elements. This cannot reach the smallest cases, such as two copies of Y₈, which needed [Theorem 11](y8pair_REPORT.md) and its successors.
2. For the general conjecture the more important point is which facts about sparse paving matroids were used: forbidden traces are never adjacent, a blocking row nearly determines the trace, and A is SBO on three-cubes. The first holds for [paving matroids](pavingnode_REPORT.md) in the weaker form that adjacent forbidden traces violate the same row.
