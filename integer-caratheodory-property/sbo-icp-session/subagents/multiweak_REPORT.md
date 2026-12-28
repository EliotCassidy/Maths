# Several weak nodes: a certificate, its limits, and what is still missing

## Summary

[Theorem W](weak_REPORT.md) settles pairs in which at most one node is outside 𝒦. This report studies any number of rank-three nodes, for example sums of many copies of X₈ or AG(2,3) against a gammoid. **It does not settle them.** It reduces the question to one statement about common bases, shows that the obvious way to prove it fails, and gives a sharper form that passed every test.

- **PROVED, Proposition 1.** Pairs with any number of rank-three nodes on both sides have WUC if at every interior target some common base on the side of the smallest coordinate meets every critical line of every node.
- **PROVED, Proposition 2.** Such a base exists if the slacks of the critical lines add up to less than 2s, where s is the smallest coordinate.
- **PROVED, Proposition 3.** Such a base exists if a certain linear certificate (J, X, c) does not. The certificate adds slacks over the nodes in J, so the bound does not weaken as the number of nodes grows.
- **PROVED, Proposition 4 (negative).** The simpler lemma with one forbidden line per node is false, already for two nodes. Random searches over about 287,000 systems had found no exception.
- **EXACT.** With one, two and three nodes there are systems with no good base where the largest slack divided by s can be made as small as 3, 5/2 and 7/3. The argument needs this ratio to be at least 2. So the margin shrinks with the number of nodes, and no bound above 7/3 can hold in general.
- **CONJECTURE J.** If there is no good base, the certificate exists. **SAMPLING:** no exception in about 20.9 million systems without a good base, with one to four nodes.
- **OPEN.** Conjecture J, its version for nodes with two critical lines, and critical nodes on both sides of the pair. The general SBO conjecture.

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

By Proposition 3 this gives good bases whenever every node has at most one critical line. Together with its analogue for nodes with two critical lines it would give WUC, and affine ICP in every degree, for **all matroids built from any number of SBO matroids of rank three and gammoids, against every gammoid**. At present this is known for at most one such node by Theorem W, for two direct summands by [Theorem TN](twonet_REPORT.md), and for more under additional tests.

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

## 5. Controls

- **M(K₄) against opposite pairs** fails IDP. Here ρ = 1. The four common bases each miss one of the four lines. M(K₄) is not a weak node: two of its lines leave only one point outside, so the count of two free points per node fails.
- **C10P** has IDP but not ICP. It is not a pair of matroids built from rank-three nodes in any way known to us, and nothing here applies to it. If a presentation with weak nodes and nodes of 𝒦 existed on both sides, Proposition 1 would show that good bases are missing at some target.

## 6. What remains

1. Prove Conjecture J. In matroid language: common bases of N₁ and N₂ that meet given lines form a problem of matroid parity type, and the certificate plays the role of the odd components.
2. Nodes with two critical lines. The certificate should then involve both lines through their common point.
3. Weak nodes on both sides, and weak nodes of higher rank such as Y₈.
4. The general conjecture. No step here uses SBO beyond the absence of M(K₄).
