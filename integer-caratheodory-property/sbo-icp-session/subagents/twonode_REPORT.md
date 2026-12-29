# Two copies of Y₈

## Summary

[Theorem 12](onenode_REPORT.md) allows one exceptional node. This report is a first step to two. The general conjecture is the case of two arbitrary nodes, because M₁ and M₂ are themselves two nodes. Y₈ is, up to duality, the only SBO matroid of rank four on at most eight elements that is not known to be in 𝒦ˢ, the class of nodes from [Theorem 7](multiweak_REPORT.md#5-two-weak-nodes-an-exchange-proof). Two copies of it were the first open case. The later theorems for whole families, [16](nodecube_REPORT.md) to [24](clusters_REPORT.md), also allow only one exceptional node next to partners that pass a test at least as strong as 𝒦ˢ.

- **COMPUTER-ASSISTED, Theorem 25 (every rank, every labelling).** Let M₁, M₂ have presentations in which all nodes are in 𝒦ˢ except **two copies of Y₈**, on the same side or on different sides. Then they have WUC, hence affine ICP in every degree.
- **Corollary 26 (COMPUTER-ASSISTED).** The same holds if all nodes are in 𝒦ˢ except **at most two, which may be any SBO matroids on at most eight elements**.
- **PROVED, Lemmas 27 and 28.** The exchange condition of Theorem 12 for two exceptional nodes, on any sides, and a rule that derives which bases occur. Both hold for any two SBO nodes.
- **EXACT.** The finite part has 1,832 cases with 3,857,992 systems of inequalities. A second program without shared code checked every proof tree and that the cases are complete.
- **OPEN.** Three copies of Y₈. Y₈ next to an SBO node on nine elements. Two arbitrary nodes, that is, the general SBO conjecture.

[Reproduction](../code/twonode/README.md). These are internal checks. No external review is claimed.

## 1. The finite question for two nodes

Notation is from [one arbitrary node](onenode_REPORT.md), section 1. N₁, N₂ are direct sums of SBO nodes on the same set. A and B are two of the nodes, on the same side or on different sides, and all other nodes are in 𝒦ˢ. x lies in both base polytopes and is interior on A and on B. F(x) is the smallest face of B(N₁) ∩ B(N₂) containing x, and *bases* are its vertices. s is the least positive number among all x_h and 1 − x_h, and g is y_h or 1 − y_h with g(x) = s. For a facet y(S) ≤ r(S) of A or B with 2 ≤ |S| ≤ |A| − 2 let f_S(y) = r(S) − y(S) and δ_S = f_S(x) > 0.

The *type* of a base w is (a, b, g(w)), where a and b are its traces on A and B. If A and B are on different sides they may share elements. Then the traces agree there. We do not use this, so the question below is the same for both positions.

**(B) Every base is bad.** Suppose no base is good. Then for every type (a, b, g) of a base there is a facet S of A or B with f_S ≥ 2 and f_S·ψ(x) > δ_S for all ψ of height one: the coordinates y_e and 1 − y_e on both nodes, the f_K of both nodes, and g.

**Lemma 27 (exchange, PROVED).** Let w and u be bases with traces a, a′ on A and b, b′ on B, and a ≠ a′. Then there is a bijection from a∖a′ to a′∖a, and if g(w) ≠ g(u) one pair of it that is left out, such that for every set P of the other pairs there are bases z, z′ of B with

 z + z′ = b + b′ as incidence vectors,

and the following holds. If a△P is a base of A, then (a△P, z, g(w)) is the type of a base. If a′△P is a base of A, then (a′△P, z′, g(u)) is the type of a base. The same holds with A and B interchanged.

*Proof.* F(x) = B(N₁′) ∩ B(N₂′), where N₁′, N₂′ are given by faces. They are direct sums of minors of SBO matroids, so all summands are SBO. A and B are still summands, because x is interior on both. Say A is a summand of N₁′. Take strong orderings from w to u of N₂′ and of every summand of N₁′ other than A. As in (E) of Theorem 12 they form disjoint paths from the points of a∖a′ to the points of a′∖a, and the element h lies on at most one of them, on none if g(w) = g(u). Exchange along the paths of P, in w and in u. Pairs of the orderings are exchanged completely. So both results are bases of N₂′ and of the summands of N₁′ other than A. In particular their traces z, z′ on B are bases of B, whether B is a summand of N₁′ or of N₂′. An element of B in exactly one of w, u changes sides in both or in neither, so z + z′ = b + b′. The traces on A are a△P and a′△P. If one of these is a base of A, the result is a vertex of F(x), and g is unchanged. ∎

The proof uses that B is SBO when the exchange is made in A, and conversely.

**Lemma 28 (derived bases, PROVED).** Let 𝒪 and 𝒫 be sets of types such that some base w has its type in 𝒪 and some base u in 𝒫, and let 𝒢 be a set of types. Suppose that for every type in 𝒪, every type in 𝒫 and every pairing as in Lemma 27 whose exchanges all lead to types that are still possible, there is a set P such that for **every** possible choice of z, z′ one of the resulting types is in 𝒢. Then some base has its type in 𝒢.

*Proof.* Apply Lemma 27 to w and u. The pairing it gives has only exchanges that lead to types of bases. By assumption one of them gives a base with type in 𝒢. ∎

**(L) Linear conditions.** The weights of the types in a representation of x satisfy g(x) = s > 0, s ≤ x_e ≤ 1 − s for all elements e of A and B, 2s ≤ 1, and δ_S > 0 for all facets.

**(C) Cuts.** Take a nonnegative combination q of linear inequalities that hold at x, with a positive weight on a strict one. Then q(x) > 0, so some base in a representation of x has q > 0. If no possible type has q > 0, this is a contradiction. Otherwise the types with q > 0 form a set of which one occurs.

**The finite question.** Is there a set of types that satisfies (B), (L) and Lemma 27? If not, every x that is interior on A and B has a good base.

## 2. The cases for Y₈

Y₈ has 62 bases and the eight circuit-hyperplanes 0126, 0346, 1356, 0237, 1347, 1257, 2467, 0567, numbered 0 to 7 in this order. So there are 62 · 62 · 2 = 7,688 types.

**Critical facets.** By [section 3 of the Y₈ report](y8pair_REPORT.md#3-y₈-and-one-node-of-rank-three) each copy has at most one facet with δ < 2s. Let h₀, h₁ be these facets, or −1 if there is none. This gives 9 · 9 = 81 critical pairs. All other facets have δ ≥ 2s, and then they are no reason for a base with g = 1 of height two.

**Events.** Let K be a noncritical facet of one copy. Its event is the set of types with g = 1, height three at K, and height at most one at the critical facets. Such a type can be bad only through facets where it has height three. The sign of the event is + if δ_K < 3s and some base has its type in it, and − otherwise. If all events of a type have sign −, it is not the type of a base: for each of them either δ_K ≥ 3s, and K is no reason, or no base has this type. With sign + we have a strict inequality and a set of types of which one occurs. There are ten to twelve nonempty events for each critical pair, so all sign vectors are covered by finitely many patterns in +, − and ? (undecided).

**Symmetry.** An automorphism of Y₈ may be applied to one copy alone. The two copies may be interchanged. Y₈ is isomorphic to its dual, and complementing all traces together with x → 1 − x keeps g, all heights and slacks, and Lemma 27. So a duality may be applied to both copies at once. Y₈ has two automorphisms and two dualities. This group has order 16 and 11 orbits on the critical pairs. It also permutes the sign vectors of one critical pair.

## 3. Proof trees

The nodes N, P, X and L are as in [Theorem 12](onenode_REPORT.md#2-proof-trees). The node P now branches on a **set** of types: some base has its type in the set, or none has. Two kinds of lines are new.

- **D i j t types.** The set follows from the occurring sets i and j by Lemma 28, with the exchange made in copy t.
- **C row weight …** The set is given by (C).

A type is removed if Lemma 27 fails for it with every type of some occurring set that is still possible. For this, all exchanges must lead to types that are still possible, with the exact pairs z, z′. This is repeated until nothing changes.

`search.cpp` proposes branches with a floating-point simplex method and verifies leaves in integers. `drive.py` splits the sign vectors until each pattern closes. `check.cpp` shares no code with them. It verifies basis exchange and SBO of Y₈, finds the facets by affine rank, rebuilds types, events and inequalities, checks every line of every tree in integers with overflow checks, and finally checks that the patterns and their images under the symmetries cover all sign vectors of all 81 critical pairs. The 56 largest trees were checked in ranges of 2,500 systems. Each range is checked together with all systems above it, and the ranges fill each tree. The other trees were checked whole, by a version of `check.cpp` without this option and with slower memory use, but with the same tests. The published version gave the same verdicts on all trees that were given to both. Both programs implement the statements of section 1 and 2, so an error in these statements would not be found by comparing them.

| critical facets h₀, h₁ | pairs in the orbit | events | cases | systems | largest tree |
|---|---|---|---|---|---|
| none, none | 1 | 12 | 15 | 7,603 | 1,151 |
| none, 0 | 8 | 11 | 51 | 15,261 | 1,945 |
| none, 1 | 4 | 12 | 71 | 16,763 | 907 |
| none, 2 | 4 | 11 | 46 | 12,574 | 1,567 |
| 0, 0 | 8 | 10 | 168 | 765,422 | 285,803 |
| 0, 1 | 16 | 11 | 513 | 648,113 | 59,805 |
| 0, 2 | 16 | 10 | 178 | 710,986 | 260,999 |
| 0, 6 | 8 | 10 | 153 | 762,291 | 266,223 |
| 1, 1 | 4 | 12 | 317 | 527,563 | 108,859 |
| 1, 2 | 8 | 11 | 265 | 243,031 | 30,061 |
| 2, 2 | 4 | 10 | 55 | 148,385 | 65,963 |
| total | 81 | | 1,832 | 3,857,992 | |

## 4. Proofs of the theorems

**Theorem 25.** *Proof.* We use the induction of [Theorem C](coning_REPORT.md) as in Theorem 12. Neither the faces nor the replacement of nodes in 𝒦ˢ increases the number of copies of Y₈. If x is a vertex on a copy of Y₈, this node imposes nothing, and Theorem 12 applies. If x lies on a facet of a copy, replace this node by the two minors, which have nodes in 𝒦ˢ by Theorem E8, and use Theorem 12 again. If x is interior on both copies, the finite question of section 1 has no solution by section 3. So some base v is good. All nodes in 𝒦ˢ satisfy the ray condition for every base, so the first event on the ray from v through x has height one. Either dim F(x) drops, or a node in 𝒦ˢ is replaced by nodes of lower level. In both cases the induction applies. ∎

**Corollary 26.** *Proof.* Let N be an SBO matroid on at most eight elements. By Theorem E8 all its components are in 𝒦ˢ, except possibly one that is X₇, X₈, Y₈ or a dual, up to loops, coloops and parallel elements, which are handled as in Theorem 7. A dual node becomes the node itself on the other side. X₇ and X₈ are in 𝒯. So at most two nodes are not in 𝒦ˢ, and each is Y₈ or in 𝒯. Use Theorem 7 if both are in 𝒯, [Theorem 11](y8pair_REPORT.md#3-y₈-and-one-node-of-rank-three) if one is, and Theorem 25 if none is. ∎

## 5. Controls and tests

- **M(K₄).** It is not SBO, and it fails IDP with a suitable partner. With M(K₄) in place of both nodes the search ends `OPEN` at once, at the target with all coordinates 1/2. With M(K₄) and Y₈ it ends `OPEN` too. The proof excludes M(K₄) because Lemma 27 needs SBO nodes, and `check.cpp` verifies SBO before it reads a tree.
- **C10P.** It is a polytope with ten vertices and not an intersection of two matroid base polytopes. It has no nodes and no exchange paths, so nothing here applies to it.
- **Exchange is needed.** With Lemma 27 switched off, the search ends `OPEN` for the critical pair 0, 0. So the linear conditions alone do not suffice.
- **Damaged proofs.** Leaves without proof, with other rows, with a negative weight or with all weights zero are rejected where the system is not already closed by exchange, as are missing leaves and wrong patterns. Some changes give another valid proof: a branch on another set of types, or a weight that is not needed. These are accepted.
- **SAMPLING, exact arithmetic.** `sample.py` uses none of the rules. It takes two copies of Y₈ on opposite sides, with random relabelings, or on the same side against random partition matroids. In more than 630,000 targets, over 418,000 of them with a bad base and over 5,500 with critical facets on both copies, a good base always existed. The smallest fraction of good bases was 0.23. The partners are only a small part of those covered by the theorem.

## 6. What did not work

- The rules of Theorem 12 alone suffice in small cases, but the trees are larger. In the case 0, 2 with signs `------+---` the search needs 1,295 systems without cuts and without Lemma 28, about the same (1,365) with Lemma 28 alone, and about 310 with cuts, with or without Lemma 28. So the cuts save a factor of four there. The gain from Lemma 28 is not established. It was allowed in all runs, and the most successful settings allowed large derived sets.
- Splitting the range of s, fixing whether a base with g = 0 occurs, and splitting events into more classes gave no gain.
- The running time of a case varies strongly and unpredictably between settings that differ only in the order of branching. Many short runs with different settings closed most cases. The last 11 needed `join.py`, which keeps the finished part of a tree and gives each open branch to all settings again.

## 7. What remains

1. **Three copies of Y₈**, or Y₈ with two nodes of 𝒯. The finite question of section 1 extends, but types have one more trace. The present search would be much too slow. A minimal set of nodes, as in [Theorem 10](y8pair_REPORT.md#2-three-nodes-of-rank-three), is the natural first step.
2. **Two nodes on nine elements.** Lemmas 27 and 28 hold for them, but there are many types of nodes, and more than one facet can be critical.
3. **A proof without cases.** The families in Theorems 16 to 24 are settled by hand for one exceptional node. For two such nodes, Lemma 27 gives exchanges in one node while the other is only known up to z + z′ = b + b′. A bound on how often this freedom hurts would be the step towards two arbitrary nodes.
4. The general conjecture. By [Theorem 15](nodecube_REPORT.md#1-theorem-15), WUC for all SBO pairs already follows from **one** arbitrary SBO node with gammoids. Theorem 25 is not an instance of such a reduction: it settles only this pair of nodes.
