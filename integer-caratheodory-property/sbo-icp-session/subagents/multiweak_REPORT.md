# Several weak nodes: a certificate, its limits, and a proof for two nodes

## Summary

[Theorem W](weak_REPORT.md) settles pairs in which at most one node is outside 𝒦. This report studies any number of rank-three nodes, for example sums of many copies of X₈ or AG(2,3) against a gammoid. It settles **two** weak nodes whose long lines have three points, on the same side or on different sides. It does not settle three or more. For those it reduces the question to one statement about common bases, shows that the obvious way to prove it fails, and gives a sharper form that passed every test.

- **PROVED up to a finite check on seven points, Theorem 7.** Let M₁, M₂ be built from gammoids, P7, P7* and other nodes of the class 𝒦ˢ, and in total at most two nodes such as X₇, X₈, AG(2,3) or the Pappus matroid, or any other SBO matroid of rank three whose long lines have three points. Then they have WUC and affine ICP in every degree, in any rank and labelling.
- **PROVED, Theorem 6.** The reason, for any number of nodes: if no good base exists, the slacks of the critical lines in a minimal obstruction add up to at least min(4s, 1 + s). The proof uses strong orderings on both sides. The constant 4 is attained (**EXACT**).
- **PROVED, Proposition 1.** Pairs with any number of rank-three nodes on both sides have WUC if at every interior target some common base on the side of the smallest coordinate meets every critical line of every node.
- **PROVED, Proposition 2.** Such a base exists if the slacks of the critical lines add up to less than 2s, where s is the smallest coordinate.
- **PROVED, Proposition 3.** Such a base exists if a certain linear certificate (J, X, c) does not. The certificate adds slacks over the nodes in J, so the bound does not weaken as the number of nodes grows.
- **PROVED, Proposition 4 (negative).** The simpler lemma with one forbidden line per node is false, already for two nodes. Random searches over about 287,000 systems had found no exception.
- **EXACT.** With one, two and three nodes there are systems with no good base where the largest slack divided by s can be made as small as 3, 5/2 and 7/3. The argument needs this ratio to be at least 2. So the margin shrinks with the number of nodes, and no bound above 7/3 can hold in general.
- **CONJECTURE J.** If there is no good base, the certificate exists. **SAMPLING:** no exception in about 20.9 million systems without a good base, with one to four nodes.
- **UPDATE.** [Y₈ and three weak nodes](y8pair_REPORT.md) settles three such nodes, and one of them together with Y₈.
- **OPEN.** Four or more weak nodes. Two weak nodes with longer lines on different sides. Conjecture J. The general SBO conjecture.

[Reproduction](../code/multiweak/README.md). These are internal checks. No external review is claimed.

## 1. Reduction

Notation is from [weak nodes](weak_REPORT.md), sections 2 and 3. Call a simple rank-three matroid N without M(K₄) restriction *weak* if it has at least eight points and any two long lines leave at least two points outside. By step 1 and step 0 of Theorem T3 all other simple rank-three matroids without M(K₄) are in 𝒦.

Let N₁, N₂ be direct sums on the same set whose nodes are weak or in 𝒦. Let x be in both base polytopes, and let F(x) be the smallest face of B(N₁) ∩ B(N₂) containing x. Let s be the least positive number among all x_h and 1 − x_h, and let g be the functional y_h or 1 − y_h with g(x) = s. A *critical line* is a long line l of a weak node with 0 < δ_l = 2 − x(l) < 2s. A vertex v of F(x) is a **good base** if g(v) = 1 and v meets every critical line.

**Proposition 1 (PROVED).** Suppose a good base exists whenever x is not a common base and its restriction to every weak node is interior or a vertex. Then any two matroids on the same set that have presentations with all nodes in 𝒦 or weak have WUC.

*Proof.* Follow the proof of Theorem W. Induct first on the total number of points of the weak nodes, then on the levels of the other nodes, then on dim F(x). If the restriction p to a weak node N lies on a facet and is not a vertex, replace N by N∖e, by N/e plus a coloop, or by N|l ⊕ N/l. These have fewer points or are gammoids, and x is lifted by Lemma 3. If p is a vertex, all vertices of F(x) agree with p on N and N imposes nothing.

Otherwise take a good base v and follow the ray from v through x. The functional g has height one and is reached at λ = s. In a weak node a coordinate is reached at λ ≥ s, by the choice of s. A line l that v meets has height at most one. A line that v misses has height two, is not critical, and is reached at δ_l/2 ≥ s. In nodes of 𝒦 every wall or facet met first has height one, for every v. So the first event can be chosen of height one, and all other nodes are still inside their polytopes. If it is a coordinate or a facet, dim F drops. If it is a wall, a node of 𝒦 is replaced by nodes of lower level. The coning step of Theorem C applies. ∎

**Proposition 2 (PROVED).** If the slacks of all critical lines add up to less than 2s, a good base exists.

*Proof.* Write x = Σ w_v v over vertices of F(x). The bases with g(v) = 1 have weight s. If none is good, each of them misses a critical line and so contributes 2 to Σ f_l(v). Hence Σ δ_l ≥ 2s. ∎

With many nodes the sum may be large although every single slack is small, so this is not enough.

## 2. A certificate

Suppose each weak node j has at most one critical line l_j. Let T_j be the set of points of node j outside l_j. Every base of the node has a point in T_j, and δ_j = x(T_j) − 1.

A **certificate** consists of a nonempty set J of nodes, sets X_j ⊆ T_j for j ∈ J and an integer c ≥ 0 such that

- every common base w satisfies Σ_J |w ∩ X_j| ≥ |J| + c·g(w), and
- Σ_J |T_j ∖ X_j| + c ≥ 2|J|.

**Proposition 3 (PROVED).** If there is a certificate, then δ_j ≥ 2s for some j ∈ J. So a certificate in which every l_j is critical cannot exist.

*Proof.* The first condition holds for x, which is a convex combination of common bases. So

 Σ_J (1 + δ_j) = Σ_J x(X_j) + Σ_J x(T_j ∖ X_j) ≥ |J| + c·s + s·Σ_J |T_j ∖ X_j| ≥ |J| + 2s|J|.

Here every point of T_j has x_h ≥ s, as x is interior on the node. Hence Σ_J δ_j ≥ 2s|J|. ∎

**Conjecture J.** Let N₁ be a sum of weak nodes with one chosen long line each and nodes of rank one, and N₂ a partition matroid. If no common base v with g(v) = 1 meets all chosen lines, there is a certificate.

By Proposition 3 this gives good bases whenever every node has at most one critical line. Together with its analogue for nodes with two critical lines it would give WUC, and affine ICP in every degree, for **all matroids built from any number of SBO matroids of rank three and gammoids, against every gammoid**. At present this is known for at most one such node by Theorem W, for two by Theorem 7 below if their long lines have three points, for two direct summands by [Theorem TN](twonet_REPORT.md), and for more under additional tests.

**SAMPLING.** `cert.cpp` looks for systems without a good base by annealing, then walks through such systems and tests each one. The tests are integer minima. Systems on one walk are strongly correlated, so the number of independent starts is given too.

| weak nodes | systems without good base | starts | without certificate |
|---|---:|---:|---:|
| 1 | 14,666,864 | 244,461 | 0 |
| 2 | 5,749,787 | 95,831 | 0 |
| 3 | 498,832 | 8,315 | 0 |
| 4 | 26,130 | 436 | 0 |

These runs allowed only X_j = T_j ∩ m for a long line m, X_j = T_j and X_j = T_j without one point. In smaller runs T_j without any two points was allowed too. Then two kinds of certificate sufficed: every node in J has at least two points of T_j outside X_j, with c = 0, or J is a single node with |T_j ∖ X_j| + c = 2 and c ≥ 1. Several nodes in J are needed only rarely, in about 0.7 percent of the systems with two nodes.

The nodes were taken from the 32 weak types on eight and nine points. Larger nodes, weak nodes on both sides and blocks of N₂ replaced by other matroids were not tested here.

## 3. Why a simpler lemma fails

The points of a target with δ_j < 2s satisfy x(T_j ∩ m) ≤ 1 + δ_j − 2s < 1 for each long line m ≠ l_j, since at least two points lie outside l_j ∪ m. So by matroid intersection the following holds for **every** choice of lines m_j: there is a transversal of the blocks of N₂ with g = 1 that has one or two points on each l_j and at most one point in each T_j ∩ m_j. The only defect is that its three points in a node may lie on a line other than m_j. One would like to conclude that some transversal has no collinear triple.

**Proposition 4 (PROVED).** This conclusion is false for two nodes.

*Proof.* In a node let l contain p, p′, let c be a point outside l, let u be a third point on the line cp and u′ a third point on the line cp′. Take two copies, with indices 0 and 1. Let the blocks of N₂ meet these points in {c₀}, {c₁}, {p₀, p′₁}, {p′₀, p₁}, {u₀, u₁}, {u′₀, u′₁}, and consider transversals inside them. Each contains c₀, c₁ and two of p, p′, u, u′ in each node.

A choice in node 0 determines node 1. The choice pp′ leaves uu′, which misses l. The choice pu′ leaves pu, collinear with c. The choice p′u leaves p′u′, collinear with c. The choices pu and p′u′ are collinear with c in node 0. The choice uu′ misses l. So every transversal has a collinear triple or misses a line.

Forbid one line in each node. The transversals (pu′, pu) and (p′u, p′u′) use only one bad line each, both in node 1 and different ones. So one of them survives, whatever is forbidden. ∎

`exact.py swap` repeats this by enumeration. Random searches, not kept, had met about 287,000 systems without a good base and no exception, because annealing rarely builds such linked patterns. This is a warning about the table above as well. For that reason, with two and more nodes, one run in each pair of runs of `cert.cpp` started from linked patterns.

The certificate of section 2 covers the example: X₀ = {c₀} and X₁ = {c₁} work, as every transversal contains both points.

No single node explains all failures. **HEURISTIC:** there are systems with two nodes and no good base in which either slack alone can be made zero, though not both at once.

## 4. How close the bound is

For a system without a good base let ρ be the minimum of max_j δ_j / s over all x in the convex hull of the common bases with all coordinates in [s, 1 − s] and g(x) = s. The argument needs ρ ≥ 2.

**EXACT.** `exact.py` enumerates the common bases of the systems in `examples.txt` and solves the linear program in fractions. Primal and dual solutions are checked against the original inequalities.

| weak nodes | critical lines | common bases | ρ |
|---:|---:|---:|---:|
| 1 of 2 active | 1 | 190 | 3 |
| 2 | 2 | 103 | 5/2 |
| 2 | 4 | 138 | 5/2 |
| 3 | 5 | 550 | 7/3 |
| control M(K₄) | 4 | 4 | 1 |

These values agree with 2 + 1/|J|, which is what a certificate with two free points per node and one further unit for g gives. **HEURISTIC:** `slack.cpp` searches for smaller values in floating point, with up to two critical lines per node. In about 1.1 million linear programs with two nodes and 44,000 with three it found nothing below 5/2 and 7/3. For four nodes the search is too weak to say anything. Its best value was about 5.

So 2 may be the exact limit for many nodes. It would never be reached, but there is no room to lose a constant factor in a proof.

## 5. Two weak nodes: an exchange proof

This section uses the full SBO property, on both sides. It replaces the base on one side of g by all vertices of F(x).

**Lemma 5 (PROVED, any rank).** Let M be SBO, S a set, f(B) = r(S) − |B ∩ S|, and V, U bases with f(V) = 0. Let τ: V → U be a strong ordering, that is, V∖A ∪ τ(A) is a base for every A ⊆ V. Then f(V∖A ∪ τ(A)) ≤ f(U) for every A.

*Proof.* τ is the identity on V ∩ U. If a ∉ S and τ(a) ∈ S, then V − a + τ(a) has r(S) + 1 elements in S, which is impossible. So a swap never adds an element of S, and f(V∖A ∪ τ(A)) is the number of a ∈ A with a ∈ S, τ(a) ∉ S. For A = V it is f(U). ∎

**Setting.** N₁ and N₂ are direct sums of SBO matroids on the same set, x is in both base polytopes, and s, g, F(x) are as in section 1. The face F(x) is B(N₁′) ∩ B(N₂′), where N₁′, N₂′ are given by faces of the two polytopes. They are direct sums of minors, so they are SBO. Let j run over some rank-three nodes of N₁ or N₂ on which x is interior, each with one chosen long line l_j. Let T_j be the points off l_j, f_j(w) = 2 − |w ∩ l_j| and δ_j = f_j(x). Assume

 (∗) |T_j| ≥ 5, and every long line that meets l_j in a point has at most two points in T_j.

Vertices of F(x) are called bases here.

**Theorem 6 (PROVED).** Suppose no base with g = 1 meets all chosen lines. Let J be a minimal set of nodes such that no base with g = 1 meets l_j for all j ∈ J. Put E(w) = Σ_J f_j(w). Then one of the following holds.

- (i) E(w) ≥ 1 for all bases w, and Σ_J δ_j ≥ 1 + s.
- (ii) For every j ∈ J there is a pair K ⊂ T_j with |w ∩ (T_j ∖ K)| ≤ E(w) − g(w) for all bases w, and Σ_J δ_j ≥ (|T_j| − 1)s ≥ 4s.

*Proof.* A base with g = 1 misses a line of J, so it has E ≥ 2. These bases have total weight s in x. If no base has E = 0, then Σ_J δ_j = E(x) ≥ (1 − s) + 2s. This is (i).

Now let u₀ be a base with E(u₀) = 0. Then g(u₀) = 0. Fix j ∈ J, and say it is a node of N₁. By minimality some base v with g(v) = 1 misses l_j and no other line of J. Among all such v take one with E(v) smallest. We write w_j for the points of w in node j.

*Exchange.* Call a set X a *j-set* if X is a base of N₂′ and the part of X outside node j is a base of the other summands of N₁′. Then |X_j| = 3, and X is a base if and only if X_j is not collinear. Let X be a j-set meeting l_i for all i ∈ J − j, and Y a j-set with f_i(Y) = 0 for all i ∈ J − j. Take strong orderings of N₂′ from X to Y, and of the other summands of N₁′. From a ∈ X_j ∖ Y_j go to its partner in Y under the first. If this is not in node j, go back to X by the second ordering, and so on. The path ends at a point ρ(a) ∈ Y_j ∖ X_j. Different a have disjoint paths, and ρ is a bijection X_j∖Y_j → Y_j∖X_j. Exchanging X against Y along any set of these paths gives a j-set again, because pairs of both orderings are exchanged completely. By Lemma 5, applied from Y to X, it still meets all l_i with i ∈ J − j, and if f_i(X) = 0 for these i the same holds for the new set. The element that defines g lies on at most one path. All other paths are *free*: exchanging along them keeps g. If g(X) = g(Y), all paths can be taken to be free, since then that element is in both sets or in neither.

So let X, Y be as above with g(X) = 1. If exchanging along free paths gives a set with a point of l_j in node j, then this triple is collinear. Otherwise the set would be a base with g = 1 meeting all lines of J. Call this rule (R).

*Step 1. Let v′ be a base with g = 1 missing l_j and no other line of J, and let u be a base with E(u) = 0, u_j = {q, q′, h}, h ∈ T_j. Then h ∈ v′_j.* Suppose not. Then all three points of v′_j = {d₁, d₂, d₃} are exchanged, and at least two of the paths, to q, q′, h, are free. If those to q and q′ are free, exchange both. The result is {q, q′, dₖ} with dₖ ∉ l_j, not collinear, against (R). Otherwise the paths to h and to one of q, q′, say q, are free. Let q replace d₁ and h replace d₃. By (R) the triples {q, d₂, d₃} and {q, d₂, h} are collinear. So d₂, d₃, h are three points of T_j on a line through q ∈ l_j, against (∗).

*Step 2. A point α and a j-set X₁.* By step 1, v_j = {h, a, b} with u₀ ∩ node j = {q, q′, h}. Two paths join {a, b} and {q, q′}, and one of them is free. Exchange along it. This gives a j-set X₁ with g = 1 that meets l_i for i ∈ J − j, and (X₁)_j = {h, α, z} with α ∈ {a, b} and z ∈ {q, q′}. By (R) it is collinear, and by (∗) its line L contains no further point. So L = {h, α, z}. Let K = {h, α}.

*Step 3. Every base u with g(u) = 0 and f_i(u) = 0 for i ∈ J − j contains h or α.* Otherwise h and α are both exchanged between X₁ and u, and one of the two paths is free. Exchange along it. The new triple contains z ∈ l_j, one of h, α, and a point outside L. It is not collinear, against (R).

*Step 4. If v′ is a base with g = 1, f_j(v′) = 2 and f_i(v′) = 0 for i ∈ J − j, then K ⊂ v′_j.* By the choice of v we also have E(v) = 2, so f_i(X₁) = 0 for i ∈ J − j. By step 1, h ∈ v′_j. If α ∉ v′_j, exchange α in X₁ along its path, which is free since g(X₁) = g(v′) = 1. The new triple {h, z, c} has c ∉ L, against (R).

*Step 5. The inequality.* Let U = T_j ∖ K, let w be a base, m = |w ∩ T_j| = f_j(w) + 1, and let ε = E(w) − f_j(w) be the slack at the other nodes of J.

- g(w) = 0, ε = 0: by step 3, |w ∩ U| ≤ m − 1 = E(w).
- g(w) = 0, ε ≥ 1: |w ∩ U| ≤ m ≤ E(w).
- g(w) = 1 and w misses l_i for some i ∈ J − j: ε ≥ 2, so |w ∩ U| ≤ m ≤ E(w) − 1.
- g(w) = 1 and w misses only l_j: m = 3. If ε = 0, then |w ∩ U| = 1 = E(w) − 1 by step 4. If ε ≥ 1, then h ∈ w by step 1 and |w ∩ U| ≤ 2 ≤ E(w) − 1.

Averaging over a representation of x gives E(x) ≥ x(U) + g(x) ≥ (|T_j| − 2)s + s, as every point of node j has x ≥ s. ∎

**Remarks.** (1) The constant 4 is best possible (**EXACT**, `exact.py sum sum.txt`), with one node and with two. (2) The proof never uses that node j itself is SBO, only (∗). It uses SBO for the rest of N₁ and for all of N₂. (3) If k nodes are critical and all have |T_j| ≥ 2k + 1, a good base exists. In case (ii) the sum is at least 2ks. In case (i) it is at least 1 + s and at least k((2k+1)s − 1), and one of these is at least 2ks, according to s ≤ 1/(2k−1) or not. This is a statement at one target. It does not give WUC for k ≥ 3, because the induction passes to smaller nodes on facets.

**The classes.** Let 𝒦ˢ be defined like 𝒦, but with every node SBO: 𝒦ˢ₀ is the class of gammoids, and 𝒦ˢⱼ₊₁ consists of 𝒦ˢⱼ and all SBO matroids with the ray condition relative to ⟨𝒦ˢⱼ⟩. It contains P7, P7*, all SBO matroids covered by gammoid polytopes, all SBO matroids of rank three in 𝒦 by Theorem T3 (their cells are gammoids), and by Theorem E8 all connected SBO matroids on at most eight elements except X₇, X₈, Y₈ and duals. Let 𝒯 be the class of simple SBO matroids of rank three on at least eight points in which every long line has exactly three points. It contains X₇, X₈, AG(2,3) and the Pappus matroid. Of the 32 weak types on eight and nine points, 17 are in 𝒯.

**Theorem 7 (PROVED up to the finite check on at most seven points in Theorem T3).** Let M₁, M₂ be matroids on the same set with presentations in which all nodes are in 𝒦ˢ except **at most two nodes in total**, on the same side or on different sides, which are in 𝒯. Then M₁, M₂ have WUC, hence affine ICP in every degree. The same holds with duals of members of 𝒯, and after adding loops and parallel elements to them.

*Proof.* We use the induction of Proposition 1. A face of a node N in 𝒯 gives N∖e, N/e ⊕ U₁,₁ or N|l ⊕ N/l. The last two are gammoids. N∖e is in 𝒯, or it has seven points and is in 𝒦ˢ by step 0 of Theorem T3. Cells of nodes in 𝒦ˢ are replaced by presentations with nodes in 𝒦ˢ. So all nodes stay SBO and at most two are in 𝒯. It remains to find a good base when x is interior or a vertex on each node of 𝒯.

A node has at most one critical line. For disjoint lines l, m we have x(l) + x(m) ≤ 3 − 2s, as at least two points are outside. So δ_l + δ_m ≥ 1 + 2s ≥ 4s. If they meet at f, at least three points are outside, so x(l) + x(m) ≤ 3 − 3s + x_f ≤ 4 − 4s and again δ_l + δ_m ≥ 4s.

Choose the critical lines. Condition (∗) holds, because all long lines have three points and n ≥ 8. Suppose there is no good base, and take J from Theorem 6. Then |J| ≤ 2 and Σ_J δ_j < 2s|J| ≤ 4s, so (ii) is impossible. In case (i), |J| = 1 gives δ_j ≥ 1 + s > 2s. For |J| = 2 we also have δ_j = x(T_j) − 1 ≥ 5s − 1, so the sum is at least max(1 + s, 10s − 2), which is at least 4s for s ≤ 1/3 and for s ≥ 1/3. Contradiction.

For the last sentence use the constructions of Lemma 2 in [coning](coning_REPORT.md). A dual node becomes the node itself on the other side, and parallel elements are 2-sums with U₁,ₙ. ∎

**What is new.** Two rank-three SBO summands against a gammoid were known from [Theorem TN](twonet_REPORT.md), and two rank-three SBO matroids on one set from [rank three](../../matroids/rank_three.md). Theorem 7 allows the two nodes on **different sides**, with all other nodes in 𝒦ˢ such as P7, and joined by 2-sums, contractions and matchings in any rank. For example, M₁ can be a tree of 2-sums of copies of P7 and one X₈, and M₂ another such tree with one AG(2,3), with any labelling. The proof does not enumerate pairs.

**Tests.** Two programs without shared code test the inequality in (ii) for **every** j ∈ J on all common bases, in integers. The systems are random and correlated, so this is **SAMPLING** of a proved statement.

| program | systems | case (i) | nodes tested in case (ii) | violations |
|---|---|---:|---:|---:|
| `lemma.cpp` | 2 to 4 nodes on one side against a partition matroid | 2,767,235 | 534,519 | 0 |
| `both.py` | one node on each side, 10 or 11 elements | 47,585 | 1,506 | 0 |
| `both.py` | two nodes on one side, 16 elements | 15,765 | 4,509 | 0 |

The last column but one counts nodes for `lemma.cpp` and systems for `both.py`. `lemma.cpp` draws from all 32 weak types and skips nodes without (∗). `both.py` draws only nodes and lines with (∗).

**Failed attempts.** (a) A union bound over nodes, using all bases of F(x) and the smallest coordinate of each base. For a single node the bases that are bad at p can have total weight arbitrarily close to 1, near the midpoint of two disjoint bases that each miss a different line. (**HEURISTIC**, floating point, all 32 types.) (b) The general constant without (∗). A long line with three points off l_j through a point of l_j breaks step 1. Floating-point search then found sums near 3s, which is not enough for two nodes.

## 6. Controls

- **M(K₄) against opposite pairs** fails IDP. Here ρ = 1. The four common bases each miss one of the four lines. M(K₄) is not a weak node: two of its lines leave only one point outside, so the count of two free points per node fails. It is excluded from Theorems 6 and 7 twice. Only three points lie off a line, so (∗) fails, and it is not SBO, so the exchange paths need not exist when it is one of the other nodes.
- **C10P** has IDP but not ICP. It is not a pair of matroids built from rank-three nodes in any way known to us, and nothing here applies to it. If a presentation with weak nodes and nodes of 𝒦 existed on both sides, Proposition 1 would show that good bases are missing at some target. By Theorem 7 no presentation with SBO nodes as described there exists for C10P. We have not looked for the step that fails in a given presentation.

## 7. What remains

1. **Four or more weak nodes.** Three are settled in [Theorem 10](y8pair_REPORT.md#2-three-nodes-of-rank-three), by using that all bases of a representation are bad. Theorem 6 gives a total of 4s, and k nodes need 2ks. The bound (ii) holds for every j ∈ J at once, but it was only used for one j. Combining these inequalities is the natural next step.
2. Conjecture J. In matroid language: common bases of N₁ and N₂ that meet given lines form a problem of matroid parity type, and the certificate plays the role of the odd components.
3. Nodes with longer lines, where (∗) can fail and two lines can be critical.
4. Weak nodes of higher rank. Y₈ alone and next to one node of 𝒯 is settled in [Theorem 11](y8pair_REPORT.md#3-y₈-and-one-node-of-rank-three). Two copies of Y₈ are open.
5. The general conjecture. The exchange paths use SBO on both sides, but the argument still needs a presentation by nodes with known facets.
