# One arbitrary SBO node on at most nine elements

## Summary

[Y₈ and three weak nodes](y8pair_REPORT.md) settled Y₈ as a single node with one linear certificate per case, using only its facets and the SBO property of the partner. This report runs that argument for **every** SBO matroid on at most nine elements.

𝒦ˢ is the class of nodes from [Theorem 7](multiweak_REPORT.md#5-two-weak-nodes-an-exchange-proof). It contains all gammoids, P7, P7*, all SBO matroids covered by gammoid polytopes, and every connected SBO matroid on at most eight elements except X₇, X₈, Y₈ and duals.

- **COMPUTER-ASSISTED, Theorem 12 (every rank, every labelling).** Let M₁, M₂ have presentations in which all nodes are in 𝒦ˢ except **at most one, which may be any SBO matroid on at most nine elements**. Then they have WUC, hence affine ICP in every degree.
- **Corollary 13 (COMPUTER-ASSISTED).** Every SBO matroid on at most nine elements has WUC and affine ICP with every gammoid on the same set, with every SBO matroid covered by gammoid polytopes (36,830 of the 52,092 types of rank four on nine elements), and with every SBO matroid on at most seven elements extended by loops, coloops and parallel elements. The 1,310 rigid types left open by [KG](gcnine_REPORT.md) are included.
- **Corollary 14 (COMPUTER-ASSISTED).** In Theorem 12 the exceptional node may also be any SBO **sparse paving matroid of rank four or corank four, on any number of elements**.
- **EXACT.** The finite part covers 52,090 of the 52,092 3-connected SBO types of rank four on nine elements. A second program without shared code checked every proof tree. The method stops without a proof at the other two types. Both are covered by gammoid polytopes, so they are in 𝒦ˢ.
- **EXACT.** The same two programs settle the interior of all 662 connected SBO types of rank three on six, seven and eight elements and of rank four on eight, without any cells. They also settle 40 random representable SBO types of rank four on ten elements.
- **CONJECTURE N.** Theorem 12 holds with any SBO matroid as the exceptional node.
- **OPEN.** Two arbitrary nodes, in particular two SBO matroids on nine elements that are both outside 𝒦ˢ. Conjecture N. The general SBO conjecture.

[Reproduction](../code/onenode/README.md). These are internal checks. No external review is claimed.

## 1. The argument for one node

Notation is from [Y₈ and three weak nodes](y8pair_REPORT.md), section 1. N₁ and N₂ are direct sums of nodes on the same set, and all nodes are SBO. N is one node of N₁ and all other nodes are in 𝒦ˢ. x lies in both base polytopes and is interior on N, so no facet of B(N) contains its restriction. F(x) is the smallest face of B(N₁) ∩ B(N₂) containing x. *Bases* are the vertices of F(x). s is the least positive number among all x_h and 1 − x_h, and g is the functional y_h or 1 − y_h with g(x) = s. The element h may lie outside N.

For a facet y(S) ≤ r(S) of B(N) with 2 ≤ |S| ≤ |N| − 2 let f_S(y) = r(S) − y(S) and δ_S = f_S(x) > 0. The other facets of B(N) are among y_e ≥ 0 and y_e ≤ 1.

**(B) Every base is bad.** If some base is good, the induction step applies ([Proposition 8](y8pair_REPORT.md#1-all-bases-of-a-representation-are-bad)). So assume that no base is good. Then for every base w with trace v on N there is a facet S with f_S(v) ≥ 2 and

 f_S(v)·ψ(x) > δ_S for every functional ψ of height one at w.

We use for ψ the functionals y_e (e ∈ v), 1 − y_e (e ∈ N∖v), δ_K with f_K(v) = 1, and g if g(w) = 1. This depends only on the *type* (v, g(w)).

**(E) Exchange.** Let w, u be bases with traces a ≠ b on N. Then there is a bijection π from a∖b to b∖a, and if g(w) ≠ g(u) one pair of it that is left out, such that for every set A of the other pairs the following holds. Let a△A be the set obtained from a by exchanging the pairs in A, and b△A the one obtained from b. If a△A is a base of N, then (a△A, g(w)) is the type of a base. If b△A is a base of N, then (b△A, g(u)) is the type of a base.

*Proof.* F(x) is B(N₁′) ∩ B(N₂′), where N₁′, N₂′ are given by faces. They are direct sums of minors, so they are SBO, and N is still a summand of N₁′ because x is interior on N. Take a strong ordering of N₂′ from w to u and one of the other summands of N₁′. As in Theorem 6 they form disjoint paths from the points of a∖b to the points of b∖a, and this defines π. The element h lies on at most one path. If g(w) ≠ g(u), leave this path out. If g(w) = g(u), then h is in both bases or in neither, so it is on no path. Exchange in w along the paths of A. The result is a base of N₂′ and of the other summands of N₁′, because pairs of both orderings are exchanged completely. Its trace on N is a△A and g is unchanged. If a△A is a base of N, the result is a vertex of F(x). For u use the same paths in the other direction. ∎

The proof does not use that N itself is SBO.

**(L) Linear conditions.** x is a convex combination of bases. So the weights of the types satisfy g(x) = s > 0, s ≤ x_e ≤ 1 − s for e ∈ N, 2s ≤ 1, and δ_S > 0 for all facets.

**The finite question.** Is there a set of types with a combination satisfying (L), (B) and (E)? If not, every interior x has a good base. This question concerns N alone. The partner does not appear, and neither does the rank of N₁.

## 2. Proof trees

`search.cpp` keeps a set of types that are still possible, a list of linear inequalities, and a list of types that are assumed to occur. It uses four kinds of nodes.

- **N, inequality.** For a condition q(x) > 0 from (B), either q(x) ≤ 0, and then S is no longer a reason for the types that need q, and types without a reason are removed. Or q(x) > 0 is added.
- **P, type.** Either a type occurs, or it does not and is removed.
- **X, contradiction.** At every node, types that violate (E) with an occurring type are removed. In (E) all exchanges must lead to types that are still possible. This is repeated until nothing changes. If an occurring type is removed, the node is closed.
- **L, leaf.** A nonnegative integer combination of the inequalities, with a positive weight on a strict one, is at most zero on every type still possible. So (L) fails.

A floating-point simplex method proposes the branches and leaves. Each leaf is verified in integers.

`check.cpp` shares no code with it. It verifies the basis exchange axiom, connectedness and SBO, finds the facets as sets of bases of affine rank |N| − 1 instead of by connectivity of minors, rebuilds the types, the conditions of (B) and the test of (E), and checks every node of every tree in integers. Both programs implement (B), (E) and (L) as stated. So an error in these three statements would not be found by comparing them. The proofs above are short for this reason.

**EXACT results.**

| types | number | closed | systems | largest tree |
|---|---:|---:|---:|---:|
| rank 3, 6 elements, connected SBO | 14 | 14 | 20 | 7 |
| rank 3, 7 elements, connected SBO | 46 | 46 | 196 | 55 |
| rank 3, 8 elements, connected SBO | 153 | 153 | 1,967 | 263 |
| rank 4, 8 elements, connected SBO | 449 | 449 | 94,767 | 2,569 |
| rank 4, 9 elements, 3-connected SBO | 52,092 | 52,090 | 36,104,472 | 72,909 |
| rank 4, 10 elements, random representable SBO | 40 | 40 | 340,056 | 47,797 |

The two exceptional types have 90 and 99 bases. For them the program finds combinations that satisfy (L), (B) and (E) pairwise. This is no counterexample, because (E) for pairs is only a necessary condition. `two.cert` holds covers of both by gammoid polytopes, checked by the checker of [gcnine](../code/gcnine/README.md).

## 3. Theorem 12

*Proof.* Let N be the exceptional node. Loops, parallel elements, direct sums and 2-sums are handled by the constructions of Lemma 2 in [coning](coning_REPORT.md). A dual node becomes the node itself on the other side.

*At most eight elements.* The components of N have at most eight elements in total. By Theorem E8 all are in 𝒦ˢ, except possibly one that is X₇, X₈, Y₈ or a dual. Use Theorem 7 for X₇ and X₈ and [Theorem 11](y8pair_REPORT.md#3-y₈-and-one-node-of-rank-three) for Y₈.

*Nine elements, not 3-connected or of rank other than four or five.* If N is disconnected, its components have at most eight elements, and at most one of them has eight. If N is a 2-sum, the two parts have together eleven elements and at least three each. So at most one has eight, and then the other has three and is a gammoid. The parts are minors of N, hence SBO. This reduces to the previous case. In rank at most two N is a gammoid. In rank three use Theorems T3 and W of [weak nodes](weak_REPORT.md). By duality the ranks six and more follow.

*Nine elements, 3-connected, rank four.* Rank five is dual. The two exceptional types are in 𝒦ˢ. Let N be one of the other 52,090 types of the [census](../code/nine/README.md). We use the induction of Theorem C. If x is a vertex on N, this node imposes nothing. If x lies on a facet S of N, replace N by N|S ⊕ N/S. The two parts have nine elements together, so the previous cases apply. If x is interior on N, the proof tree of N shows that some base v is good. All nodes in 𝒦ˢ satisfy the ray condition for every base. So the first event on the ray from v through x has height one. Either dim F(x) drops, or a node in 𝒦ˢ is replaced by nodes of lower level. In both cases the induction applies, as in Theorem W. ∎

**Corollary 13.** M₁ is itself a node, and M₂ has a presentation with nodes in 𝒦ˢ. ∎

**Corollary 14.** Let N be SBO, sparse paving, of rank four on n elements. We follow the proof of [Theorem SP](weak_REPORT.md#4-sparse-paving-matroids) by induction on n, with "Theorem 12 holds for the node" in place of "in 𝒦 or 𝒲". Minors of N are SBO and sparse paving. For n ≤ 9 use Theorem 12. For n ≥ 10 a facet gives N∖e, or N/e and a coloop, or a direct sum of two uniform matroids. N/e has rank three, so Theorems T3 and W apply to it. At an interior point there is at most one circuit-hyperplane H with δ_H < 3s, since n ≥ 2r + 2, and the slack inequality gives a good base in every combination. Corank four is dual. ∎

## 4. What is new, and what is not

For nine elements, earlier results were restricted to pairs in which **both** matroids belong to a covered list ([KG](gcnine_REPORT.md), [N9](coning_REPORT.md)) or have few bases ([KF](nine_REPORT.md)). Now one of the two matroids is arbitrary, and the other can be any gammoid or any matroid built from 𝒦ˢ, of any size. No pair is enumerated.

The step that made this possible is exchange. **EXACT, control:** without (E) the search ends `OPEN` for all 68 types in a sample of every fortieth rigid type. With (E) all 68 are closed. On ten elements, 13 of the 40 random types close even without (E).

## 5. Controls and tests

- **M(K₄) against opposite pairs** fails IDP. For N = M(K₄) the program ends `OPEN` at its first system, at the centre of the polytope with the four bases disjoint from a triangle. This is the known obstruction.
- **C10P** has IDP but not ICP. It is a polytope with ten vertices in five coordinates and not a pair of matroids: it has a facet with normal (1, 1, −2, −1, −2), which is impossible for the common base polytope of two matroids and for coordinate projections of its faces by the [facet lemma](alln_REPORT.md). So Theorem 12 does not apply. The proof uses the two matroids from the start, for the exchange paths and for the faces.
- **AG(3,2)** is not SBO, but its interior closes (211 systems). This is consistent, as (E) does not use SBO of N. Its facets lead to F₇, which has an M(K₄) minor, so Theorem 12 does not apply.
- Trees with a wrong leaf, a missing leaf, a wrong type or a wrong inequality are rejected by `check.cpp`.
- **SAMPLING.** `sample.py` uses none of the rules. It takes rigid nine-element types, alone or next to three further blocks, against random partition matroids, and enumerates all common bases in integers. In 128,266 targets, 45,252 of them with bad bases, a good base always existed. The least fraction of good bases was 0.438. Partition matroids are only a small part of the partners covered by the theorem.

**An error that was found.** A table in the first version of `search.cpp` had room for nine elements only. Its results on ten and eleven elements were wrong in part, and `check.cpp` rejected them. The table was enlarged and those runs were repeated. Runs on at most nine elements were not affected.

**A failed attempt.** For rank four on ten or more elements we hoped that (B) and (L) suffice without exchange, as in rank three on eight or more points. This is true for sparse paving matroids. It fails at 21 of the 40 random types on ten elements.

## 6. What remains

1. **Conjecture N.** **SAMPLING:** with a limit of 60,000 systems the search also closed all types it finished among random sparse paving SBO types on ten elements of rank five (3 of 3) and among random representable SBO types on eleven elements of rank four (11 of 11). These trees were not run through the checker, and the sparse paving examples are not kept. No type outside 𝒦ˢ has been found where the finite question has a solution. A proof for all ranks would settle every SBO matroid against every gammoid.
2. **Two arbitrary nodes.** This is the general conjecture, since M₁ and M₂ are themselves two nodes. A base that is good for one node may be bad for the other. For small nodes the minimal set J of [Theorem 6](multiweak_REPORT.md#5-two-weak-nodes-an-exchange-proof) handles this, and Theorem 11 shows how to record the second node by a few numbers.
3. **The two exceptional types.** (E) is used for pairs only. Requiring it for all types that arise from exchanges at the same time is stronger and might close them too.
