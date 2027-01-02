# Unimodular-cover route: reduction to a split-saturation lemma

Status: the reduction (Theorem 1) is proved below. The lemma it needs (Lemma SS) is **not proved**. It held at every sampled point for SBO pairs, and it fails where it must, on non-IDP pairs.

The [main paper audit](subagents/publication_REPORT.md) covers the separate branching construction, its algorithm and the special common-base case in Theorem 7.1. Lemma SS remains open.

## The full question

**PROVED reduction, [Theorem 1](subagents/rounding_REPORT.md).** Suppose that for every point $x$ of $Q$ there are two laminar families such that every joint rounding of $x$ is a common base. Then $Q$ has a WUC, hence ICP in every degree. **COUNTEREXAMPLE, [exact](subagents/onefamily_REPORT.md).** Such families do not always exist for SBO pairs: $P_7$ against a gammoid fails at $x=(\frac37,\dots,\frac37)$. That point still has a saturated simplex. So the method fails, and Question 1 remains open.

**PROVED, [Lemma 1, Theorem 2 and Corollary 3](subagents/cells_REPORT.md).** If WUC fails for an SBO pair, it fails at a point that lies in no proper SBO cell of either matroid. Cells built from nodes of bounded size do not cover all SBO matroids, already in rank three. **EXACT.** 464 of the 2,714 rigid types on nine elements have a point in no proper SBO cell. Question 1 remains open.

**PROVED, [Corollary 2](subagents/nearface_REPORT.md).** For IDP polytopes, points near a covered face of codimension at most three are covered. **COMPUTER-ASSISTED, Theorem 3.** The same holds up to codimension five for matroid pairs when the face only fixes coordinates. So a smallest failure of WUC stays away from these faces.

**PROVED, [Theorem 1](subagents/deep_REPORT.md).** For every 0/1 polytope, a point that is not close to several rank facets of height at least two lets one vertex be removed onto a proper face. So in a smallest WUC failure every uncovered point is close to at least two such facets. The bound is sharp for $M(K_4)$ with opposite pairs. **PROVED, Theorem 4.** It is strict for two matroids with IDP. **CONJECTURE 6.** For SBO pairs it can be doubled. Question 1 remains open.

**PROVED, [two-base wall rule](subagents/twowall_REPORT.md).** Two bases can be removed onto any wall of a cover of a proper face, and the index is the lattice height of that wall. So in a smallest WUC failure all walls met in this way have height at least two. This weakens what is needed from Conjecture Peel 2*, which is still open.

**PROVED, [gap walls](subagents/gapwall_REPORT.md).** An uncovered point forces a saturated simplex with a wall beyond which no base has height one. SBO restricts the exchanges across such a wall. Crossing it with one base on each side is not always possible, which is **refuted** by exact examples. So Question 1 remains open.

**PROVED, [symmetric exchanges](subagents/symmetric_REPORT.md).** Near a common base whose exchange digraph on the pairs is symmetric, every point is covered, in every rank, given IDP. This proves the digraph conjecture for symmetric digraphs. The obstruction $M(K_4)$ with opposite pairs is a missing odd circuit. Question 1 remains open.

**PROVED, [self-dual matroids against pairs](subagents/selfdual_REPORT.md).** Common bases form a delta-matroid, so every point lies in a simplex whose index is a power of two. Full coverage of this class follows if some coordinate always has a saturated split. This held at all tested points, including all types on at most five elements, and is not proved. That every coordinate has one, that only one coordinate can lack one, and that the coordinate nearest to 0 or 1 has one are all **refuted**. Question 1 remains open.

**PROVED, [swapping vertices](subagents/swaps_REPORT.md).** In a polytope that decomposes in degree two, a simplex of index two with a half-sum of four vertices can be made unimodular around any generic point by two swaps, if the new base has coordinates at most one. For the self-dual class three swaps lowered the index at every tested point, which would give full coverage and is a conjecture. Two swaps are **refuted**. Question 1 remains open.

**PROVED, [cells of faces](subagents/cellface_REPORT.md).** In the self-dual class the facets of a split cell have normals with entries in $\{0,\pm1\}$ or $\{0,\pm\frac12\}$. A cell of index two is covered if a decomposed half-sum has small heights on them. About half of the sampled cells qualify. For single simplices large coordinates do break the two-swap argument. Question 1 remains open.

**PROVED, [one prime at a time](subagents/prime_REPORT.md).** For every lattice polytope with IDP, so for **every SBO pair**, and every prime $p$, each point is in a simplex of index prime to $p$. So an uncovered point needs at least two primes. C10P has such points, with indices 2 and 3 only. All delta-matroid types on at most five elements with decomposition in degree two have a unimodular cover of odd multiplicity. Question 1 remains open: one simplex must work for all primes.

**PROVED, [comparable pairs](subagents/comparable_REPORT.md).** Take an SBO matroid against pairs without WUC, of least dimension. Then in no pair can one element always be exchanged for the other. The homology that would combine all primes vanishes for all 210 random transversal matroids tested, and is nonzero for $M(K_4)$ and C10P. For delta-matroids with IDP it does not always vanish. Question 1 remains open.

**REFUTED (EXACT) and PROVED, [binary covers](subagents/binary_REPORT.md).** The complex of saturated sets can have lower homology for an SBO matroid against pairs, so that route to Question 1 is closed. The needed statement is weaker: a unimodular cover of odd multiplicity. It held for all 1,197 solver-made SBO matroids of rank five and six that were tested. It is proved for comparable pairs, given the facets. Question 1 remains open.

**PROVED, [one extra base](subagents/extra_REPORT.md).** In a WUC counterexample of least dimension every point lies in the hull of at most $N+1$ common bases that generate the lattice, where $N=\dim Q+1$. C10P shows that IDP gives no more. With Theorem D6, almost all demands of any SBO pair need at most $N+\min(N-7,\lfloor N/2\rfloor)$ bases for $N\ge7$. These are the first bounds here for **all** SBO pairs. They do not give independence, and Question 1 remains open.

**PROVED, [the slab around an uncovered point](subagents/slab_REPORT.md).** Take a WUC counterexample of least dimension and the least ratio $g(x)/g(v)$ over facets and bases. Then $g$ is a rank inequality, the whole polytope lies in $0\le g\le g(v)$ with $g(v)\ge2$, and $x$ stays feasible after removing that share of **any** base. This reduces dimension seven to 806,915 explicit cases, which are not proved. Three rules for choosing the bases are refuted. Question 1 remains open.

**COMPUTER-ASSISTED, [dimension seven through slabs](subagents/slab7_REPORT.md).** Of the 806,915 cases 265,010 are proved and 8 of 35 types of slab are closed, with a prover and a checker that share no code. Dimension seven is not settled. PROVED: all results that use SBO only through IDP hold for the larger class of strongly base reorderable matroids of Bérczi and Schwarcz. Question 1 remains open.

**Refuted statements and dead ends** are listed in [REFUTED.md](../REFUTED.md). Search it before starting.

**PROVED, [Theorem 1](subagents/local_REPORT.md).** Let $v$ be a common base of two matroids whose intersection has IDP, and let $x(v)\ge r-1$. If at most three elements of $v$ have $x_e<1$, then $x$ lies in a unimodular simplex of common bases. So this holds for all such $x$ in rank or corank at most three. SBO is not needed. In higher rank only reducible cycles of four or more exchanges remain. Question 1 remains open.

**PROVED, [Lemma 1 and Theorem 2](subagents/level_REPORT.md).** If lattice points of degree two split, inserting a split strictly lowers a potential when the weight of a point is concentrated on four vertices of a simplex of index two. So every generic point lies in a simplex whose vertices of weight above $1/5$ span a saturated lattice. With splitting in degree three the constant is $2/11$. Two exchanges are not enough in general, by an exact example. Question 1 remains open.

**EXACT examples and SAMPLING, [all pairs at once](subagents/allpairs_REPORT.md).** Work on the full question, with no counterexample and no proof. A solver tests one point against every matroid pair having given common bases. All 414 points checked with $n=9$, $r=4$ are covered for every SBO pair. Splitting in degree two sufficed in place of SBO at 538 points. Excluding $M(K_4)$ minors does not give IDP, and exchanging at most two vertices need not lower the index of a simplex.

## Four exceptions and pair sums

**PROVED, computer-assisted, [Theorems 1 and 2](subagents/shapes_REPORT.md).** In the case of zero restriction rank, the possible shapes of three or four groups are classified. There are two families of any degree, a box and a cross, and flat ends of degrees $(1,1,0)$ or $(1,1,0,0)$. Besides these there are 14 exceptions with four groups and 22 with three, all of total degree at most four. It is open whether parity steps end for these shapes, so zero restriction rank stays open. [Exact replay](code/shapes/README.md).

**PROVED, computer-assisted, [Theorem 1](subagents/zerorank_REPORT.md).** First step for zero restriction rank, the last case with four exceptional elements. In a failure every slack that is nonzero on the four-dimensional kernel is positive on the closed part. Either the outside columns can be removed, or a four-dimensional region misses a parity class. The slices of such a region are [classified](subagents/zerorank_REPORT.md#3-slices-that-miss-a-class). They can lie in unbounded prisms, which is where the earlier proof stops working. Zero restriction rank stays open. [Exact replay](code/zerorank/README.md).

**PROVED, computer-assisted, [Theorem 1](subagents/square_REPORT.md).** For four exceptional elements the **whole pair case is settled** in every degree. So affine ICP with at most four exceptional elements holds unless all restrictions of low rank slacks vanish. Each of 1,026 cases has a short derivation, found by a search and verified by a separate integer checker for slacks of any size. The case of exactly two opposite annihilated bases also has a hand proof. The proof uses IDP and the two rank systems, not strong base orderability itself. [Exact replay](code/square/README.md). Zero restriction rank, five or more exceptions and general Question 1 remain open.

**PROVED, computer-assisted, [Theorem 1](subagents/adjacent_REPORT.md).** In the pair case for four exceptions, affine ICP holds in every degree unless the minimal face contains two opposite common bases that annihilate the low rows, differing in both pairs. So a failure needs the kernel equations $u_1+u_2=u_3+u_4=d$. This solves the reduced demands of the previous step when exactly two such bases are available and they are adjacent. The proof uses IDP and the two rank systems, not strong base orderability itself. [Exact replay](code/adjacent/README.md). Opposite bases, zero restriction rank and general Question 1 remain open.

**PROVED, computer-assisted, [Theorem 1](subagents/twobase_REPORT.md).** In the pair case for four exceptions, affine ICP holds in every degree unless three copies of common bases that annihilate the low rows fit in one decomposition, counting repetitions. Two distinct ones may occur together. In a failure the other columns stay independent modulo two on the low rows. So they can be removed, and every low count becomes zero or three. The proof uses IDP and the two rank systems, not strong base orderability itself. [Exact replay](code/twobase/README.md). The reduced demands, zero restriction rank and general Question 1 remain open.

**PROVED, computer-assisted, [Theorem 1](subagents/onebase_REPORT.md).** In the pair case for four exceptions, affine ICP holds in every degree unless some optimal decomposition uses two distinct common bases that annihilate the low rows. One such base is allowed, with any multiplicity. With it as a third generator, full-dimensional states have just four types, and a step that consumes its only copy leads to the one type that ends at once. The proof uses IDP and the two rank systems, not strong base orderability itself. The report also records an independent audit of the previous step. [Exact replay](code/onebase/README.md). Two distinct such bases, zero restriction rank and general Question 1 remain open.

**PROVED, computer-assisted, [Theorem 1](subagents/diamond_REPORT.md).** In the pair case for four exceptions, affine ICP holds in every degree if no common base in the minimal face annihilates the low rows. Both further pair splits are allowed. In each degree of the missing parity, a region without that parity must lie in one diamond of a checkerboard, which leaves a tube and a few small shapes. Redistribution and parity replacements then terminate. One finite enumeration is part of the proof. [Exact replay](code/diamond/README.md). A remaining failure in the pair case has such a base and $a,r-|H|-a\in\{0,1,2\}$. Zero restriction rank and general Question 1 remain open.

**PROVED, [Theorem 1](subagents/fourplane_REPORT.md).** Allow four exceptional elements with minority counts above three. Restrict the rank slacks of value at most three to the homogeneous kernel of the chosen low bits and base size. Affine ICP holds in every degree if these restrictions have rank at least two, fix degree to zero or determine a single exceptional coordinate from degree. The proof handles all pair-sum bounds when degree is fixed. The remaining possibilities are zero restriction rank and a single independent pair equation. Corollary 3 covers some of the latter.

**PROVED, [Theorem 5 and Corollary 6](subagents/fourplane_REPORT.md#6-a-second-approach-via-coordinate-splits).** A relative independence lemma gives a parity test in every dimension. In particular a unique integral split on an exceptional element suffices even if the split polytope has no integral vertex. If a split on an exception is a segment, failure requires exactly two integral splits and every varying low count must be three. [Exact replay](code/fourplane/README.md). Unrestricted four exceptions and general Question 1 remain open.

## Three exceptional elements without further restrictions

**PROVED, [Theorem 1](subagents/threefree_REPORT.md).** In every degree $k$, an integral demand $w$ for two SBO matroids has a decomposition with affinely independent support if at most three elements satisfy $\min(w_e,k-w_e)>3$. The theorem applies to any intersection of two matroid base polytopes with IDP. It closes all three patterns in the [reduction](subagents/uniformtail_REPORT.md). Two impossible exchanges give tight rank inequalities, which force the group degrees and permit an integral redistribution. [Exact checks](code/threefree/README.md) include all three patterns. Question 1 remains open in general with four or more exceptions.

## Reduction to three residue patterns

**PROVED, [Theorems 1 and 2](subagents/uniformtail_REPORT.md).** For an SBO pair, exempt three elements and on each other element choose a bit of prescribed count at most three. Affine ICP holds if every decomposition uses at most two copies in total of bases avoiding the chosen bits, even when two distinct such bases occur together. Any failure with three exceptions reduces to chosen counts zero or three, no triple of a base taking a chosen bit, and a maximum of exactly three avoiding copies. The reduced degree is one modulo three. The reduction leaves three patterns up to the symmetries in the proof. [Exact checks](code/uniformtail/README.md) include a degree-thirteen example. The theorem above settles these patterns.

## Three exceptional elements in arbitrary degree

**PROVED, [Theorems 1 and 4](subagents/reserve_REPORT.md).** For an SBO pair, exempt three elements and on each remaining element choose a bit occurring at most three times in the demand. Affine ICP holds in every degree if no two distinct bases avoiding all chosen bits occur together in an optimal decomposition. In particular at most one such base in the target face suffices. This removes the degree and dimension bounds of [Corollary 76](subagents/orbit_REPORT.md) for these pairs. The proof reserves one partition of the rows and duplicates a decomposition of the integral half-remainder. [Exact checks](code/reserve/README.md) include pair G in degrees 26 and 33.

## Exchanges at a fixed integer demand

**PROVED, [Theorem 1](subagents/defect_REPORT.md).** At every integral demand for an arbitrary SBO pair, strong orderings of common bases that occur together in decompositions of that demand generate each partner’s entire minimal-face direction lattice separately. In a least-degree ICP failure, removing any feasible number of copies of one base must preserve both exchange component partitions. [Two six-element examples](subagents/defect_REPORT.md#4-two-limits-of-the-method) show why one decomposition need not suffice and why attainable common columns may miss directions. [Exact replay](code/defect/README.md). Obtaining one independent support for the general case remains open.

## Complementary maxima and the hand proof of Theorem B

**PROVED.** The [companion, §§9–11](../papers/common-bases.pdf#page=12) now proves Theorem B by hand, including the three-element states on six symbols. The two independence tests may share up to four elements if both inputs exclude $M(K_4)$ minors or both final partners are SBO. Corollary 12.1 for three shared elements per block is also independent of computation. [Proof and audit](subagents/joint_REPORT.md) · [Supplementary checks](code/joint/README.md). Lemma 9.2 gives an exact simultaneous removal test for arbitrary overlap. Recovering the weights beyond four shared elements and the general SBO question remain open.

## Removing all columns of one state

**PROVED.** [Whole-state removal](subagents/whole_REPORT.md) uses a private polymatroid sum to find the largest removable mass. A unit tight equation recovers it, and two tight chains recover both private splits. For two-element states the only possible nonunit obstruction involves distinct nonsingleton parallel classes in one private contraction. Components of the graph of those pairs may have size three, or four when both inputs exclude $M(K_4)$. This permits coupled bounds for unbounded overlap. [Exact replay](code/whole/README.md). The middle slice has a separate sufficient condition in Theorem 4. The new hand proof above treats the full middle case.

## Two-element states without a size bound

**PROVED.** [Theorem 8.2 of the companion](subagents/oddcycles_REPORT.md) gives WUC at targets with two-element states or complements when the inputs are SBO and each side admits individual edge upper bounds. The index with $c>0$ free odd cycles and a mass equation is $2^{c-1}$. Adjust joining weights between two cycles until a cycle bound is reached. If this never happens, every corner of the joining box works. Color its bounds by side. The two one-sided exchanges then force an impossible sum of capacities. [Exact checks](code/oddcycles/README.md). Unrestricted coupled bounds and the general SBO question remain open.

## Repairing the six-symbol state system

**COMPUTER-ASSISTED.** For the two tests below [Theorem 1](subagents/shared6_REPORT.md) gives WUC and affine ICP through $|C|=4$ if both inputs exclude $M(K_4)$ as a minor or both final partners are SBO. With one global size and arbitrary inputs [Corollary 12.1 of the companion](../theory/shared6.tex) permits $|C_h|\le3$ on each of any number of blocks. An ordered objective avoids disjoint positive odd cycles on the complete edge system with only fixed degrees. Private rows can prevent the switch. Uncross their tight sets into chains and use the excluded minor to retain at most one essential pairing per side. Of [171,983 positive bases](code/shared6/README.md), 3,159 have nonunit determinant. Every compatible assignment of their rows to sides admits a repair in at most two releases. Regularity at four, Lemma SS and general SBO pairs remain open.

## Multiple forced elements

**PROVED.** [The companion proof](subagents/overlap_REPORT.md) characterizes universal completion. For a common matroid every cocircuit missed by one prescription must meet each prescription at most once. Different matroids admit the corresponding ordered hyperplane test. Failure has a mass-two obstruction.

**PROVED.** With $E=A\sqcup B\sqcup C$, impose fixed size, selected independence on $B\cup C$ and omitted independence on $A\cup C$. The [companion manuscript](../theory/overlap.tex) proves regular unimodular triangulability when $|C|\le3$, and also under one global size constraint on any number of blocks with $|C_h|\le2$ each. The proof rounds private counts, encodes the remaining choices by at most five symbols and recovers integral layer masses. At six symbols a pair of half triangles can be extreme. [Exact replay](code/overlap/README.md) • [Original manuscript audit](subagents/completion_referee.md). General SBO pairs and Lemma SS remain open.

## A separate sufficient condition from prescribed distributions

**PROVED.** [The completion argument](subagents/growth_REPORT.md) produces a regular unimodular triangulation, hence saturation, for common bases of a direct sum $M$ and the elongation to $r(M)$ of a matroid $H$ of rank at most $r(M)$ and at most one on each summand. The same argument gives regular unimodular triangulations for matroid-restricted $b$-branchings, including Cayley polytopes of prescribed profiles, and a capacitated packing criterion. See the [manuscript](../theory/completion.tex) and [exact checks](code/growth/README.md).

The key identity is $r_{M_v/a}(S)=r_{M_v}(S)-\mathbf1[a\in\operatorname{cl}_{M_v}(S)]$ for a nonloop restored as a loop after contraction. Taking closure before using the summed rank inequalities pays for the loss in every layer. Two forced elements in a block can invalidate the distribution argument even in $U_{3,5}$. Lemma SS and general SBO pairs remain open.

## Setting

M1, M2 are SBO matroids on E, and P = B(M1) ∩ B(M2) is the common-base polytope. Let 𝒞 be the class of all faces of all such polytopes. Every face of P is B(N1) ∩ B(N2), where each N_i is a direct sum of minors of M_i. SBO is closed under minors and direct sums, so 𝒞 is closed under taking faces. For Q ∈ 𝒞, write Λ(S) = Z^E ∩ span(S − s0) for the lattice of a lattice simplex S with vertex s0.

**Definition.** A simplex S with vertices in Q ∩ Z^E is *saturated* if its edge vectors generate Λ(S). This means it is unimodular with respect to its own affine lattice, and it may have any dimension. Q has a *weak unimodular cover* (WUC) if every point of Q lies in a saturated simplex.

**Lemma 0. WUC ⇒ ICP in every degree k.** Take integral w ∈ kQ. Then w/k ∈ S for some saturated S with vertices v0,…,vm. The vector w − k v0 is integral and lies in span(S − v0), so it is in Λ(S) = Z⟨v_i − v0⟩. Its coordinates in that basis are kλ_i, where λ are the barycentric coordinates of w/k. Those coordinates are integers and nonnegative. So w = Σ n_i v_i with n_i = kλ_i ∈ Z≥0, Σ n_i = k, and the v_i affinely independent. ∎

## The split

Take Q ∈ 𝒞, a non-vertex point p ∈ Q, and an element e with 0 < t := p_e < 1. The vertices of Q are exactly its 0/1 points, so such an e exists. Set E' = E − e, F0 = Q ∩ {x_e = 0} and F1 = Q ∩ {x_e = 1}. Both are faces in 𝒞, and on E' they live inside B(M_i \ e) and B(M_i / e) respectively. Define the split polytope

  D(p) = {(q0, q1) ∈ F0 × F1 : (1 − t) q0 + t q1 = p}.

D(p) is nonempty. For a vertex (q0, q1) of D(p), let G_i be the minimal face of F_i that contains q_i, let T_i = T(G_i) be its tangent space, and let L_i = Z^{E'} ∩ T_i. Because (q0, q1) is a vertex, T0 ∩ T1 = 0.

**Lemma SS (split saturation, conjectured).** For every Q ∈ 𝒞 and every non-vertex p ∈ Q, there exist e with 0 < p_e < 1 and a vertex of D(p) such that L0 + L1 = Z^{E'} ∩ (T0 ⊕ T1).

**Theorem 1. Lemma SS ⇒ every Q ∈ 𝒞 has a WUC ⇒ Gijswijt–Regts Question 1 has a positive answer.**

*Proof.* Induct on dim Q. Take p ∈ Q (a vertex is trivial) and the split from Lemma SS. G0 and G1 are proper faces in 𝒞, so by induction q_i ∈ σ_i for some saturated simplex σ_i ⊆ G_i, with Λ(σ_i) = Z^{E'} ∩ span(σ_i).

The sum Λ(σ0) + Λ(σ1) is saturated. To see this, take v ∈ Z^{E'} ∩ (span σ0 ⊕ span σ1). Then v ∈ Z^{E'} ∩ (T0 ⊕ T1) = L0 ⊕ L1, so v = u0 + u1 with u_i ∈ L_i. Because T0 ∩ T1 = 0, the u_i are the unique components, so u_i ∈ span(σ_i) ∩ Z^{E'} = Λ(σ_i).

Now let S = conv(σ0 ∪ σ1), with σ0 at level x_e = 0 and σ1 at level x_e = 1. It contains p = (1 − t) q0 + t q1. Its vertices are affinely independent, because the spans are independent and the e-direction is separate. It is saturated: subtract v_e·(b0 − a0) from any lattice vector in its span, then apply the previous paragraph. So S is a saturated simplex containing p. Lemma 0 then gives ICP. ∎

*Remarks.* The argument never needs an integral split. This is the difference from Gijswijt–Regts Theorem 1, where box-integrality of D_e is required. That requirement is known to fail for SBO pairs (the repo's 7-element example), and the failure does not obstruct this route. Since WUC also implies IDP, Lemma SS is at least as strong as Davies–McDiarmid.

## A combinatorial form of Lemma SS

Tight sets of a point in a base polytope form a ring family. Every member of a ring family is a union of blocks of any maximal chain in it, so the lattice the family spans equals the lattice its chain blocks span. Hence T_i^⊥ ∩ Z^{E'} is spanned by the block indicators of two partitions, together with unit vectors e_f for every f with q_i(f) = 0:

- π_1^0 and π_2^0: from the tight sets of q0 for r_1 and r_2 on E' (the deletion M\e).
- π_1^1 and π_2^1: from the tight sets of q1 for r_j(· + e) − 1 (the contraction M/e).

Lattice duality states: for saturated A and B with A ∩ B = 0, the index of A + B equals the index of A^⊥ + B^⊥. This was checked on 2,837 random cases with no exception (`code/dual.py`). With it, the condition of Lemma SS at a vertex becomes:

> **(SS′)** The indicator vectors of the blocks of the four partitions π_1^0, π_2^0, π_1^1, π_2^1, plus the zero-coordinate unit vectors, generate Z^{E'} as a lattice.

A sufficient condition is that the M1-side rows can be uncrossed into one laminar family and the M2-side rows into another. Two laminar families give a TU matrix, so SS′ holds.

Uncrossing within one side works for each chain separately, by submodularity. The obstruction is **mixed pairs**. Take X tight for q1 in M/e and Y tight for q0 in M\e, and let Z = X ∩ Y. Then

  p(Z) ≥ t[r(X+e) − r((X−Y)+e)] + (1−t)[r(Y) − r(Y−X)],

with equality iff X − Y is tight for q1 and Y − X is tight for q0. So mixed uncrossing succeeds exactly when this inequality is tight. The global version, paramodularity of the pair (U, L) = (r(·+e) − 1, (p − (1−t)r)/t), essentially never holds: it held at 0 of 120 sampled points for any e (`code/para.py`). Any proof therefore has to use the tight pairs at a well-chosen vertex, not a global inequality.

## Computational evidence (floating-point LP plus exact integer lattice arithmetic)

The scripts are in `code/`: `splitlat.py`, `exist.py`, `existf.py`, plus `dump.cpp` and `dumpg.cpp`, which write random pairs to text.

| Test | Pairs | Points | Result |
|---|---|---|---|
| SBO, 8–10 elements, points of P, all e, 4 random vertices each | 40 | 240 | some e works at every point; "every e, every vertex" fails at 11 |
| SBO, 9–12 elements, rank 3–5, points of P | 240 | 1,200 | some e with all vertices good at every point |
| SBO, 8–12 elements, points of random faces | 280 | 3,235 | Lemma SS held at every point |
| SBO, 11–13 elements, rank 4–5, points of random faces | 150 | 934 | Lemma SS held at every point |
| non-SBO but IDP pairs, 8–11 elements, faces | 150 | 1,394 | held at every point |
| **non-IDP control** pairs, 8–11 elements, faces | 13 | 598 | **fails** at a 4-vertex face (index 2 for every e) |

The control behaves as Theorem 1 predicts: a non-IDP pair must violate Lemma SS on some face.

**Negative findings.** These limit what a proof can do:

1. The strong form is false, even for SBO pairs. Index-2 vertices of D(p) occur, so "every e and every vertex" fails. There is always another vertex, or another e, that works.
2. Total face dimension does not separate bad vertices from good ones. Bad vertices occur at maximal dim G0 + dim G1 (`dims.py` runs: 93 bad vertices at maximal dimension, 2 below it).
3. Paramodularity never holds globally (see above).

## What a proof of Lemma SS needs

It needs a rule that selects e and a vertex of D(p), together with an uncrossing argument. The argument must show that, for that vertex, every non-uncrossable mixed pair (X, Y) still leaves SS′ intact. SBO, or some property implied by IDP, has to enter there, because SS′ fails for non-IDP pairs.

The natural candidate is the symmetric-exchange version of uncrossing: pairing the bases in the supports of q0 and q1 by a strong base ordering. That is the same mechanism Davies–McDiarmid use for IDP.

## Canonical vertex choice (`code/lexrule.py`)

Two rules were tested. For each fractional element e, take the vertex of D(p) that maximises q1 lexicographically in the element order (lexmax), or the one that minimises it (lexmin). The sample was 2,165 face points from 250 SBO pairs on 8–13 elements.

| Rule | Points where it worked |
|---|---|
| lexmax, first fractional e | 2,163 / 2,165 |
| lexmax, every fractional e | 2,144 / 2,165 |
| lexmax or lexmin, every fractional e | **2,165 / 2,165** |

**Candidate canonical form of Lemma SS (conjecture).** For every fractional e, at least one of the two lexicographic extreme vertices of D(p) gives a saturated sum. A proof attempt can fix this vertex and try to uncross its tight sets using a strong base ordering.

## Stress test at 12–15 elements (`code/stress.py`)

The sample was 320 SBO pairs on 12–15 elements, with rank 4–6. Points were drawn from random faces, and half of them have the form w/k with w integral and k ≤ 6. Lemma SS held at all **1,298 / 1,298** points. In each case, a lexmax, lexmin or random vertex worked for some e.

## Update: the lexicographic conjecture is false; Lemma SS survives

The proof subagent's report is `subagents/lemmaSS_REPORT.md`. Its Example A was checked independently (`code/checkA.py`):

- **The pair:** an SBO matroid M1 of rank 4 on 8 elements, with 48 bases, paired with the partition matroid {a_i, b_i}. Brute force confirms that M1 is SBO.
- **At e = a1 (and b1):** every vertex of D(p) has index 2, for p_a = (10/23, 25/43, 20/39, 24/37).
- **At every other e:** a good vertex exists.

So **no vertex rule at a fixed e can work**, lexicographic or otherwise. A proof of Lemma SS has to choose e.

The subagent also proved the following (full proofs in the report):

- **Theorem 1 holds.** It closed a small gap in the derivation of SS′, and gave a Smith-normal-form proof of the duality step.
- **Every vertex is good:** when both matroids are laminar (partition matroids, sums of uniform matroids), and when M2 is uniform.
- **dim Q ≤ 3:** every fractional e works.

Lemma SS has still not failed for any SBO pair, nor for any IDP 0/1 polytope found so far.

## Rules for choosing e: random sampling cannot separate them (`code/erule.py`)

The sample was 1,600 SBO pairs on 8–10 elements, with 7,636 face points (half of them of the form w/k). At each fractional e, 7 vertices were tried: lexmax, lexmin and 5 random ones. **Every e had a good vertex at every point.** Bad e's, as in Example A, are too rare to reach by random sampling, so candidate rules for choosing e can only be compared on targeted constructions. This is being pursued in the dim-4 analysis (`subagents/dim4_REPORT.md`, in progress).

## Update: Lemma SS holds in dimension 4 (`subagents/dim4_REPORT.md`)

**The method.** The dim-4 subagent combined a proved reduction with an exhaustive exact computation:

- **Reduction.** Every Q ∈ 𝒞 of dimension 4 maps, by a coordinate projection that is lattice-unimodular on aff Q, to an IDP 0/1 polytope in {0,1}^4.
- **Computation.** All 402 symmetry classes of subsets of {0,1}^4 were enumerated. This matches the known count of subsets of the 4-cube up to symmetry. Of these, 303 are 4-dimensional and IDP. For each, z3 with exact rationals showed that the good split vertices cover every interior point.

**Consequences.**

- Lemma SS holds for dim Q ≤ 4, so the method reproves ICP for dim ≤ 4. The repo had already proved this, and more, for dim ≤ 5.
- **Example B**, checked independently in `code/checkB.py`, is a sparse paving SBO M1 on 8 elements paired with a partition matroid. Every coordinate fails at some point, so no rule that ignores p can choose e. The rule found is: avoid coordinates that have an octahedral slice, or else minimise the mass p puts on that slice.

**Open.** Lemma SS in dim ≥ 5. In the 5-cube, the analogous enumeration covers about 1.2 million symmetry classes.

## Update: proof-direction subagent (`subagents/ssproof_REPORT.md`)

**Lemma SS is still not proved in general.**

**Checked independently by me** (scripts in `code/verify_ssproof/`):

- **Example D.** M1 and M2 on 10 elements, ranks 4/4, with 84 and 60 bases; P has 24 common bases and is 6-dimensional. Both matroids pass a strict two-sided SBO brute force (`recheck.py`).
  - **An index-3 join.** The triangle G0 and tetrahedron G1 at e = 0 (as given in the report) consist of common bases. Their join is a 6-simplex of normalised volume 3, and the split index is 3 (`idxD.py`, exact gcd of minors).
  - **My own LP sampling at the Example D point** (`exD.py`, 60 objectives per e). Indices 1, 2, 3 and 4 all occur. Every fractional e has index-1 vertices, so Lemma SS holds there.
  - **Consequence:** split obstructions in 𝒞 are not always mod-2.
- **ω-rule witness in the class 𝒦, m = 5** (`omega.py`). M2 is the pairing and M1 is sparse paving with 7 transversal circuit-hyperplanes, which gives 25 common bases. At p_a = (1/7, 1/8, 1/8, 1/56, 23/28):
  - coordinate 4 gave only index-2 vertices over 150 random objectives;
  - coordinates 0–3 each have index-1 vertices.
  - This agrees with the report's exact z3 claim. So the dim-4 "minimise octahedral mass" rule does not extend to dim 5.
- **A correction to my own earlier scripts.** `checkA.py` and `checkB.py` tested only one side of the SBO exchange condition, which is weaker than SBO. They now use the strict two-sided check (`code/sbo_strict.py`), and **Examples A and B are still SBO.**

**Proved by the subagent; I read the proofs but did not verify them line by line:**

- **Face-graph criterion.** A split vertex is bad iff the mod-ℓ cycle spaces of the two face graphs meet, for some prime ℓ.
- **Edge–edge pairs.** An edge–edge pair is bad iff the two edges have equal support, and then the index is 2.
- **Closedness.** The set of points where a fixed e works is closed, so full-dimensional joins suffice.
- **Join lemma.** The *join lemma* (Theorem 12) covers both coordinate splits and pyramids, and implies a weak unimodular cover (WUC).
- **Class 𝒦** (M2 = pairs, M1 sparse paving):
  - The face lattice is explicit.
  - Every bad vertex has index 2.
  - SBO ⇒ (N): no 3-face of the cube contains 4 circuit-hyperplanes. Likewise IDP ⇒ (N).
  - **Partner Lemma:** an all-bad coordinate forces four corners that project onto one parity class of {e,i,j}.

**Computed exactly by the subagent (z3 over the rationals):**

- Lemma SS holds for every IDP 𝒦-polytope with m ≤ 5, covering all 158 orbits at m = 5. So these pairs have a WUC for rank ≤ 5.
- (PY) holds for all 303 IDP 0/1 polytopes of the 4-cube. This gives a second proof of WUC in dimension 4.

**Open, as labelled conjectures:**

- **P.** In 𝒦, (N) ⇒ (PY). This would give ICP for all sparse-paving-SBO/pairing instances in every rank. It reduces to an explicit inequality on |p − v|.
- **H.** In 𝒦, a failing coordinate has a slice containing two corners at distance ≥ 3.
- **J.** Every Q ∈ 𝒞 has a saturated join at every interior point. This is weaker than Lemma SS and still implies the conjecture.
- **Not run:** the general 5-dimensional enumeration.

## Update: Conjecture P is proved (`subagents/conjP_REPORT.md`)

**Theorem P (the conjP subagent's proof; I re-derived every step by hand).** Let X ⊆ {0,1}^m be a code of minimum distance ≥ 2 that satisfies (N). Put Q = conv({0,1}^m∖X), and let p ∈ int Q. Then some vertex v of Q is a good pyramid apex at p: the ray from v through p leaves Q through a facet at lattice distance 1 from v. The proof chooses v as follows.

1. Let x₀ be the corner of minimal slack s_x = ‖p−x‖₁ − 1.
2. Take w at distance 1 or 2 from x₀ such that both w and its antipode w̄ are vertices of Q. Condition (N) is used only here, to show that such a w exists.
3. **Lemma A.** If both w and w̄ are captured (each exits through a far corner facet), the same corner captures both. The proof sums the two capture inequalities into an affine function on the triangle 0 ≤ β ≤ α ≤ 1 with vertex values 1−a−r, 2−c−r, 1−b−r. All three are ≤ 0 because d(x,x′) = c + r ≥ 2.
4. **Lemma B.** A corner x₁ with s_{x₁} ≥ s_{x₀} cannot capture both w and w̄. The two capture sums give s₁ < 1, while the slack comparison gives q′(Y) ≥ |Y|/2. The two cases on |T∩Y| then each give a contradiction.

**Consequence: a new infinite family.** Together with ssproof Prop. 7(a) (SBO ⇒ (N); I re-read that proof too), the pyramid join step (Theorem 12 with G₀ = {v}), and induction over faces (K-type faces are again (N)-polytopes; S-type faces are unimodular simplices):

> **Theorem.** If M1 is sparse paving and SBO of rank m on {a₁,b₁,…,a_m,b_m}, and M2 is the partition matroid into the pairs {a_i,b_i}, then every face of B(M1) ∩ B(M2) has a WUC. Hence the Gijswijt–Regts conjecture (affine ICP in every degree) holds for these pairs **in every rank**. Also, (N) ⇔ IDP in 𝒦.

**Independent checks** (`code/verify_ssproof/`, my own code, exact Fractions):

- `apex_check.py`: the rule's apex, checked against the full H-description and its lattice distances, on random (N)-codes at m = 6, 7, 8, 9, 10. There were 5,760 points, of which a third were near corners, a third near the centre and a third uniform. **0 failures.**
- Negative controls: the same tester reports failure, as it should, for the parity-class codes at m = 3 and m = 5.
- `mk4.py`: a strict two-sided brute force confirms that M(K₄) is not SBO. Prop. 7(a) needs this.

**Limits.**

- (PY) fails in general 𝒞 (Example D, dimension 6). Being a pyramid apex is lattice-affine invariant, so the doubling reduction (M1⊕M2*) ∩ pairs does not rescue it.
- So the general case still needs other saturated joins: **Conjecture J**, or Lemma SS.

## Update: the counterexample search found no counterexample (`subagents/ssce_REPORT.md`)

**Dimension-5 sweep.** All 150,859 IDP classes in idp5.txt were sampled at 3,000 points each.

- Checked by me: all 9 shards finished (16,763 + 8 × 16,762 = 150,859 masks).
- 151 masks were flagged:
  - 1 with maxsim 1, where every coordinate fails at some point;
  - 146 with maxsim 2;
  - 4 with maxsim 3;
  - none with maxsim ≥ 4.
- z3 exact checks: "all 5 coordinates fail at one point" is unsat for every flagged mask, plus the 94 largest masks. The positive control on a non-IDP mask is sat.
- **Coverage caveat.** idp5.txt contains only classes whose facet normals all lie in {0,±1}. It covers every 5-dimensional face in 𝒞 only if each cotree-chart image of such a face has {0,±1} facet normals.
  - This is **not proved**.
  - It held on all 51,534 faces tested.
  - A complete exact dim-5 sweep would cost about 20 CPU-hours.

**Dimension ≥ 6 (sampling only).**

- Example D: no coordinate failed at 6,000 points.
- Symmetric constructions: the best was 3 of 6 coordinates failing simultaneously.
- Random IDP polytopes with {0,±1} cuts, and 𝒦 at m = 6: at most 1 coordinate failed simultaneously.

**Products.** Products are never counterexamples, since WUC and ICP pass to products by the staircase triangulation.

**Conclusion.** Lemma SS has not failed anywhere. It is now supported by:

- exact results in dimension ≤ 4;
- exact results on 𝒦 for m ≤ 5;
- sampling, with exact z3 confirmation on all flagged cases, over the full dimension-5 list.

## Update: paving and copaving SBO with the pairing (`subagents/general_REPORT.md`)

**Theorem P′ (the general agent's proof).** I re-derived every step by hand:

- Lemma 1.1 (subcube structure, δ ≥ 2 + |S∩S′|);
- Theorem 1.2 (H-description);
- Lemmas 1.3–1.4 (faces are again of this type, or Δ × cube);
- Prop. 1.5 (paving SBO ⇒ (N′), via an M(K₄) minor N/C∖D);
- Lemma A′, including its 9-entry g-table, which gives f(1,0) = 2 − δ(K,K′);
- every case of Lemma B′;
- the existence argument for w in Theorem P′.

**Consequence.** Let N be a **paving or copaving** SBO matroid of rank m on {a₁,b₁,…,a_m,b_m}, and let M2 be the partition into pairs. Then every face of B(N) ∩ B(M2) has a WUC, so affine ICP holds in every degree, in every rank. In this class, (N′) ⇔ IDP ⇔ WUC ⇔ ICP; SBO enters only by excluding M(K₄) minors of the form N/C∖D.

**My independent check** (`code/verify_ssproof/pav_check.py`): random paving subcube families satisfying (N′), with free dimension up to m−4, at m = 5–9. That is 5,640 exact points (near cuts, near the centre, uniform), with the exit facet recomputed from the H-description. **0 failures.**

**Part 2 of that report** (exact z3; I did not re-run it):

- Lemma SS holds on every face of dimension ≥ 5 of Example D and of three new SBO pairs where pyramids fail (`code/general/pyfail_*.txt`). So these polytopes have a WUC.
- Coordinate-only slack rules fail on Examples A, B and D.
- **Conjecture R2s (unproved):** at every interior point some split vertex has one side in a facet of minimal lattice slack. It held everywhere tested.
- Pyramids fail in general because of "broken complete quadrilaterals" (four coplanar 3-point lines, of which 5 of the 6 pairs meet). SBO permits these, so in general SBO must enter through split saturation, not only through excluding M(K₄).

**Status.** The general conjecture is still open. The proved families are now:

- dimension ≤ 5, from the repository;
- 𝒦 and its extension to paving/copaving N with the pairing, in all ranks;
- products of the above.

---

## Update: the R2s agent (`subagents/R2s_REPORT.md`): Theorem CS and Theorem K3

Lemma SS, Conjecture R2s and Conjecture J are **still open** in general. No counterexample was found to any of them, or to ICP.

**Theorem CS (proved; I checked it by hand).** Let M1 be any paving matroid and M2 any partition matroid with capacities. SBO is not needed.

- At every split vertex, the N1-components on each side meet W in at most two blocks (Lemma 2.1). The tight hyperplanes meeting W form a pencil through a common (r−2)-set of ones.
- So the obstruction system is: y sums to 0 on each M2-block on W, and y(A0) = y(A1) = 0.
- The index is 1 or 2. Index 2 occurs exactly for a "crossed square": two M2-blocks meet W in pairs, and the two N1-partitions induce the other two perfect matchings of those 4 elements.
- Corollaries:
  - a bad vertex needs distinct big hyperplanes, tight on both sides, with e in the side-1 one;
  - if a fractional e lies in no big hyperplane of M1, every split vertex at e is good, so Lemma SS holds at that point;
  - no index 3 or 4 can occur in this class. Example D is not paving.
- I re-derived Lemma 2.1 (intersections of tight sets, and the submodular equality forcing |H∩H′| = r−2) and the three-case determinant argument.
- **My independent check** (`code/verify_ssproof/cs_check.py`, using my own split-index code):
  - 117 random paving/partition pairs on 6–8 elements, ranks 3–4;
  - about 60,600 split vertices: 60,599 had index 1, 61 had index 2, none had higher index.

**Theorem K3 (proved; I checked it by hand).** Let M1 be sparse paving whose circuit-hyperplanes are transversals, with code X of distance ≥ 2. Let M2 be a capacity-1 partition matroid with every block of size ≥ 3. Then (PY) holds at every interior point.

- **The apex.** Take x0 to be the cut of minimal slack, and μ = p_{k,g} the smallest entry of p off x0. The apex is w = x0[k→g].
- **The proof.** It has three cases on x_k, and I re-derived each one.
  - The proof gives s_x ≥ (d−1)·m_w, with ties possible. The report says the inequality is strict.
  - Ties are harmless: the exit point then still lies on a facet at lattice distance 1.
- **My exact check** (`code/verify_ssproof/k3_check.py`):
  - 34,800 points biased towards small slack, with 3–5 blocks of size 3–4;
  - 0 failures.
- **Control** (`k3_control.py`): the rule fails at the reported mixed-size point, sizes (2,3,2), where the ratio is 57/200 < 29/100.

**What this does not yet give.** Faces of a 𝒦′ polytope can have blocks of size 2. So WUC (and ICP) for SBO pairs in 𝒦′ still needs **Conjecture K3m**: that (PY) holds when the block sizes are mixed. Exact z3 searches by the agent found no counterexample to it.

**Other agent claims, which I did not re-run** (exact z3 computations):

- R2s holds in every facet region of all 244 hardest dim-5 masks.
- (PY) and Lemma SS hold on 76 (paving SBO, partition) instances of dimension 5–6.
- 0 all-bad coordinates occur in 150 strictly-SBO class-𝒫 instances.
- In Example D, every 4-element obstruction support lies in a broken-quadrilateral plane.

**The remaining gap for class 𝒫:** an all-bad coordinate forces a K₄ configuration of four big hyperplanes and two blocks (Lemma 3.1). Excluding that configuration at every coordinate at once is open.

---

## Update: Theorem W. ICP for every (sparse paving SBO, capacity-1 partition) pair (`subagents/K3m_REPORT.md`)

**Theorem W (proved; I checked it line by line).** Let M1 be sparse paving and SBO, and M2 = ⊕U(1, S_j) with any block sizes. Then every face of B(M1) ∩ B(M2) has a weak unimodular cover, so affine ICP holds in every degree.

- Non-transversal circuit-hyperplanes are allowed: they do not change Q.
- Through the doubling reduction, this contains Theorem P (all blocks of size 2).

**Ingredients:**

- **Theorem K3m (no SBO needed).** Assume some block has size ≥ 3. Let x0 be a cut of minimal slack, let μ = p_{k,g} be the smallest off-x0 entry within the blocks of size ≥ 3, and let w = x0[k→g]. Then:
  - w is a good pyramid apex, except possibly when k is the only big block and has size 3;
  - in that exceptional case, w′ = x0[k→h] is a good apex instead, where h is the third element.
- **The face classification (Prop. 3.1).** Faces are either faces of cut simplices, which are unimodular, or 𝒦′ polytopes on sub-boxes with the full lattice.
- **SBO ⇒ (N′) (Prop. 4.1).** A parity class in a 2×2×2 sub-box gives an M(K₄) minor.
- **Theorem P** handles the faces whose blocks all have size 2.

**My verification:**

- **By hand:**
  - Lemma 1.1 (capture ⇔ the cut ratio is below m_v);
  - Step 1, all three cases of x_k;
  - Lemma E, every sub-case of x′_k ∈ {h, 0, g};
  - Prop. 3.1, Prop. 4.1, and the pyramid induction (an exit hyperplane at lattice distance 1 plus a saturated σ gives a saturated cone).
- **One gap found and closed.** Case (i′) of Lemma E silently assumes x′ ≠ x, through d(x,x′) = b + c ≥ 2. If x captures both w and w′:
  - capturing w′ gives q_a < η;
  - minimality then gives (2a−2)η > a − 1 + μ;
  - capturing w gives μ > (a−1)/(2a−1);
  - together these give μ + η > 1, which contradicts q_k > 0.
- **Exact computation** (`code/verify_ssproof/k3m_check.py`): about 97,600 random exact points with mixed sizes 2–4 and m = 3–6. The full first-exit test was run over the H-description, with 0 failures. The exceptional branch was needed once, and w′ was good there.
- **Exact z3 search** (`k3m_z3.py`) in the exceptional configuration (one block of size 3, the others binary, m = 4, 5, 6; 120 random codes):
  - The question was whether both w and w′ can be captured. All 120 queries were unsat.
  - **Control** (`k3m_z3_control.py`): without the minimal-slack assumption on x0, 19 of 20 codes are sat.

**Still open:**

- partition matroids with capacities ≥ 2 (Conjecture K3c; the argmin rule fails there);
- non-sparse paving M1 with a partition matroid (Lemma SS for class 𝒫);
- the general conjecture.

---

## Update: families stress test in dimensions 6–9 (`subagents/families_REPORT.md`)

**No counterexample** to Lemma SS, R2s, J or the conjecture was found.

**Families tested:**
- transversal, gammoid or truncation × partition;
- transversal × transversal, gammoid × transversal, gammoid × gammoid;
- (co)laminar × general SBO pairs.

**Scale:**
- 1,317 instances, each checked strictly SBO on both sides;
- about 262k sampled points, plus annealing.

**Exact results:**
- **Whole-face certificate (`code/families/cert.py`).**
  - Suppose some element e is non-constant on a face G, and every full-dimensional split join of G at e has index 1. Then e works on an open dense subset of relint G. Lower-dimensional joins occur only for p in a measure-zero set, and t = p_e is fixed. By closedness (ssproof Prop. 4), e then works on all of relint G, so Lemma SS holds there.
  - I checked this argument; it is sound.
  - Applied to every face of dimension ≥ 5, it certifies a WUC, hence affine ICP, for **183 of 187 instances (dims 6–9)**. The other 4 were not finished for time reasons; none failed.
- **Per-element z3 on the 33 hardest polytopes (dims 5–7).** For all 417 non-constant elements, every element works at every interior point. By contrast, Examples A and D each have 2 failing elements under the same code.
- **Conjecture F (unproved; false for general SBO pairs):** for transversal or gammoid pairs, every element works.

**My spot-check** (`code/verify_ssproof/fam_spot.py`) used my own strict SBO test and my own split-index code. On the first 6 certified instances (n = 10–13, d = 6–8):
- all 12 matroids are matroids and are SBO;
- 2,592 split vertices at certified elements, at random interior points, all had index 1.

I did not re-run the face enumeration of the certificate.

---

## Update: Theorem W′. ICP for every (paving SBO, capacity-1 partition) pair (`subagents/pavpart_REPORT.md`)

**Theorem W′ (proved; I checked it line by line).** Let M1 be paving and SBO of rank m, and M2 = ⊕U(1, S_j) with any block sizes. Then every face of B(M1) ∩ B(M2) has a weak unimodular cover, so affine ICP holds in every degree. This contains Theorem W, Theorem P′ (pairs) and Theorem P.

**Structure:**

- **Description of Q.** The relevant big hyperplanes are boxes K = ΠT_j satisfying (P): Σ_j |T_j ∩ T′_j| ≤ m − 2. The cuts are σ_K ≥ 1. Capture: s_K < (d − 1)·m_v.
- **Theorem AP (no SBO needed).** Assume some block has size ≥ 3. Let K0 be a box of minimal slack, w a vertex at distance 1 from K0, and u a vertex that differs from w in every block. Then w or u is a good pyramid apex.
  - **Lemma A″:** if w and u are both captured, the same box captures both.
  - **Lemma B″:** a box K1 ≠ K0 with s_{K1} ≥ s_{K0} cannot capture both.
  - **Lemma E″:** such a pair (w, u) exists. This is the only place where a block of size ≥ 3 is used.
- **Faces.** A face in a cut hyperplane is a face of the laminar pair B(U(m−1,H) ⊕ U(1,E∖H)) ∩ B(M2), which has a WUC. Every other face is a full-dimensional sub-box instance (M1/C∖D, the restricted partition matroid). Faces whose blocks all have size 2 are covered by Theorem P′, where SBO enters through (N′).

**My verification:**

- **By hand:**
  - Lemma A″: inequalities (A1)–(A3), including the case x = 2.
  - Lemma B″: Step 1 (u′ + v′ < 1/2); every lower bound on e_j; the |Z| ≥ 3 case; the |Z| = 2 case for both k ∉ Z and k ∈ Z.
  - Lemma E″: steps 1–4.
  - Theorem AP, the face classification, and the pyramid induction.
  - No gap found.
- **Exact computation** (`code/verify_ssproof/ap_check.py`):
  - 480 random paving box families with mixed block sizes 2–4, m = 3–5, and 9,600 interior points (Fractions).
  - At every point I took every min-slack box, every w, and every vertex antipode u, then applied the full first-exit test.
  - Result: **0 failures in about 1.78 million pairs**, and a pair always existed.
- **Control** (`ap_control.py`): with all blocks of size 2, a pair fails to exist 440 times, as the proof predicts. Lemma E″ needs a block of size ≥ 3.

**Also from that report:**

- **Conjecture K3c is false without SBO (unused).** For F₇ against U(3,7), (PY) fails at an exact point. F₇ is not SBO, and single-block faces are handled by splits, so this contradicts nothing. It does show that, with capacities ≥ 2, SBO has to enter the pyramid step itself.
- **The pair rule fails for paving M1 with a (5,2) block.** (PY) still held on that instance.
- **Face reduction for capacities: proved.** For sparse paving, complementing a block is a lattice symmetry, so one may assume s_j ≥ 2c_j.

**Still open:**

- paving or sparse paving SBO against partition matroids with capacities ≥ 2;
- general SBO pairs.

## Bridge report: gammoid pairs are already solved; adversarial search on non-gammoid SBO pairs (bridge_REPORT.md)

**Known result, which recasts the families stress test.** I checked the paper itself (arXiv:1004.4552):
- Gijswijt–Regts Thm 6: every projection of a TU polyhedron has the ICP.
- Their Thm 11: B(M1) ∩ B(M2) has the ICP for any two **gammoids** M1, M2.
- Their Question 1 asks the same for SBO matroids.

Transversal, partition and laminar matroids, and truncations of gammoids, are all gammoids. So every families_REPORT instance with both sides gammoids lies in an already-solved class, and Conjecture F and the 183/187 certificates are **not evidence about the open part**. A counterexample must contain an SBO matroid that is not a gammoid. Equivalently, by doubling: the rainbow polytope of a non-gammoid SBO matroid N = M1 ⊕ M2*.

Caveat: nobody has verified that Examples A, B and D are non-gammoids.

**Theorem TU-WUC (proved; checked line by line by me).** Let P = {Mf = b, 0 ≤ f ≤ 1} be a 0/1 polytope with M TU and b integral. Then every coordinate projection Q = π(P) has a weak unimodular cover. Proof:
- faces of P are compressed, so pyramid induction gives unimodular simplices in any face G;
- take a vertex of the fibre over p; π is injective on the tangent space of its minimal face G;
- the image simplex is saturated, because the preimage of an integer vector solves a full-column-rank TU system.

I checked each step: the tangent space is ker[M; I_Fix], appending unit rows keeps the matrix TU, and the pyramid simplex is full-dimensional in G. Consequently every face of a gammoid-pair polytope has a WUC, which strengthens GR Thm 11 from ICP to WUC.

**Lemma CC (proved; checked by me).** Let A, B be common bases of SBO matroids M1, M2, with SBO bijections σ1 and σ2. Each cycle of σ2⁻¹σ1 gives one direction of a unimodular cube of common bases with corners A and B. Corollary: every edge of Q is a single exchange cycle.

**Product reduction (proved).** For Q = R × R′, D_Q(p) = D^R_e(r) × S_{r_e}(r′), where S_t is the "generalised split". So a product can violate Lemma SS only through an all-bad S_t. None was found (Examples A, B, D and a realised dim-5 polytope; several t). This is recorded as Conjecture S.

**Adversarial search (exact z3/Fractions, every matroid strictly SBO-checked, 494 evaluations):**
- **Dim-5 masks.** Of the 151 dim-5 masks the earlier sweep flagged, 123 are not rainbow polytopes of any SBO matroid on 5 pairs. The other 28 are, and each has exact maxsim 2 of 5.
- **Best instance.** Dim 6, 29 common bases (`code/bridge/out/annd_prism-2025231_7.jsonl`, step 23). At x = (97,101,113,97,111,103)/212 coordinates 3, 4 and 5 fail at once, with only index-2 and index-3 joins. Coordinates 0, 1 and 2 are good, and (PY) holds.
- **No Lemma SS failure was found.**

**My verification** (`code/verify_ssproof/bridge_check.py`, my own LP-vertex sampler and integer-kernel index, independent of exactchk/z3):
- both matroids are matroids and strictly SBO;
- the instance has 29 common bases, dim 6, and x ∈ Q;
- with 400 random vertices of D(x) per element:
  - elements 0, 1, 2, 6, 7, 8 have index-1 vertices (99–156 of 400);
  - elements 3, 4, 5, 9, 10, 11 had only index 2 or 3 in all 400.
- This matches the exact status GGGBBB. Sampling alone cannot prove "all bad"; that part rests on the agent's exact computations.

**Still open:** Lemma SS / R2s / J for pairs containing a non-gammoid SBO matroid; this is the whole open core of the conjecture.

## Capacities: sparse paving SBO × ⊕U(c_j,S_j) for |E| ≤ 12 (caps_REPORT.md)

**Hand-proved (checked line by line by me):**
- **Prop 1.1.** Let M1 be any paving matroid (no SBO needed), and let the instance have m = 2 blocks, one of capacity or co-capacity 1, with e in that block. Then the side of the split at e that lies in that block is integral there, so W ∩ S_k = ∅. By Theorem CS (3), index 2 needs two distinct blocks meeting W in two elements each, so every split vertex at e has index 1.
- **Lemma 5.1 (E‴).** Assume every s_j ≥ 2c_j, and either some s_k > 2c_k or some c_k ≥ 2. Then for every codeword x0 there are a vertex w at distance 1 from x0 and a vertex u ∉ X disjoint from w. I checked both cases (a) and (b); each uses the "two candidates at distance 2" trick.
- **Theorem 5.2 (apex rule, no SBO).** Suppose Lemmas A‴ and B‴ hold for a spec. Then at every interior point, for x0 of minimal slack, w or u is uncaptured.
  - If x ≠ x′, Lemma A‴ gives the contradiction.
  - Otherwise x = x′ ≠ x0, since |w∖x0| = 1, and Lemma B‴ applies.
- **Capture criterion with capacities, re-derived.**
  - The cut hits first exactly when s_x < (d−1)·m_v.
  - Box facets and cuts with d = 2 are at lattice distance 1.
  - Per-block complementation preserves the slack formula and (N′).

**Computer-assisted:**
- **Theorem 5.4.** Lemmas A‴ and B‴ hold for all 66 "relevant" specs with |E| ≤ 12: m ≥ 2, some c_j ≥ 2, and not m = 2 with a capacity-1 block.
  - About 4.4 M plus 0.24 M configurations.
  - Checked by z3, and by exact Fractions Farkas certificates.
- **Corollary 5.5.** Sparse paving SBO × any partition matroid with |E| ≤ 12 has a WUC on every face, hence affine ICP. The cases:
  - all capacities 1: Theorem W′;
  - m = 1: lemmaSS;
  - m = 2 with a capacity-1 block: Prop 1.1;
  - otherwise: Theorems 5.2 and 5.4.

  SBO enters only through (N′).

**My independent check** (`code/verify_ssproof/caps_check.py`). This uses an exact Fractions first-exit test over all inequalities, not the capture formula.
- **Method.** Random sparse codes of 6 relevant specs: (4:2,2:1,2:1), (4:2,4:2), (5:2,3:1,2:1), (6:3,2:1,2:1), (6:2,4:2), (4:2,3:1,3:1). For each, 25 instances × 20 interior points. At every point I took every min-slack x0 and every Lemma 5.1 pair (w,u).
- **Result.** **0 of 75,817 pairs had both w and u bad**, and a pair always existed.
- **Control.** In the non-relevant specs (5:2,2:1) and (7:3,2:1) both are bad in 708 and 280 pairs respectively, so the test detects failures.

**Still open:**
- **Conjecture C1:** Lemmas A‴ and B‴ for all relevant specs, i.e. target (2) for every |E|;
- general paving M1 with capacities;
- general SBO pairs.

## Conjecture C1 proved by hand: sparse paving SBO × any partition matroid, every |E| (caps2_REPORT.md)

**Lemmas A‴ and B‴ (proved, any size, no SBO; I checked every step).** Both follow from a single "sum inequality":
- A‴: s_x + s_{x′} ≥ (|w∖x|−1)m_w + (|u∖x′|−1)m_u;
- B‴: the same with x0 in place of x′, combined with s_{x0} ≤ s_x.

The ingredients:
- **Fact 0.** If w ∩ u = ∅ then m_w + m_u ≤ 1.
- **Block bounds.** In each block, the identity σ_j = b_j + Σ_A(1−p) + Σ_C p gives (I), and the definition of σ_j gives (III).
- **Basic estimate (★).** Summing (I) gives (δ−2)t + μ(E−1) + μ′(F−1) + M·G, with E, F ≥ 0 per block.

I re-derived (★) and each case:
- **A‴, easy cases:** E, F ≥ 1; G ≥ 2; or G ≥ 1 with E ≥ 1 or F ≥ 1.
- **A‴, G = 0:** this forces u = x or w = x′, both excluded.
- **A‴, G = 1 with E = F = 0:** using (III) in the block of the single element of A gives the bound (Σ_{j≠j0} c_j − 2)·t. It is ≥ 0 exactly in the relevant specs.
- **B‴:** since u ∩ x0 ⊆ {f}, F ≥ 1. Either E ≥ 1, or f ∈ A∩R so G ≥ 1.

**Consequence.** Lemma 5.1, Theorem 5.2 and Corollary 5.5 now hold for every |E|. **Sparse paving SBO × any partition matroid has a WUC on every face, hence affine ICP**, with no computer assistance needed. SBO enters only through (N′) on faces where every capacity is 1.

**My independent check** (`code/verify_ssproof/caps2_check.py`, exact Fractions, random configurations and points in ΠΔ):
- **Relevant specs:** (4:2,2:1,2:1), (4:2,4:2), (6:3,4:2,2:1), (6:2,3:1,3:1,2:1) and (8:4,6:3), with about 61,000 A‴ and 62,000 B‴ configurations. **0 violations** of the sum inequality.
- **Control:** in the non-relevant spec (5:2,2:1) the inequality fails on 2 of 79 exceptional configurations, and never on non-exceptional ones. In (7:3,2:1) it held on all 6 sampled exceptional configurations.
- **Exhaustive check by the agent:** all 215 relevant specs with |E| ≤ 14, about 282 M A‴ configurations.

**Still open:** general paving M1 with capacities (a side case), and general SBO pairs containing a non-gammoid matroid (the core).

## Core agent: the first proved family that contains an arbitrary non-gammoid (core_REPORT.md)

**Theorem SC (proved; I checked every step).** For **any** matroid M and any base H, every face of Q = conv(B(M) ∖ {H}) has a WUC, so affine ICP holds in every degree. Equivalently, (L_H, M) satisfies GR Question 1, where L_H is the sparse paving (laminar) matroid whose only circuit-hyperplane is H. M may be any non-gammoid: Vámos V8, its extensions, and so on.

Proof structure, re-derived:
- **Cap lemma.** B(M) ∩ {x(H) ≥ r−1} = conv(H ∪ N(H)). Cutting it off removes only H, and the cap facet is the root polytope of the bipartite exchange graph Γ_H.
- **Type-II faces** (faces of the cap facet) form a TU point configuration. A full-column-rank TU system with an integral right-hand side has an integral solution, so every affinely independent subset gives a saturated simplex.
- **Type-I faces:** take a fractional e. For e ∉ H, choose a vertex of the matroid split polytope D^P that minimises q0(H); for e ∈ H, one that minimises q1(H).
  - If the minimum is < r−1, that vertex lies in D^Q off the cap.
  - It has the same tangent spaces as the matroid faces, so it is good by Cor S1 (below).
- **Degenerate case** (no e has such a vertex). Then every base of M other than H avoiding e (e ∉ H), or containing e (e ∈ H), is adjacent to H. One basis exchange forces M to be a rank-2 matroid on 4 elements, up to loops and coloops: U(2,4), U(2,4) with one parallel pair, or U(1,2)⊕U(1,2). Q is then a lattice-height-1 square pyramid, a unimodular tetrahedron or a unimodular triangle; I checked all three lattices.

**Supporting results:**
- **Cor S1 (checked):** every split vertex of a matroid base polytope is good. Both sides' lattice duals are generated by block indicators of two partitions, i.e. the incidence matrix of a bipartite graph (TU), which is a forest at a vertex.
- **Prop S:** in the caps class (M1 sparse paving, M2 arbitrary), split index = [Z^β : ⟨φ(u)⟩]. I checked its structure but not the duality-lemma algebra in detail; the agent verified it on 21,658 bad joins.
- **Cor S2:** a bad split vertex there needs a cap-face side whose exchange graph is disconnected.

**My independent check** (`code/verify_ssproof/sc_check.py`). M ranged over V8, random sparse paving matroids, and partition-type matroids with loops. Using my own LP vertex finder and tight-row integer-kernel index on the pair (L_H, M), at 528 random interior points:
- **every point** had an element with an off-cap extremal vertex of index 1;
- **every** off-cap vertex found had index 1, as Cor S1 says;
- **Control:** for U(2,4), all 60 points are degenerate, exactly the square-pyramid case.

My first run reported spurious failures. Their cause was a non-linear LP perturbation that returned non-vertices; after the fix, 0 failures.

**Also from this report:**
- **Certified non-gammoids:** V8 is strictly SBO and Ingleton-violating, and 52 of 60 sampled extensions are SBO, some neither paving nor copaving.
- **Example A** is a gammoid pair: N* is transversal (the agent's check; I have not re-checked it).
- **Examples B and D:** status unknown.
- **Counterexample search:** 41 exact Lemma SS runs and 2 annealing searches on certified non-gammoid pairs found no failing element at all.
- **Conjecture AV is false on faces** (tiny-case witness).
- **Conjecture SS-conn** would give WUC/ICP for every (sparse paving SBO M1, SBO M2), with no gammoid condition. It has 2,391 sampled points and 0 misses, but the non-SBO controls also pass.

**Still open (the core):**
- SS-conn with several caps on both sides;
- pairs where neither matroid is sparse paving.

## SS-conn agent: reduction to Conjecture V, and the anatomy of bad vertices (ssconn_REPORT.md)

> **Correction (vconj report):** Conjecture V is **false** for SBO pairs, and even for a transversal × partition pair, where a WUC is a theorem. Theorem V stays true as an implication, but it cannot settle GR Question 1. See the last section.

The agent did not prove SS-conn for several caps and found no counterexample. It proved a cleaner reduction instead.

**Lemma G (proved; I checked it).** Let Q ⊆ P be 0/1 polytopes. A vertex of D^P_e(p) that lies in D^Q_e(p) is a vertex of D^Q_e(p), and index 1 for P implies index 1 for Q.
- *Proof.* The minimal faces satisfy G_i^Q ⊆ G_i^P, so T_i^Q ⊆ T_i^P.
- Then T_0^Q ∩ T_1^Q = 0.
- An integer y ∈ T_0^Q ⊕ T_1^Q splits integrally in T_0^P ⊕ T_1^P, and that decomposition is unique.

**Theorem V (proved; I checked it).** For **any** pair (M1, M2), Conjecture V implies a WUC on every face, hence affine ICP.
- **Conjecture V:** for every face G = B(N1) ∩ B(N2), every p ∈ relint G and some fractional e, one of the two matroid split polytopes D^{B(N_i)}_e(p) has a vertex inside the other.
- *Proof:* D^G = D^(1) ∩ D^(2). Such a vertex is good by Cor S1 plus Lemma G, and Theorem 1 finishes.
- This is a statement about two matroid split polytopes only, with no lattice index. Conjecture V for all SBO pairs would answer GR Question 1.

**Theorem SC, short proof (checked).** D^Q = D^P ∩ {q0(H) ≤ r−1} is non-empty. The vertex of D^P that minimises q0(H) lies in D^Q, so it is good by Lemma G. The degenerate U(2,4) case disappears.

**Prop B (caps class, at most one tight cap per side).** ind = |det(c_j(H_i))|, where:
- the c_j form an integral basis of Z = T(N0) ∩ T(N1);
- the H_i are the tight caps.

So a bad vertex is an edge or 2-face of D^P crossing a cap hyperplane at a non-unimodular slope. I did not check the algebra by hand; my exact-index check below agrees on 15,548 vertices.

**Agent's exact evidence:**
- **Main class:** 378 instances of (sparse paving SBO, SBO), all involving a non-gammoid (V8, V8 extensions, Vámos-type), with 2–4 caps and dimension 4–8. There were 0 SS-conn failures.
- **Point-free AV-closed:** holds in all 89 instances.
- **Controls:** 544 instances. Failures occur only when a non-SBO M1 contains the M(K₄) configuration; non-SBO M2 is harmless.
- **Conjecture 2C** (|X| = 2, min-max rule): 2694 of 2694 sampled (p, e).
- **Conjecture V:** holds at every exact hard witness of the hardest annealed general pairs.

**My independent check** (`code/verify_ssproof/ssconn_check.py`). Pairs: V8 × relabelled V8; V8 × random sparse paving SBO; random sparse paving SBO × relabelled V8. All pairs are strictly SBO and Q has dimension 7. Over 36 instances, 216 random interior points and 17,280 sampled vertices of D^Q:
- **Lemma G:** every vertex that is a vertex of a matroid split polytope (16,385) has index 1, with 0 failures.
- **Prop B:** the determinant formula matches the exact index on all 15,548 single-tight vertices (β = 0, 1, 2), with 0 mismatches.
- **Conjecture V** was witnessed at all 216 points. Bad (index-2) vertices do occur (62), and none is a matroid split vertex.
- **Control** (M(K₄) × opposite-edge pairs, centroid): all 60 vertices have index 2 and Conjecture V is not witnessed, as predicted.

**Status since then:** 2C is proved and V is refuted (next section). AV-closed for sparse paving SBO M1 is open. The general conjecture remains open.

## V agent: Conjecture V refuted, 2C proved, and gammoid covers (vconj_REPORT.md)

**Theorem 2C (proved; I checked every step).** Let N be any matroid, H and K bases with |H∩K| ≤ r−2, p ∈ conv(B(N)∖{H,K}), and e ∈ H∖K with 0 < p_e < 1. Then D^P_e(p) has a vertex satisfying both caps.
- *Proof idea.* Project D^P to (q0(K), q1(H)). If no vertex satisfies both caps, two neighbouring vertices of the lower-left chain violate one cap each, and both minimise some αx+βy with α, β > 0.
- At their midpoint, H occurs in q1 and K occurs in q0. One symmetric exchange between H and K, using h ∈ H∖K with h ≠ e, lowers both terms. That is a contradiction.
- **Consequence:** every face of conv(B(N)∖{H,K}) has a WUC, hence affine ICP, for **every** matroid N. This extends Theorem SC from one cap to two.

**Also proved (checked):** Prop. BL (when two caps on the same side can block an element) and Lemma D (a dominance rule for any number of caps).

**Theorem GC (proved, given GR Theorem 11 / TU-WUC; checked).** Call M *gammoid-covered* (GC) if B(M) is a union of polytopes B(G) with G a gammoid and bases(G) ⊆ bases(M). If M1 and M2 are both GC, every face of B(M1) ∩ B(M2) has a WUC, hence affine ICP.
- GC is preserved by minors, duals and direct sums.
- **The Vámos matroid V8 is GC**, by a hand proof with two gammoids. So every pair built from V8, its minors and dual, gammoids and direct sums is settled.
- Computer certificates cover 24 loopless one-element extensions of V8 (12 of them not sparse paving) and 40 random sparse paving matroids. I read the agent's verifier and re-ran it on V8 and all the extension certificates: every cover was confirmed and every half-cover control failed. I did not re-run it on the 40 random ones.
- **Not every SBO matroid is GC.** AG(2,3) is strictly SBO (my check) and not GC (Theorem A in the README).

**Consequence for earlier evidence.** The V8-type pairs used as non-gammoid test cases are mostly GC pairs, so they were easier than they looked. The 0-failure counts on them say little about the real core: **pairs containing an SBO matroid that is not GC**.

**Conjecture V is false (exact).** Two failing instances, both with M2 = six pairs {i, i+6}, n = 12, dimension 6:
- `code/vconj/vfail1.txt`: M1 strictly SBO, 359 bases, 19 common bases. Whether M1 is a gammoid is unknown.
- `code/vconj/vfail2.txt`: M1 transversal, 366 bases, 24 common bases.

**My independent check** (`code/verify_ssproof/vconj_check.py`). It lists all full-dimensional simplices of common bases containing p. Splitting them at e gives every vertex of D^Q_e(p), and I test each with exactly tight rank inequalities.
- At both points, for every e, none of the resulting points is a vertex of either matroid split polytope. **V fails.**
- p nevertheless lies in 154 of 326 (vfail1) and 230 of 386 (vfail2) simplices that are saturated. So WUC and ICP are **not** threatened there.
- M1 of vfail1 is strictly SBO, and M1 of vfail2 is the stated transversal matroid.
- Controls: V holds for U(3,6) × pairs and at random points of the same two pairs, and fails for M(K₄) × pairs.

**Open:**
- Lemma SS, WUC and ICP for pairs containing a non-GC SBO matroid. (Correction: ICP for rank ≤ 3, so also for AG(2,3), was already claimed in `../matroids/rank_three.md`. AG(2,3) is settled in the next section; the open range is rank and corank ≥ 4.)
- Three or more caps. Conjecture 3C says that with at most 3 caps and any N, every fractional e has an index-1 split vertex; it has only sampled evidence.
- The general conjecture.

## AG(2,3) agent: peeling rules, AG(2,3) × every rank-3 matroid, and an exact single-pair prover (ag23_REPORT.md)

**Prior status.** `../matroids/rank_three.md` (computer-assisted draft, checked internally only) already claims ICP for all SBO pairs of rank ≤ 3, and `../matroids/eight_elements.md` covers 8 elements. We overlooked this when we called AG(2,3) the smallest open case. **The open range is n ≥ 9 with rank and corank ≥ 4.** New below: WUC instead of ICP, no SBO assumption on N, and results inside the open range.

**Peeling (proved; I checked every step).** Let m be the smallest of the p_x and the non-zero slacks 1 − p(K) of parallel classes, attained by a functional f.
- **Rule 1:** if a common base v with f(v) = 1 satisfies all flat demands with weight m, remove m·v. The remainder lies in the face f = 0, and v can be added back to a saturated simplex without losing saturation.
- **Rule 2:** the same with a mixture λu + (m−λ)v, where a flat G that becomes tight separates u from v.
- **Rule 1′:** any common base v in the minimal face and any inequality g with slack 1 at v that is the first to become tight.
- **Lemma P:** if a rule applies at every non-vertex point with all p_x < 1, for the pair and its contractions, then every face has a WUC. Rank ≤ 2 always works.

**Theorem (computer-assisted).** For **every** rank-3 matroid N on the 9 points of AG(2,3), SBO or not, every face of B(AG(2,3)) ∩ B(N) has a WUC, hence affine ICP.
- Program A is exact and solver-free. It treats all 70,820,187 loopless labelled N (169,068 orbits), and all N on smaller supports. Program B (z3, N symbolic) gives the same result.
- One 5-point pair escapes the rules. It has 6 common bases, and all six of its full-dimensional simplices are unimodular (my check).

**What I checked.**
- I read Program A line by line. Its count 70,820,187 equals Σ_k S(9,k)(L(k) − 1), with S the Stirling numbers and L the numbers of labelled linear spaces.
- I re-ran it on supports of 4 to 7 points in full, on 2 of 6 parts for 8 points, and on 726 of the 169,068 orbits for 9 points. The M(K₄) control stops at 6 matroids, as reported. I did not repeat the full 9-point run and only read Program B's logs.

**Rank 4 and 5 (exact, one program, `peel.cpp`).** For a single pair it proves WUC at every real point of every face. 903 pairs were run and all proved, among them:
- C10 × C10 in all 35 labellings. C10 is the free coextension of AG(2,3) (n = 10, r = 4), strictly SBO and not gammoid-covered, so this family lies **inside the open range with a non-GC matroid on both sides**.
- C9 × C9 in all 180 labellings (n = 9, r = 4), and vfail1 and vfail2, where Conjecture V fails.

**My independent check** (`code/verify_ssproof/ag23_check.py`, sampling). It tests integer points in the parallelepipeds of **non-unimodular** simplices of common bases, where any failure must show up.
- 111,041 points on AG × AG, AG × random rank-3 N, C9 × C9, C10 × C10, the n = 10, r = 5 family, vfail1 and vfail2: **all covered** by an exactly verified saturated simplex.
- Control M(K₄) ⊕ U(1,3) × pairs ⊕ U(1,3): 4 of 4 points uncovered.
- C9, C10 and the rank-5 matroid are strictly SBO, and the double-coset counts 9, 35 and 180 are right.

**Correction: Conjecture Peel is false; see the next section.** Original text: **Conjecture Peel (open).** For SBO pairs, Rule 2 or Rule 1′ applies at every non-vertex point with all p_x < 1. This would settle GR Question 1. The fallback (an explicit simplex) was never used in the 903 runs. Conjecture V also had a clean record on fixed pairs before a joint search over pair and point broke it, so this one needs the same adversarial test before anyone relies on it.

## Peel agent: Conjecture Peel refuted, and what replaces it (peel_REPORT.md)

**Conjecture Peel is false (exact, confirmed by my own code).** The counterexample is a direct sum with n = 15, r = 7 and p = w/252, w = (108⁷, 7·(19,19,19,20,16,20,15,16)).
- *P7 part (rank 3):* M1 has lines 012 034 135 236 456, M2 has lines 013 245 236 146 056. Both are strictly SBO and are **not gammoids** (short proof with Mason's criterion; checked).
- *T8 part (rank 4):* a strictly SBO pair with 52 and 50 bases (masks in `code/peel/refute.py`).
- *Mechanism (proved; checked).* P7 has no Rule 1′ base, and no base can be removed there with weight above 5/14. Every Rule 1′ step of T8 needs more than 5/14. The smallest slack m = 5/12 comes from T8, where no two bases work for Rule 2. So the parts block each other.
- **WUC and ICP are not threatened:** p lies in an explicit saturated simplex of 13 common bases.

**Peel also fails** for a gammoid pair (where WUC is a theorem), for pairs with no common separator, and for a pair of connected matroids (free products, 2877 and 2817 bases; p is then on a facet). No failure is known at a relatively interior point of a connected pair.

**Question in `../matroids/rank_four.md`: the answer is no.** It asks whether, for connected pairs with n ≥ 8, every target strictly inside all facets has a single base whose removal ends on a facet of slack one. A connected strictly SBO pair with n = 9, r = 4 and p = (4,3,3,3,3,3,3,3,3)/7 has none. Rule 2 works there, and p lies in a saturated simplex.

**Proved (I checked every step):**
- **Lemma K.** Rule k\*: remove k common bases with positive weights so that the inequalities vanishing at the remainder have k×k minors with gcd 1. If some Rule k\* applies at every non-vertex point, every face has a WUC, hence affine ICP.
- **Theorem H.** The converse holds: a saturated simplex through p gives a Rule k\*. So with k unrestricted this only restates WUC. The useful question is a **bound on k**.
- **Theorem C1.** For any two matroids: if at most one non-tight flat is critical, Rule 1 applies.
- **Proposition C2.** With exactly two critical flats, Rule 1 or 2 applies, unless a Pareto edge between consecutive points has both coordinate differences ≥ 2.
- **Proposition C3.** Rank 3, f = x_e, no tight proper flat, exactly two critical flats, one line on each side: Rule 1 or 2 applies.
- C1–C3 do not use SBO, so they cannot settle the conjecture alone.

> **Gap in a side remark.** After C2 the report says that for SBO pairs "exactly one cycle moves π". The argument only shows that no swap lands strictly between π(u) and π(v). Swaps may land beyond them on the same edge line (for example moves 2D and −D with sum D), so the claim is unproved unless the edge has no further points of π(E). Nothing else uses it.

**Conjecture Peel 2\* (open).** For SBO pairs, some Rule k\* with k ≤ 2 applies at every non-vertex point. It implies WUC, so it would settle GR Question 1. No example needing k ≥ 3 is known, and no bound on k is proved. Evidence only:
- Nine 7-element pairs, all relatively interior points (z3, one program; I read the log only).
- 652 direct sums of two blocked parts, and short annealing runs, without failure (agent only).
- 1267 hard SBO pairs, n = 7 to 10: `peel.cpp` proves WUC for 1265 on all faces, one program. Two pairs with n = 10, r = 5 hit the node cap and are **undecided** (settled in the next section). I re-ran 60 random proved ones and got identical output, which tests reproducibility, not the program's correctness.

**My independent check** (`code/verify_ssproof/peel_check.py`, `peel_sbo.cpp`, `peel2_check.py`, with .out files; only the instance data is shared with the agent's code).
- No Rule 1′ base and no Rule 2 pair at the non-gammoid sum (1014 common bases, 598 eligible), the gammoid sum (1092, 644), both glued pairs (534 and 437) and the connected pair (1014 in the minimal face, 598 eligible).
- n = 9: no Rule 1′ base; Rule 2 applies for every minimising functional.
- All matroids pass base exchange and strict SBO over all pairs of bases, including the two large free products. Planted failures and M(K₄) are caught.
- The listed simplices contain p and have index 1 (not re-checked for the connected pair, whose minimal face is the direct sum).
- **New: Peel 2\* holds at the refuting points themselves.** It applies for about 44% of 40,000 random base pairs at each of the three n = 15 points, and for 1450 of 2211 pairs at the n = 9 point. The M(K₄) control has none.

**Not done:** a second exact program for C10 × C10.

## Peel2 agent: the two undecided pairs settled, Peel 2* not broken, and Property T (peel2_REPORT.md)

**The two undecided pairs are settled (exact, two programs).** Both (10,5) pairs (lines 87 and 990 of `code/peel/pairs1267.txt`, counting from 1) have a WUC on every face, hence affine ICP.
- Each contains a certified non-gammoid, so both are inside the open core. All four matroids are strictly SBO.
- Program 1 is `peel.cpp` with the work split up; the old failure was only its global node budget. Program 2 (`code/peel2/allf.py`, z3) shares no code with it and also proves κ(p) ≤ 2 at every non-vertex point of every face.

**Peel 2\* was not broken, and is not proved.** Here κ(p) is the least k for which a Rule k\* applies. No point with κ ≥ 3 is known.

**Property T.** Let m be the smallest positive slack at p over all flats, and 0 < μ ≤ m. W(p,μ) is the set of t for which some common bases u, v can be removed with weights tμ and (1−t)μ. A value t in (0,1) is *odd* if this can be done with some inequality g becoming tight and |g(u) − g(v)| = 1. T says: every t₀ ∈ [0,1/2] lies in W, or some odd t₁ satisfies t₀ < t₁ ≤ 1/2. T_f is the same at μ = m with bases satisfying f(v) = 1, where f attains m.

**Proved (I checked every step):**
- **Proposition A.** T_f at p gives κ(p) ≤ 2.
- **Theorem D (any matroids).** T and T_f pass to direct sums. So parts with Property T cannot block each other the way they did for Conjecture Peel.
- **Theorem N (any two matroids).** If at most 1/μ inequalities are critical at level μ, one base can be removed with weight μ. That base need not satisfy f(v) = 1, so this feeds T, not Rule 1′.
- **Theorem I (uses SBO).** If w ∈ NQ is integral and has an inequality with slack 1, one base can be removed from w with slack 1. The proof decomposes w into N common bases (Davies–McDiarmid; the proof in the report is complete).
- **Corollary I4 (uses SBO, any rank).** If Np is integral for some N ≤ 4, p lies in a saturated simplex of common bases.
- **Proposition E (uses SBO).** If a suitable integral point near p/m exists, two bases can be removed with weight m/2 each. Its existence was only sampled.

> **What I4 does not add.** `../README.md` already claims affine ICP for all SBO pairs through degree 11 (draft, checked internally), and it already contains the argument of Theorem I (slack one gives an integer endpoint). So I4 gives nothing new for ICP. New is only the stronger conclusion, a *saturated* simplex. The agent did not mention this.

**Computer-assisted (one program each unless stated):**
- T and T_f on all faces for the nine P7-type pairs, the gammoid P7 pair and the T8 pair. With Theorem D: κ ≤ 2 at every non-vertex point of every direct sum of copies of these. These parts include the ones that refuted Conjecture Peel.
- T and T_f at relatively interior points for all 1267 hard pairs, C9 × C9 in all 180 labellings, and AG(2,3) × 9 matroids.
- In 1123 of the 1267 pairs one base always suffices there, so **only 144 are real tests**. For those 144, `allf.py` proves WUC and κ ≤ 2 on all faces, a second proof next to `peel.cpp`.
- n = 6, rank 3: of 30,289 pairs, SBO or not, the t₀ = 0 case fails only for M(K₄) × opposite pairs.

> **Correction (convt report):** Conjecture T is **false**. T_f fails for a gammoid pair with n = 12, r = 6, and for a pair of non-gammoids with n = 20. The half called T (all common bases) is not refuted. See the next section.

**Conjecture T (false as stated).** T and T_f hold at every non-vertex point for SBO pairs. It implies Peel 2\*, WUC and GR Question 1. It is a better induction statement than κ ≤ 2, because it is known to survive direct sums. Evidence only: rank ≤ 5, n ≤ 10 (12 in a few runs), mostly relatively interior points.

**My independent check** (`code/verify_ssproof/t_check.py`, `peel2_misc.py`, with .out files).
- I read `allf.py`, `lev.py`, `tee.py` and `allt.py`: each added clause is the exact negation of one rule instance, and z3's "unknown" is never counted as proved. The split run of `peel.cpp` covers all 113,372 and 132,047 strata.
- I re-ran 85 of the 593 z3 queries for the two pairs (all proved), and `allt.py` on P7, T8 and M(K₄) (same results). I did not repeat the full runs.
- My own T-tester uses no z3 and none of the agent's code. On the 144 hard pairs it tested 21,104 points, 1,917 of them blocked (no single base works). T and T_f held every time. The M(K₄) control fails.
- On the two settled pairs and the C9 and AG families, none of my 28,245 points was blocked, so those runs say little about T.
- All 336 matroids given to `allf.py`, and the four of the settled pairs, are strictly SBO. The line counts behind both non-gammoid certificates are right.

**Where a proof is stuck.** Every blocked SBO point found has 2 < 1/m < 3 and many critical flats. SBO is used so far only for integral points; the gap is passing from an integral point near p/m to p itself.

## convt agent: Conjecture T is false; the weaker Property S′; saturated simplices for N ≤ 6 (convt_REPORT.md)

**Conjecture T is false as stated: its part T_f fails (exact; the agent's two programs and mine).**
- **Pair F12**, n = 12, r = 6. M1 is transversal on six coordinate points a, b, c, d, e, g: elements 0,1,2,3,10,11 are these points, and 4, 6, 8, 5, 7, 9 are generic on ab, cd, dg, bde, ace, bcg. M2 is the partition into pairs {i, i+6}.
- **Point** p = (35,29,36,33,29,29,29,35,28,31,35,35)/64. The smallest slack is m = 28/64, attained only by f = x₈.
- **Why it fails:** no single base containing 8 can be removed with weight m. Exactly 9 unordered pairs of such bases can, and every tight inequality at the ends of their windows changes by 2 or more, so there is no odd point.
- **Non-gammoid version:** add the Vámos matroid to both sides, at the point (p, ½·1), n = 20, r = 10. Both matroids are then non-gammoids and T_f still fails (75,456 ordered feasible pairs, none odd). The Vámos part is only a bystander. **No connected non-gammoid failure is known.**
- **WUC and ICP are not threatened.** At p one base, {0,1,2,3,10,11}, can be removed with weight 29/64 by Rule 1′, and p lies in a saturated simplex (the simplex is from the agent). F12 is a gammoid pair, where a WUC is a theorem.
- **Cause:** T_f looks only at the *smallest* slack. Here the second smallest slack works.

**Also refuted (exact, two agent programs and mine):** for an SBO matroid and a partition into pairs, Rule 1′ need not apply. Eight gammoid examples with n = 14, r = 7; in five of them no base can be removed even with weight m. Rule 2\* works at all eight (agent); my S′ test below also gives κ ≤ 2 there.

**Property S′.** For *some* inequality f with level μ = f(p) < 1, not necessarily the smallest slack, T_f holds at level μ, and T holds at every level μ′ ≤ μ. Inequalities now include 1 − x_e and all subsets, not only flats.
- **Theorem S (proved, any two matroids; I checked every step).** S′ at p implies κ(p) ≤ 2. S′ passes to direct sums, duals, and the minors that arise when some p_e is 0 or 1. So S′ at all non-vertex points gives Peel 2\* and WUC.
- **Conjecture S′ (open).** S′ holds at every non-vertex point for SBO pairs. It is weaker than Conjecture T read at all levels μ ≤ m(p). Evidence is sampling only, see below.

**Corollary I6 (computer-assisted proof; uses SBO).** For every SBO pair, in every rank and including non-gammoids: if Np is integral for some N ≤ 6, then p lies in a saturated simplex of common bases. This was N ≤ 4 before.
- *Idea.* Write Np as a sum of N common bases. If they do not already span a saturated simplex, some fractional combination of them is again an integral point of a dilate. SBO splits it into new common bases, which replace some old ones. The certificates are finite lists of such steps (3, 7 and 22 states for N = 4, 5, 6) that always end in a saturated simplex.
- *Where M(K₄) breaks it:* the splitting step is false there, and all three certificates are rejected without that step.
- **N = 7 is open.** The search runs into cycles. That is not a counterexample, since it assumes the worst splitting every time.
- For ICP alone this is weaker than the degree-11 claim in `../README.md`. New is the *saturated* simplex. A version for **all** N would give WUC at every rational point, and so affine ICP for all SBO pairs.

**My independent check** (`code/verify_ssproof/convt_check.py`, `i6_check.py`, with .out files; only instance data is shared with the agent's code).
- F12: same 9 pairs and windows over all 2¹² subsets, no odd point, m attained by one function. The n = 20 sum gives the same 75,456 pairs and no odd one, so it now has two programs. Vámos and M1 are strictly SBO. The M(K₄) control fails and the P7 centroid passes.
- n = 14: no Rule 1′ base in any of the eight; no base removable at weight m in exactly five.
- S′ has a second program now. It held at 432 points near the hard points of the 144 hard pairs (289 of them blocked), at the eight n = 14 points, and at F12. Lower levels were sampled. None of these 432 points separates S′ from T_f, so this is weak evidence.
- Certificates for I6: I read the agent's checker and wrote my own; both accept N = 4, 5, 6. Of 40 planted errors, 38 were rejected and the other two were valid changes. An exhaustive search found a saturated simplex at all 4,452 random integral points with N = 5, 6 (168 hard pairs, the two (10,5) pairs, F12). On M(K₄) × pairs it failed at 103 of 300.
- **Not repeated:** the agent's annealing runs, its three further failing points (`f4.txt`), the second N = 5 derivation, and its S′ runs.

**Still missing:** a proof of S′, of T over all bases, or of any bound on κ for general SBO pairs. Conjectures V, Peel and T were all refuted, each time already by gammoid pairs, where a WUC is a theorem. So a refutation of such a rule says little about the main conjecture, and S′ should be attacked on gammoid pairs with n = 12 to 16 before anyone tries to prove it.

### Limit of the method behind Corollary I6 (my own check, exact)

The proof of I6 uses only two facts: vertices are 0/1 vectors, and integral points of dQ are sums of d vertices (IDP). It therefore holds for every 0/1 polytope with IDP. **For that class the statement is false at N = 10.**
- Example: the 0/1 form of the ten-vertex polytope of Bruns, Gubeladze, Henk, Martin and Weismantel (`../higher/binary_obstruction.py`). It has IDP and dimension 5, and it is not a common-base polytope.
- At w = (6,5,4,4,4), N = 10, exactly 25 affinely independent vertex sets contain w/10 in their hull. None is saturated (indices 2 and 3). Five have integral weights, so ICP still holds there. At N = 20 ICP fails as well.
- For N ≤ 9 every integral point of this polytope lies in a unimodular simplex.

So the certificate method can reach N = 9 at most. A proof for all N must use more of the matroid structure than IDP, for example integrality of box slices or the SBO exchange cycles between two common bases. The same holds for the degree-11 method, whose limit for ICP lies below degree 20. Program: `code/verify_ssproof/idp_limit.py`, with .out file.

## alln agent: weak unimodular covers on all faces of dimension ≤ 6; balanced splits; at most four bases (alln_REPORT.md)

**Theorem D6 (computer-assisted; the finite part has two independent checkers, the agent's and mine).** Let Q be the common-base polytope of two matroids and let it have IDP, as it does for every SBO pair. Then every face of Q of dimension ≤ 6 has a WUC. So affine ICP holds in **every degree** at every point whose minimal face has dimension ≤ 6.
- *New compared with earlier results:* for ICP in all degrees the limit was dimension 5, with dimension 6 only through degree 15 (`../README.md`, draft). For a WUC it was dimension 4. **A counterexample to the conjecture now needs a face of dimension ≥ 7.**
- *Proof.* A cotree chart turns a face into a full-dimensional 0/1 polytope P in {0,1}^D. Two facts about P are used: IDP, and Lemma H. A finite check then shows that every non-unimodular simplex of P is covered by unimodular ones. There are 1, 4, 75 and 3,913 classes of such simplices for D = 3, 4, 5, 6.

**Lemma H (proved, any two matroids, every dimension; I checked it).** If a supporting hyperplane of P has primitive normal a with support I, and the face it cuts out projects to codimension 1 in R^I, then all entries of a are 0 or ±1.
- *Reason:* the direction space of a face is the circulation space of a graph. Projecting to I contracts edges, and codimension 1 leaves a single cut, whose vector has entries 0, ±1.
- **This is the matroid property that the ten-vertex polytope lacks** (it has a normal with entry 2). IDP alone leaves 27 of the 75 classes open at D = 5, as it must. M(K₄) × opposite pairs already fails IDP.

**Theorem BD (proved by hand, uses SBO, every rank; I checked every step).** For an SBO pair and integral y ∈ dqQ, y is a sum of q integral points z_j of dQ with every z_j(e) equal to ⌊y(e)/q⌋ or ⌈y(e)/q⌉.
- *Proof idea:* the SBO bijections of both matroids form one network, the flow ½ on every exchange arc is feasible, so an integral flow exists.
- The ten-vertex polytope lacks this as well: 12 of the 620 integral points of 4P have no balanced split. BD is not known to imply a WUC.

**Theorem B4 (proved by hand, needs IDP only in degree 2; I checked every step).** Every point of a simplex with at most 4 common bases lies in a saturated simplex, in any rank and dimension.

**Consequences of D6.** WUC and affine ICP in all degrees hold for:
- every SBO pair with dim Q ≤ 6;
- every SBO matroid of corank ≤ 6, in any rank, with any partition matroid whose blocks have capacity 1; also the duals, and direct sums of all these pairs.

> **Correction of the report's example (mine).** The report uses Vámos ⊕ U_{k,k+2} to get non-gammoids in every rank. The theorem applies, but the direct sum gives one more equation, so dim Q ≤ 5 there, where ICP was already claimed. A better example is the **truncation of Vámos ⊕ U_{k,k+1}** (k ≥ 1): connected, rank k + 3, corank 6, and a non-gammoid, because Vámos is a minor. With partitions into rank-many blocks it does reach dimension 6 (k = 1, 2, 3 tested).
> *Truncation keeps SBO:* let I, J be bases of the truncation, extend them to bases I+a, J+b, and take an SBO bijection σ with σ(a) = j and σ(i) = b. Sending i to j, and otherwise using σ, works for I, J. If σ(a) = b, restrict σ.

**Not settled.** The conjecture for faces of dimension ≥ 7. N = 7 for a saturated simplex: by D6 and B4 only points with minimal face of dimension ≥ 7 that are no combination of ≤ 4 bases remain. The smallest open pattern is 2a+b+c+d+e = 3(u₁+u₂). N = 8, 9 were not tried. Property S′ got only very short new runs, without a failure.

**Conjecture C (open).** Every common-base polytope with IDP has a WUC. It would settle the whole conjecture. True for dimension ≤ 6 by D6.

**My independent check** (`code/verify_ssproof/d6_check.cpp`, `alln_check.py`, with .out files).
- My checker for D6 shares no code with the agent's two programs and tests completeness differently: the orbits of the 3,913 classes contain 14,384,041 simplices through 0, exactly my own count of the non-unimodular ones, none missing. All 3,913 trees are accepted. It rejects all 24 planted errors and the D = 5 certificate without the hyperplane move.
- D6 on SBO pairs, without the chart: 8,009 points on faces of dimension 4 to 6 of the 144 hard pairs, 979 of them not trivial, all covered. For the corrected Vámos examples (n = 10, 11, 12): 2,280 points, 274 not trivial, all covered.
- BD: 20,736 points, 6,327 with an unbalanced first split, no failure. My count for the ten-vertex polytope is also 12 of 620.
- B4: 664 index-2 quadruples (640 in pairs with dim Q > 6) and all 12,128 of their degree-2 splits, no failure.
- Controls: the ten-vertex polytope at N = 10 and M(K₄) × pairs at its centre are not covered, as they should be.
- **Not repeated:** the agent's N = 7 searches and its S′ runs. The agent's claim that D = 7 has about 1.5 million classes is an estimate.

## ngam agent: product separations, a reduction theorem, and new non-gammoid classes (ngam_REPORT.md)

**Definition.** E = E1 ⊔ E2 is a *product separation* of M if bases B, B′ with |B∩E1| = |B′∩E1| always give a base (B∩E1) ∪ (B′∩E2). Examples: direct sums, truncations of direct sums, 2-sums, a pair of clones, partition matroids with at most one block crossing.

**Theorem U (proved by hand, any two matroids; I checked every step).** If E1 is a product separation of both M1 and M2, a WUC [ICP in every degree] for (M1,M2) follows from the same for the pieces. The pieces are minors of M1 and M2 on E1+e and E2+e.
- *Proof idea:* only the two levels around p(E1) are needed (Edmonds' intersection theorem), so one binary coordinate e records the level. Saturated simplices on the two sides are matched greedily within each level. The matched pairs form a forest, and peeling leaves shows that the glued simplex is again saturated.
- *Earlier work:* `../higher/dimension_five.md` already glued ICP along one binary coordinate. New here are the reduction from many levels to two, the WUC version, and that the pieces are minors.

**Corollary U3 (proved).** An SBO counterexample with |E| minimal has no common product separation with both sides of size ≥ 2. So no two elements are clones in both matroids.

**Theorem U5 (gluing proved; base cases computer-assisted).** T_r(⊕A_s ⊕ G) × T_r(⊕B_s ⊕ G′) has a WUC for every r and all gammoids G, G′, where each (A_s,B_s) is (AG(2,3), any relabelling), the P7 pair of peel_REPORT, or one of 40 hard rank-4 pairs. This contains connected, strictly SBO, non-gammoid, non-paving pairs with unbounded rank, corank and dim Q. Smallest example: T_4(AG ⊕ U_{2,3}) on both sides, n = 12, dim Q = 11.
- *Programs:* the AG(2,3) cases, P7 and the rank-3 pieces of the 40 pairs have two independent ones; the rank-4 pieces of the 40 pairs have one (`peelp.cpp`).

**Corollary U4 (proved, but it rests on the draft `../matroids/rank_three.md`).** ICP in every degree for common truncations of direct sums of SBO pairs of rank ≤ 3.

**Exact, pair by pair.** 245 more certified non-gammoid pairs with no common product separation and dim Q ≥ 7 have a WUC at all points (n up to 14, rank up to 8). One program; a second one confirmed only one of them.

**Property S′: still open.** It held at 5,860 points of the 40 hard pairs where no single base can be removed by Rule 1′; lower levels were only sampled. On most larger pairs the search never reached such a point, so S′ was not really tested there.

**Not settled.** SBO pairs with a non-gammoid, no common product separation, and a face of dimension ≥ 7. The star 2a+b+c+d+e = 3(u₁+u₂) is not closed. The report explains why exchanging along the SBO bijections of just two bases does not close it. Undecided pairs: one time-out and 74 not run in family G2; one time-out and 8 not run at rank 8.

**My checks.**
- Hand proofs of U1, U2, Theorem U, U3 to U6: read line by line, no gap found. U4 and U6(ii) inherit whatever their cited inputs assume.
- `code/verify_ssproof/ngam_check.py` (own code, no LP, no shared modules): on 95 random pairs of truncated sums, all 596 pieces are matroids and all 149 glued simplices are saturated simplices of common bases with the right weights.
- Re-run with the agent's programs: the AG(2,3) and P7 base cases, the 125 glued points, the example facts, and the SBO test of all 720 matroids of G1, G2, G4 and the 40 hard pairs. All agree. The prover rejects M(K₄) × opposite pairs, as it must.
- Re-run of the 325 exact cover proofs (G1, G2, G4, free extensions of the 40 hard pairs) with the same program: all WUC-PROVED, with counters identical to the agent's logs.
- Second program (z3, `code/peel2/allf.py`, no shared code) on base cases that had only one: it proves the P7 piece and all 40 rank-3 pieces of the hard pairs, and rejects M(K₄) × pairs. The 40 rank-4 pieces are too slow for it: 8 were started, none finished within the time allowed (at most 250 s).
- **Not repeated:** the agent's z3 runs on AG(2,3), the S′ attack, and the sampled WUC points.

## onesided agent: one-sided separations, splitting base polytopes, and a smaller core (onesided_REPORT.md)

**Lemma 1 (proved).** Let k lie strictly between the smallest and largest value of |B∩S|. The hyperplane x(S) = k cuts B(M) into two matroid base polytopes iff the bases with |B∩S| = k form a product. If both halves have a WUC with M2, so does M.

**Theorem 2 (proved, any matroid M, any S).** The bases with |B∩S| ≤ 1 have a WUC.
- *Proof idea:* at a vertex of the fibre the face directions of the pieces form a direct sum. Each is generated by differences e_a − e_b, so the sum is a saturated lattice and the pieces glue.

**Theorem 3 (proved, any M2).** Relaxing a hyperplane whose r-subsets are all circuits keeps WUC and ICP: the relaxed polytope is the old one plus a cell covered by Theorem 2.

**Theorem 5 (proved, any two matroids).** Let E1 | E2 be a product separation of M1, and let M2 be a direct sum whose crossing summands each have it. Let t summands cross at a fractional level, and let s be the sum of the fractional parts. If s ≤ 1 or s ≥ t−1 (always true for t ≤ 2), WUC and ICP follow from pieces that are SBO if M1, M2 are.
- *Why:* then the possible crossing states are affinely independent, so both sides give each state the same weight and the matching of Theorem U works.
- *Where it stops:* for t = 3 and 1 < s < 2 the six states are the vertices of an octahedron, and the two sides may weight them differently. Lemma 6 (proved) shows that the two sets of possible weights always intersect. It does not give saturated simplices with equal weights.

**Theorem 7 (proved).** Let (M1,M2) be an SBO counterexample with |E|, then the number of bases, minimal. Then:
- no level split of either matroid has two SBO halves ("split-rigid");
- every product separation of either matroid is a direct sum or a 2-sum;
- clones are parallel or in series;
- there is no free or cofree element, and neither matroid is a truncation of an SBO matroid (exceptions: U_{m,m+1}, U_{1,m+1} with parallel or series classes);
- if M2 is a partition matroid with capacity-1 blocks, every product separation of M1 with both sides of size ≥ 3 is crossed by at least three blocks.

> **Consequence for earlier tests.** All pairs of the families G1 and G2 of the ngam section contain a matroid that is excluded here. Those tests were therefore not on the core of the problem.

**Theorem 8 (gluing proved; AG(2,3) pieces computer-assisted).** WUC, hence ICP in every degree, for 2-sums along trees and for truncated sums of AG(2,3) (at most two tree edges), SBO matroids of small corank and gammoids, against capacity-1 partition matroids with at most two blocks crossing each separation. Rank, corank and dim Q are unbounded.
- *Example X1:* AG(2,3) ⊕₂ AG(2,3) × partition, n = 16, r = 5, dim Q = 11: SBO, M1 connected, non-gammoid, no common product separation.
- *Programs:* pieces with one tree edge have two programs or follow from D6. Nodes with one parallel and one series pair (3,780 pairs) have one.

**Refuted.** For t ≥ 3, replacing the other side by a uniform matroid is not enough in general: a pair on 8 elements (not SBO) fails IDP although both pieces have a WUC. **Conjecture M** (allow every matroid on the t+1 connecting elements) is open; only its IDP analogue was sampled.

**Exact, pair by pair (one program).** 232 pairs with both matroids split-rigid, no common separation, a certified non-gammoid, dim Q 7 to 12: 222 have a WUC at all points, 10 timed out and are undecided.

**Not settled.** (1) Separations crossed by three or more blocks with 1 < s < t−1. (2) Split-rigid pairs with no product separation at all.

**My checks.**
- All hand proofs read line by line, including Lemma 4a (principal extensions keep SBO); no gap found.
- `code/verify_ssproof/onesided_check.py` (own code): 150 points for Theorem 2, 60 for Theorem 3, 300 glued simplices for Theorem 5 (77 with two and 3 with three crossing blocks). All correct.
- `code/verify_ssproof/ag_piece_count.py`: a Burnside count gives the same number of AG(2,3) pieces as the agent's lists in the eight kinds used in Theorem 8, 8,626 pairs in total.
- Re-run with the agent's programs, all agree: the random tests of Lemma 1 and Theorems 2 to 4, the 80 glued points on X1 to X4, their exact facts, the n = 8 refutation, the SBO test of all 464 matroids of the 232 pairs, and the M(K₄) controls, which are rejected.
- Re-run of the 8,924 exact cover proofs (all pieces of Theorem 8 and X4, and the 222 pairs) with the same program (`peelp.cpp`): all WUC-PROVED.
- **Not repeated:** the z3 runs, the sampling for Conjecture M, the count of G1/G2 pairs with split-rigid matroids, and the 10 time-outs.

## Three crossing blocks and two rank-three summands (oct_REPORT.md)

**PROVED, exact example.** Equal state weights for two independent side supports can fail at t = 3, s = 3/2. In [the example](subagents/oct_REPORT.md) one side forces a corner of the triangle and the other excludes all corners. The checker in `code/oct/state.py` finds 7 and 3 saturated distributions, none shared, and verifies a global saturated simplex. Conjecture M and the general problem remain open.

**Theorem O and Corollary O2 (computer-assisted).** The direct sum and the 2-sum of any two simple rank-three sparse paving SBO matroids have a WUC against every capacity-one partition of matching rank. In particular two affine planes now allow **all** partitions. Restore the glue points as one more block and work directly with the six blocks. At a lightest element of mass m, removing mass m needs control only of triples with slack below 2m. One competing triple in each summand is handled by hand. A summand with two competing triples reduces to a seven-point configuration, and the other summand can be encoded by groups inside blocks even if its size is unbounded. [Proof and limits](subagents/oct_REPORT.md) · [Code](code/oct/README.md).

**Verification.** Z3 and cvc5 returned UNSAT in each of six cases, using one encoding. This settles MS-AG 4, 5 and 10 (five, four and three crossing blocks respectively). The previous sample now has 225 of 232 pairs covered. The seven RR timeouts and the general SBO problem remain open.

## Arbitrarily long rank-three lines (long_REPORT.md)

**Theorem L (computer-assisted).** Two simple rank-three SBO summands, by direct sum or 2-sum, admit WUC against any capacity-one partition of equal rank. A blocked choice from three distinct blocks lies on one noncritical line, so its total mass is bounded even when each block offers many points. Two critical lines leave two points outside their union after reductions. Three force the seven-point configuration of Theorem O. Z3 and cvc5 agree on the eight new systems using the same encoding. [Proof](subagents/long_REPORT.md) · [Code](code/long/README.md).

**Cut lemma (proved).** For direct summands separated by two crossing blocks, if each side takes one crossing element, merge the local portions into one block per side. Glue opposite choices by a forest. Extreme counts give products. This allows recursive cuts down to the two-summand theorem without enlarging the summands. The 26-point example has a four-point line and two affine planes. All 1,068 bases are recovered exactly. General cross-block parallel classes and cuts without this structure remain open.

## Rank-three summands meeting four blocks (four_REPORT.md)

**PROVED.** A rank-three SBO summand meeting four blocks skips exactly one. Represent the skipped block by a required matching vertex on that side and merge the outside portions on the other. The skip probabilities agree by the block equations. The remaining summands need no new elements. Arbitrary parallel copies are allowed in the removed summand. This can be iterated with the previous cut rules. [Proof](subagents/four_REPORT.md) · [Exact check](code/four/README.md). The example has cuts with 4, 7 and 7 crossing blocks and 1,349 common bases. A summand meeting five blocks would skip two, so this reduction by itself does not cover it.

## Cutting a gammoid by rank (onechoice_REPORT.md)

**Theorem H1 (proved).** For M a direct sum of SBO matroids of rank or corank at most three against a gammoid G of equal rank, recursively split the summands. At each split one child C must have r_G(C) ≤ r_M(C)+1 or the analogous inequality on E−C. Gammoid leaves are allowed too. Hall deficiency gives a matching cut with zero or one incoming edge. Label that edge by its endpoint and discard labels without opposite witnesses. This ensures unrestricted full matchings on either child extend to the parent, so later cuts can use the original rank bounds. The single-leaf proof uses the hand argument through six ports.

For a partition this allows any number of rank-three summands with two internal blocks and one arbitrary rank-three summand. In the 27-point example all three cuts have five crossing blocks. The partition and transversal examples give 1,190 and 13,848 common bases respectively. [Proof and limitations](subagents/onechoice_REPORT.md) · [Checks](code/onechoice/README.md).

## Arbitrary parallel classes in both rank-three summands (multi_REPORT.md)

**Theorem R (computer-assisted).** Direct sums and 2-sums of two arbitrary rank-three SBO matroids against capacity-one partitions have WUC. Prescribe a minimum bit, either inclusion of an edge or omission of an entire class. The grouped tables distinguish two cells offering only the same port from cells admitting distinct representatives. Blocked patterns then determine lines in the simplification. With two critical lines, each outside point has at most one line meeting both arms. With at least three, the simplification is the seven-point P. All 18 cases were UNSAT in Z3 and cvc5 with one encoding. [Proof](subagents/multi_REPORT.md) · [Code](code/multi/README.md).

The example with five crossing blocks and separated copies in both planes has 874 common bases and dimension 19. One can now stop the four-block and two-crossing-block reductions at any two rank-three summands provided the remaining partner is a capacity-one partition. Theorem TN below extends this to arbitrary matching graphs.

## Gammoid attachments to both partners (opposite_REPORT.md)

**Theorem H2 (proved).** Let X,Y be the retained ground sets of two SBO cores of rank three with gammoid attachments by 2-sum, one on each side of the common-base problem. If the gammoid ranks are equal and at least 3+|E−(X ∪ Y)|, the pair has WUC. The [full statement](subagents/opposite_REPORT.md) includes corank at most three and another orientation of the rank bound. Reflect one gammoid graph and leave the first core and the dual of the second as ports. H1 splits the graph, and a fibre vertex recovers saturation after projection. This covers two connected rank-six non-gammoids in the [exact example](code/opposite/README.md), with 3,649 common bases, dimension 16 and no common product separation. Theorem TF below removes this bound.

## Two rank-three port summands in an arbitrary matching graph

**Theorem TN (COMPUTER-ASSISTED).** [Proof](subagents/twonet_REPORT.md) · [Verification](code/twonet/README.md). Two rank-three SBO summands have WUC against any gammoid of matching rank. Short integral slack representations and alternating paths bound the possible line counts. A removal can use three matchings. All 15 systems passed Z3 and cvc5 on one encoding. H1 can now stop at pairs of rank-three summands. For three, one passing cut suffices. Refining a partition at the target also covers arbitrary capacities if at most three blocks cross a summand, including a three-plane example with 40,824 common bases. In a minimal failure with three rank-three port summands all three must have critical lines. Unrestricted triples and general SBO pairs remain open.

## Two cores on either side of the graph

**Theorem TF (COMPUTER-ASSISTED).** [Proof](subagents/facing_REPORT.md) · [Verification](code/facing/README.md). Two SBO port summands of rank or corank at most three, in any orientation, suffice for WUC with arbitrary additional gammoid summands. This extends the two-summand stopping rule of H1 to mixed pairs and removes the numerical assumptions of H2. Opposite orientations use the same count systems as TN, with D6 for a seven-path case. The independent D6 checker accepted all 3,913 classes again. An 18-element example has two connected non-gammoids, no common product separation and 5,136 common bases. Its unrestricted counts range from one to five. Three arbitrary cores and the general SBO question remain open.

## Three active rank-three port summands

**Theorem T3 (COMPUTER-ASSISTED).** [Proof](subagents/trinet_REPORT.md) · [Verification](code/trinet/README.md). In a minimal failure with three arbitrary rank-three SBO summands in a matching graph, all three must be active and at least one must have multiple critical lines. A weighted inequality for one flat per summand works in arbitrary rank under a crossing-slack hypothesis. For three single critical lines a 27-row test checked by Z3 and cvc5 forces three extremal rows and a missing intermediate count. Strong exchanges then force incompatible class weights. This restricts a minimal failure because the residual point can change the critical lines. The multiple-line cases and the general SBO question remain open.

## Four critical lines in three summands

**Theorem T4 (COMPUTER-ASSISTED).** [Proof](subagents/double_REPORT.md) · [Verification](code/double/README.md). In a minimal three-summand failure with four critical lines the two single-line demands must sum to strictly less than two. The proof accounts for one further crossing line in the weighted inequality. Z3 and cvc5 checked the same 72-row system. A further [step comparison](subagents/double_REPORT.md#5-excluding-a-surviving-table) rules out a four-row table below the threshold. The full smaller-sum regime, more critical lines and general SBO pairs remain open.

## Theorem J — Recovering state weights before coupling

**PROVED.** [Full proof](subagents/histogram_REPORT.md) · [Checks](code/histogram/README.md). With conditional choices given by independent matroid base families, private rank inequalities characterize the possible state weights exactly. Integral recovery on a supporting face suffices for WUC by forest elimination within the private sums and then within the couplings. For fixed-size subsets of four labels with each factor seeing at most three, the only nontrivial case reduces to edge weights of known degrees and total with individual bounds. This gives affine ICP for arbitrary matroids M,N admitting a partition X,Y,T with Y interchangeable in M, X interchangeable in N and |T| ≤ 2.

**EXACT.** A rank-six connected non-gammoid SBO pair has 1,349 common bases, dimension 13 and no shared product cut. At degree six there are seven and three saturated local state distributions and no common one. Even a degree-903 interior point admits no matching independent local representations. Both points have explicit saturated global supports. Section 5 extends the construction to rank 6+t and corank 8+t. The example refutes independent local matching only. Unrestricted SBO pairs remain open.

**PROVED, [J5](subagents/fivelabel_REPORT.md).** With three remaining elements, exclusion of M(K₄) in both matroids suffices, in particular for SBO. At a fixed target, two different effective bounds on opposite edge sums on one side would exhibit the forbidden minor. Minimize the sum of those pair weights over the two sides. At a minimizing vertex each essential tight row reduces to a single edge by uncrossing or a symmetric exchange. The recovery proof of J then applies. **EXACT.** A connected rank-six non-gammoid SBO pair with 717 common bases, no shared product cut and dimension 12 has an index-two state vertex and a saturated alternative at the same degree-three input. This leaves the unrestricted conjecture open.

## JF — Marked elements without interchangeable sets

**PROVED.** [Theorem JF](subagents/marked_REPORT.md) balances the total on three or four marked elements by testing the edges of the intersection. After verifying that each conditional common-base family is a matroid, opposite rank sums give a box with a fixed sum for three marks. For four marks one chooses a matching objective and uses a tight chain to obtain integral recovery on five labels.

**EXACT.** [Data and verification](code/marked/README.md) cover six split-rigid pairs with neither partner admitting a product cut. Pair D realizes all three matching penalties. A seventh pair G requires at least nine fixed simultaneously roundable affine labels to leave matroid families in the original coordinates. This rules out that five-label strategy on G. It leaves WUC and ICP there undecided by this argument.

## JA — Adaptive recovery on G

**COMPUTER-ASSISTED.** [Theorem JA](subagents/adaptive_REPORT.md) proves WUC and affine ICP for G. The nine-label lower bound survives for fixed simultaneously roundable labels leaving matroid families. At a given target one can instead remove the full mass of a selected coordinate state using one vertex or two with a unit slack difference. The remaining face has one more fixed bit. [The checker](code/adaptive/README.md) verifies every rejected region by an exact linear contradiction. It covered all 4,045,120 minimum-bit domains in each of two label orders.

**EXACT.** At degree 54 the least frequent varying bit forces two binary marginals of masses one and two within a state of mass four, ruling out two representatives. Changing the bit gives a saturated eight-base decomposition. No general adaptive theorem for all SBO pairs is claimed.

## JP and JL — Unbounded support for one coordinate state

**PROVED.** [JP](subagents/prefix_REPORT.md) encodes tree edges by two prefixes. The coordinate differences determine the node totals and each edge weight is an integral cut sum. At the centroid of the resulting simplex every literal uses at least d vertices, for arbitrary d. **PROVED with finite exact checks.** JP+ places this product face with an affine plane inside a full-dimensional intersection of connected non-gammoid SBO matroids without a shared product cut. Valid linear bounds on every individual weight extend the obstruction to an open set in the interior.

**EXACT.** [Verification](code/prefix/README.md) at d = 3 gives 15,151 common bases, minimum literal mass 240 and maximum individual mass at most 118. The target lies in a saturated simplex of 25 bases. **PROVED.** JL instead lifts to matching edges and optional ports. At a fibre vertex, two tight chains and a forest recover the hidden coordinates integrally. This proves that coordinate projections of any two-matroid base intersection inherit WUC or degree-specific affine ICP whenever it holds upstairs. The one-summand matching theorem gives WUC. General slack removals, split-rigid pairs in general and the SBO conjecture remain open.

## JR and JX — Tree cuts and matching lifts

**PROVED.** [Theorem JR](subagents/routing_REPORT.md) treats balanced 2-sum trees when each edge of the second follows a directed path in the first. A local matching records the real elements and the turns used by those paths. Recover the path masses from block totals in the second tree. Split the local matchings by path label, then join along the first tree. Forest couplings give integral recovery at each step.

**COMPUTER-ASSISTED.** JR+ applies to rank-four seeds on two different paths, producing split-rigid pairs with neither a gammoid partner nor a common nontrivial product separation. [The two twelve-edge matching checks](code/routing/README.md) covered 245,944 and 251,712 minimum-bit domains in each of two orders.

**PROVED with EXACT inputs.** JX bounds what a single edge projection can do. A product face on t seed blocks forces at least t+1 components containing non-gammoid minors after contracting hidden edges in the graph of tight blocks. A conflict test forces both matroid factors at every visible block to be non-gammoids. The same test applies to G. Arbitrary split-rigid pairs and the general SBO conjecture remain open.

## JC — Matching lifts without individual product separations

**PROVED.** [Theorem JC](subagents/cycle_REPORT.md) uses two systems of transfers with distinct gate symbols. Reverse the second system. If one return arc closes an acyclic source-to-sink graph, every common base uses either no transfers or one path closed by that arc. Take a vertex of the matching fibre to recover hidden totals on its minimal face. Couple local matchings in topological order by the single arriving edge or inactivity. Forest couplings recover the signed coefficients integrally.

**PROVED.** On an oriented cycle with at least three edges in each traversal class, activations missing an edge in each class are unique among nonnegative flows of the same imbalance. The same holds for sums whose joint support misses both classes in this sense. With the seed hypotheses of the cycle lemma, swaps then rule out all nontrivial product cuts and prevent any split into SBO halves from strictly separating the retained bases. A finite descent preserves them.

**COMPUTER-ASSISTED, JC+.** For even t ≥ 8 two cycles force every common base to survive the descent in both partners. The resulting connected split-rigid non-gammoid SBO pairs have no individual product cuts, rank 4t, corank 5t, dimension 9t−1 and WUC. The exposed product of t seed factors gives JX cost at least t+1. [Exact verification](code/cycle/README.md) reuses the JR star covers and checks the physical transfers. Multiple simultaneous paths and arbitrary SBO pairs remain open.

## JS — Several paths and the information at a shared block

**PROVED.** [JS](subagents/switch_REPORT.md) splits a block into a source and sink and tests unit-capacity maximum flow. At value at most one, choose the local JC simplex and pass its turn totals to a matching graph on the arcs. Every matching there uses at most one turn at this block. Recover local coefficients first, then turn totals and the remaining matching coefficients, then the forest couplings. If all blocks pass, the remaining problem is perfect matching. JS2 replaces paths through branching and merging trees by edges between retained ports.

**COMPUTER-ASSISTED.** For every h ≥ 1, JS+ treats a ring of h blocks visited twice and 8h branching or merging blocks. A common link bit reduces the calculation to the JR stars and one thirteen-edge graph. The cycle descent now permits two arcs in a traversal class by retaining additional double transfers with all other gate pairs in their initial positions. The resulting connected split-rigid non-gammoid SBO pairs have no individual product cuts and WUC in dimension 81h−1.

**EXACT.** [Two checks](code/switch/README.md) verify a degree-four obstruction to using independent local supports on the unpaired incident bits alone. The extra path coordinates resolve it. Without restrictions on the remaining matching problem, even two retained blocks encode arbitrary SBO pairs. The general question is open.

## JT — Maximizing the common double mass

**PROVED.** [Theorem JT](subagents/lanes_REPORT.md) handles multiple visits to shared blocks in cyclic order with two arcs between stages. In a six-state stage the three opposite pairs have known weight differences. The free weights form a triangle with individual upper bounds. Maximize the common double mass across all stages. At a limiting stage the other two bounds are redundant, so it accepts any closing table of single transitions. For binary flow connectors the same conclusion follows from a tight cut that fixes every crossing bit on the single terms. Signed recovery first determines the double mass, then the open chain and finally the closing stage.

**COMPUTER-ASSISTED.** The rank-four hub of JS+ passes the six-state test. The [tagged cone checker](code/lanes/README.md) covers 198 columns in two orders. JT+ gives split-rigid non-gammoid SBO pairs with no individual product cuts and WUC for every number of shared hubs h, keeping the minimum number of return arcs at two. At h = 2 the dimension is 161.

**EXACT obstruction.** A degree-two hub target has maximum crossed-pair remainder 1/2. JT uses the empty-double and straight maxima, both recovered integrally. Arbitrary two-return networks without the indicated decomposition and the general SBO question remain open.

## JU — Splitting the full network on one varying edge

**PROVED.** [Theorem JU](subagents/junction_REPORT.md) removes the two-arc boundaries in JT under a stronger local condition. Pair off opposite masses. Each piece offers two types by replacement, so the sum of deficits of the three maxima is at most the free mass. A two-colour flow proves simultaneous feasibility. To recover coefficients, separate the terms using one edge from those avoiding it. Two crossing tight pair rows at a hub force tight literal bounds, so one node split per hub reduces the vertex equations to a forest. Spend the actual first-group remainders before assigning the second group's caps. A tight first-group cap below its free mass forces zero corresponding remainder in the second group. This recovers the first list from the original tight rows and then the second. One exceptional type needs no row if the chosen edge is incident to its hub.

**COMPUTER-ASSISTED.** The [JU+ certificates](code/junction/README.md) use the same seeds with outgoing gates 0,3 and incoming gates 7,8. All three differences are unit when nonzero. Two return arcs allow bypasses at shared blocks in a family on 99h elements without individual product cuts. Arbitrarily many nonunit hubs with arbitrary connections, shared blocks with more gates and the general SBO question remain open.

**PROVED, JU-I.** At integral targets with the original JT test at each hub, round down the single possible fractional cap there. The deficit inequality survives. This gives integer weights. At zero image even nonunit tight rows recover zero, but a newly tight rounded row may need one extra scalar. If q hubs have a fractional cap and another cap below the free mass, the dimension of dependencies is at most max(0,q−1). The [two examples](code/junction/rounding.txt) distinguish a removable fractional cap from one counted by q.

## JV — Recovering two omitted types

**PROVED.** [JV](subagents/crossing_REPORT.md) takes a literal of minimum mass at the smaller of two exceptional hubs. In the relaxed split polytope one missing bound is affine and the other is an interval. A varying linear objective and simultaneous zero-cap feasibility give a suitable vertex or an edge spanning the interval. At the interior zero of the second pair imbalance, a cycle perturbation gives enough free mass in the residual group to forbid both opposite states in the first. The resulting equation restores full rank by the same forest recovery. Both descendants have at most one exception. For integer targets this improves the JU-I nullity bound to max(0,q−2).

**EXACT.** The [degree-twelve example and sweeps](code/crossing/README.md) check saturation using only the permitted tight rows. Three exceptional hubs may leave two intervals to enforce simultaneously. General q and arbitrary SBO pairs remain open.

## JW — Paying for earlier splits

**PROVED.** [JW](subagents/sequence_REPORT.md) uses the estimate m + S' ≤ z for a group of mass z, where m is the excess loss of a type and S' is the free mass in that group. A later cap at least z is redundant for this split and full in the first child. In the residual group it loses at most z unless it becomes full. Ordering the omitted types with each cap covering the sum of free masses through two places earlier therefore allows repeated JV splits. With r counted hubs satisfying this test after rounding, at most q−r dimensions of dependencies remain.

**COMPUTER-ASSISTED.** The [JW+ example](code/crossing/README.md) has q = h and passes the ordering test for all h ≥ 3. A separate sufficient test permits several simultaneous equations at the first split. JY gives a limitation for a fixed literal.

## JY — Recovering equations in the residual group

**PROVED.** [Theorem JY](subagents/residual_REPORT.md) can forbid both opposite states of an omitted type in the residual group when its pair sum equals the residual mass and each retained cap covers its excess loss plus both child free masses. Subtract the recovered residual pair sum from the original one. This can be combined with JW's first-group equations at other hubs. JY-P separately removes hubs having two edges to a common ordinary neighbour by choosing zero remainder on their type and maximizing one available type.

**EXACT.** In the [three-hub SBO example](code/residual/README.md), at mass 28 the smallest literal has mass eight. The low-pair totals must each lie in [5/2,11/2], so no first equation applies there. Relaxed vertices can use only end values 0,1,7,8, ruling them out. Residual equations raise the active rank from 47 to 48. A mass-twelve split has full rank already.

## JZ — Reducing three exceptional hubs to an edge or a polygon

**PROVED.** [The simultaneous comparison lemma](subagents/polygon_REPORT.md) uses a projected fixed point with each omitted loss weighted by the slack of its retained rows. On the resulting face each fixed-end hub is safe and every unsafe coordinate simultaneously attains its ideal interval at one point. JZ-A allows two of three exceptional hubs to share a split edge of arbitrary mass. JZ-B covers two balanced omitted pairs away from a smallest hub, or two linear comparison tests. When the simultaneous first-group equations fail their cap test on a polygon, a boundary equation suffices.

**PROVED reduction.** At a smallest literal, failure with three omissions requires an edge with equal-speed coordinates t and t−h for h > 0, intersecting both ideal intervals simultaneously. If the imbalance of B plus the positive part of its largest retained deficit minus its free-mass advantage over the anchor is at most the omitted cap at C, JZ-R rules this out.

**EXACT.** [Checks](code/polygon/README.md) include a degree-24 example with three fractional caps and a rank increase from 31 to 32 at the boundary, both earlier JY examples at a new literal, and 56,295 nonminimal shared-edge splits.

## KA and KB — Literal implications and state cuts

**PROVED.** [KA](subagents/portsplit_REPORT.md) makes a second omitted loss affine by passing a favourable bit along an ordinary path. Pairing ends in even graphs gives the JZ comparisons when an exceptional hub has a globally smallest varying literal and the adjusted counts are half the degrees. KB splits on a whole hub state and computes its maximum by a cut charging crossing ends and states of divided hubs. At equality the two residual sides can be coupled by the missing crossing selection or the opposite hub state on empty terms, and by an arbitrary prescribed table on singles. With three exceptions it suffices to have a retained cap at one exceptional hub no larger than either other omitted cap.

**EXACT.** [Checks](code/portsplit/README.md) verify a rank-18 SBO example with eleven distinct terms and the cut formula in 16,997 small cases. An unavailable row can itself limit the cut, and a large split without a separating cut can still leave two coupled intervals.

## KC — Using a cut without its signed equation

**PROVED.** [KC](subagents/barrier_REPORT.md) covers three exceptions whenever a retained cap at one exceptional hub is at most the larger omitted cap at the other two. If the true minimum cut is cheaper than both this retained cap and the relaxed minimum, choose a smallest literal at that hub forcing nonnegative deviation on the cut state. The cut then bounds an omitted pair sum from below. A polygon argument recovers the split, with one preliminary change of hub if the mass is too large. A separate criterion allows two omitted charges. In a minimal failure of the real orientation conclusion each proper nonempty subset of ends at an ordinary node has total farther from a multiple of k than the median omitted cap.

**EXACT.** [Verification](code/barrier/README.md) includes a degree-44 target on a 45-element SBO pair failing all KB choices. The two cut values at the chosen state after rounding are eight and four. A retained equation raises the rank in the literal split from eleven to twelve.

## KD — Three omitted types without cap comparisons

**PROVED.** [KD](subagents/threshold_REPORT.md) completes JZ-R on its remaining edge. If one enlarged interval contains the other, pin the contained one. Otherwise follow the smaller-cap hub out from its ideal endpoint in the direction where it limits the intersection. In the child balanced at that endpoint, try to forbid the omitted type by constraining a two-bit overlap. The two available maxima come from KB cuts. If a demand is too large, move until both demands fit. Just before contact the limiting cut cannot charge the other omitted type. Each price is nonnegative and concave along the relaxed edge and too small to have nonzero integer slope. The demand falls at unit speed. The tight retained cap and the cut therefore recover the signed split without division.

**PROVED, KD-I.** With the JT hypotheses, three nonunit hubs among unit-difference hubs permit WUC. At integer targets with JT everywhere the nullity bound improves to max(0,q−3), proving affine ICP through q = 3. **EXACT.** [Checks](code/threshold/README.md) cover a degree-42 target with a positive threshold, the balanced case at the JY §7 literal and 16,933 local first contacts. Four omissions can leave three intervals after one split. That case and the general SBO conjecture remain open.

## KE — Child cuts with three interval constraints

**PROVED.** [KE](subagents/triple_REPORT.md) extends KD on an edge when two other omitted caps each have enough room to cover the double mass. At positive contact both missing rows can then be dropped throughout the nested split. At zero contact the overlap problem has separate sufficient tests. In arbitrary wiring with four omissions choose A of smallest free mass and name B,C so the omitted cap at B is at most that at C. It suffices that the omitted cap at D cover the sum of the free masses at A and B.

**PROVED.** For integral data with outside retained caps at least the split mass minus one, KE-W uses the sum of the three ratios of absolute pair imbalance to imbalance plus omitted cap. When the sum is at most one, a minimal face and linear minimization supply simultaneous equations without using the weighted objective in signed recovery.

**EXACT.** [Checks](code/triple/README.md) include three SBO examples and 85,617 four-omission cases. In a separate mass-60 abstract example the three deviations sum to eighteen and each lies between two and eight. The specified split admits no feasible edge or JY solution. Its seven-term certificate uses three simultaneous overlap choices. General q = 4 and the SBO conjecture remain open.

## Nine-element pairs with no individual product separation

**COMPUTER-ASSISTED.** [Theorem KF](subagents/nine_REPORT.md) takes two 3-connected, split-rigid SBO matroids on nine elements with no nontrivial product separation in either. For common rank four or five there is a WUC if each has at most 91 bases or they have at most 55 common bases. In rank four there are 2,714 eligible types, each with at least 82 bases. Since there are 126 four-sets, an intersection of size at most 55 forces the larger base count to be at most 99. The [verification](code/nine/README.md) handles all relative labellings in the two claimed ranges, using single-base removal in dimensions eight and seven, JA where that fails, and D6 below. Among 6,827,857 representatives, 998,640 have both partners among three types certified non-gammoid by seven-point minors.

**PROVED, KF-P.** For a vertex v and an interior target continue the ray from v to first boundary contact. Let G be the minimal face there. If aff G contains a lattice point congruent to v modulo d ≥ 2, every integral affine form vanishing on G takes a multiple of d at v. This excludes unit recovery. The obstruction persists locally since the set of tight rows can only shrink. On an exact degree-24 example with two non-gammoid partners all 67 vertices fail in this way. Two bases together give a unit determinant. A WUC exists on the entire polytope, so this obstruction leaves the general question open.

## Cells instead of removal to the boundary

**PROVED.** If a target lies in B(N₁) ∩ B(N₂) with bases(Nᵢ) ⊆ bases(Mᵢ), a saturated simplex for the pair N₁, N₂ is one for M₁, M₂. The [report](subagents/gcnine_REPORT.md) shows by a vertex argument on flows that cells induced from a matroid K reduce to 2-sum trees with nodes circuits, cocircuits and connected minors of K. For free K these are series-parallel networks. The class covered by such networks has strong closure properties in every rank and excludes P7. The point of KF-P lies in gammoid cells of both partners, so its obstruction to single-base removal disappears inside the cells.

**COMPUTER-ASSISTED, KG.** On nine elements 91 cell types cover 1,404 of the 2,714 rigid rank-four types. Every pair of cell types has a WUC in every relative labelling. Hence so does every pair of covered types, with no restriction on base counts. The remaining 1,310 rigid types would need nodes on nine elements. The general SBO conjecture remains open.

## Removal to a wall inside the polytope

**PROVED, [coning](subagents/coning_REPORT.md).** Let several nodes sit in a pair of direct sums. Move the target away from a common base v until the first of these happens: a coordinate of v becomes zero, or a node reaches a wall of a smaller cell at height one from its part of v. All other nodes are still inside their polytopes at that moment. The wall equation is an integral functional with value one at v and zero on the simplex obtained by induction, so adding v keeps the simplex saturated. This needs a wall for every base v of every node, since the partner restricts the choice of v. Under this condition on single matroids all pairs built from the nodes have WUC in every rank and labelling.

**PROVED.** P7 satisfies the condition. M(K₄) does not, as it must not. **COMPUTER-ASSISTED:** 599 of 602 connected SBO types of rank three or four on eight elements do, after allowing constructions from smaller nodes. Whether every SBO matroid does is open, and no step so far uses the SBO property.

**PROVED, [weak nodes](subagents/weak_REPORT.md).** Let all nodes but one accept every base. The target is a convex combination of common bases, so it is enough that for the last node the bases with no wall at height one cannot carry all the weight. Let s be the least of p_e and 1 − p_e. The bases on the side of this coordinate have total weight s, and those at height j or more from a facet with slack δ have weight at most δ/j. For a sparse paving matroid of rank r on at least 2r + 2 elements at most one circuit-hyperplane has slack below (r − 1)s, which gives a good base. In rank three a longer count covers all lines, so all matroids without M(K₄) minor qualify. **COMPUTER-ASSISTED:** the remaining eight-element type of rank four qualifies with 38 cells. With two such nodes the good bases of one may be bad for the other. This is open.

## Several exceptional nodes at once

**PROVED, [several weak nodes](subagents/multiweak_REPORT.md).** With many rank-three nodes let s be the smallest coordinate or complement at the target. A line is critical if its slack is below 2s. One common base on the side of s that meets all critical lines is enough for a height-one step. Averaging finds it if all critical slacks together are below 2s. For more nodes use a set J of nodes and parts X_j of the points off the critical line such that every common base has at least |J| points in the X_j. If at least two points per node are left out, the slacks over J add up to at least 2s|J|, so one of them is not critical.

**CONJECTURE J.** Without a good base such a certificate exists. Forbidding one further line per node and using matroid intersection does not prove it. Two nodes linked crosswise defeat every choice of forbidden lines. **EXACT:** the least ratio of largest slack to s found is 2 + 1/k for k = 1, 2, 3 nodes, so the constant 2 leaves no room. The general SBO conjecture remains open.

**PROVED, [exchange paths](subagents/multiweak_REPORT.md#5-two-weak-nodes-an-exchange-proof).** For two weak nodes the conjecture is not needed. Strong orderings of both matroids join two common bases by paths between their points in one node, and at most one path changes g. Exchanging along the others keeps every line met that one of the two bases meets fully. So without a good base, all common bases tight at the other nodes must contain one of two fixed points h, α of the node. This gives |w ∩ (T_j ∖ {h, α})| ≤ E(w) − g(w) for all common bases w, where E counts missing points on the critical lines, and hence a total slack of at least 4s. Two critical nodes have less than 4s together. This settles two weak nodes with three-point lines, on either side. For k nodes the needed total is 2ks, so this does not settle three.

**PROVED up to the same finite check, [three weak nodes](subagents/y8pair_REPORT.md#2-three-nodes-of-rank-three).** If no base allows a step of height one, **every** base in a representation of the target is bad, also those that do not contain the smallest coordinate. In a node with a critical line and three-point lines, a base that meets the critical line is never bad because of another line. So with three critical nodes every base misses one of the critical lines, and the slacks add up to at least 2. They are below 6s, so s > 1/3. But five points off a critical line give s < 1/3.

**COMPUTER-ASSISTED, [Y₈ with one weak node](subagents/y8pair_REPORT.md#3-y₈-and-one-node-of-rank-three).** The same two ideas, exchange paths and badness of all bases, turn the rank-four node Y₈ into finitely many systems of linear inequalities on the types of common bases. All 8,501 cases are contradictory, with integer certificates checked by a second program. No smaller matroids inside Y₈ are needed. Four or more weak nodes and the general SBO conjecture remain open.

**COMPUTER-ASSISTED, [two copies of Y₈](subagents/twonode_REPORT.md).** Record the traces on both nodes and the value of g, 7,688 types. An exchange in one node moves the trace on the other in a way that is known only up to its sum, and Lemma 27 keeps exactly this information. It holds for any two SBO nodes on any sides. Two further rules derive sets of types of which one must occur, from two such sets (Lemma 28) and from a combination of the inequalities. All 81 pairs of critical facets are contradictory, in 1,832 cases with 3,857,992 systems. Three copies of Y₈ and two nodes on nine elements remain open.

**COMPUTER-ASSISTED, [one arbitrary node](subagents/onenode_REPORT.md).** For a single node N the two ideas give a finite question about N alone. The types are pairs (v, g) of a base v of N and the value of g. Every type that occurs needs a facet of N that is reached strictly before all events of height one. Two types that occur need a pairing of their exchanged points such that all exchanges, leaving out the pair that changes g, lead to types that occur or to non-bases. The question is whether some interior point is a combination of such types. It is not for 52,090 of the 52,092 3-connected SBO types of rank four on nine elements, and the other two are covered by gammoids. So every SBO matroid on at most nine elements has WUC with every matroid built from the earlier class. Without the exchange condition the argument fails for all sampled types. The general SBO conjecture remains open, since both partners may be arbitrary there.

## Paired copies and exchange cubes

**PROVED, [Theorem 15](subagents/nodecube_REPORT.md).** The map (d,z) ↦ (d,z,d·1−z) identifies an arbitrary common-base problem with one direct sum M ⊕ L* against a partition into pairs. Free coextensions followed by free extensions realize that problem on a face of a highly connected node. Thus even a proof of WUC at interior targets in the padded paired setting would settle Conjecture N in full.

**PROVED with computer-assisted base cases, Theorem 16.** One sparse paving SBO node works in all ranks among gammoid-covered nodes, P7 and P7*. Omit the exceptional constraint and take traces on the side of a minimum literal. These traces form the bases of a matroid. Alternating allowed and forbidden vertices on a three-cube would give an M(K₄) minor. For n = 2r the complementary cube also matters. For n = 2r+1 two adjacent traces can be removed with determinant −1. Equal-height P7 line constraints require a common gammoid cell for two traces. [Checks](code/nodecube/README.md) cover the 138 small types and all 66 ordered P7 cases. Proposition 17 gives a recursive test on pairs of traces. Its applicability to general 𝒦ˢ nodes is open. Arbitrary SBO nodes and the original question remain open.

## Compatible rank bounds and two forbidden exchanges

**PROVED with computer-assisted base cases, [Theorems 18–19](subagents/pavingnode_REPORT.md).** For a paving SBO node or its dual among Proposition 17 partners, one blocker per eligible trace suffices. Two traces of different colors allow recovery if either blocking height changes by one. Otherwise two single switches are forbidden by different tight rows. Exchange in the relaxed trace matroid fixes every element in both blockers or in neither. Counting the mass on these elements forces a rank-three or rank-four case on at most nine points, up to duality. The proof covers compatible bounds with the gap conditions in §1.

**COMPUTER-ASSISTED, Theorem 20.** A mixed ten-element node outside that gap condition is settled by separate trees. [Checks](code/pavingnode/README.md) include all one-point minors, split rigidity and both negative controls. Mixed rows with gap zero can preserve both forbidden corners under a third switch. The paired reduction still requires a general treatment of overlapping rank bounds.

## Minimum blocking height and compatible rows

**PROVED with computer-assisted base cases, [Theorem 21](subagents/mixedgap_REPORT.md).** In Theorem 19 keep only j(S,T) ≥ 0 for each pair of distinct rows. This gives WUC and affine ICP for one such SBO node with Proposition 17 partners, even for mixed zero gaps and deep rows. Choose a minimum blocking height b. A cover of the improving exchange edges must have size at least b, since the traces outside the chosen literal can change at most one exchange. A minimum second height controls translations preserving both violations. Either the counting argument gives rank and corank at most four, or the improving graph has two groups with b/2 matched edges each.

Balanced transversals of the resulting matching cannot all keep height b by SBO pair IDP. A step to height b+1 forces rank and corank b+2, one fixed present and one fixed absent point in the relaxed trace matroid, and one more independent switch. If that switch preserves both tight rows, two minimum traces are too far apart. If a tight count decreases, there are at least three groups at a minimum trace. Both are impossible. [Exact verification](code/mixedgap/README.md) uses only small trees through eight elements. Multiple blockers for incompatible bounds and general SBO pairs remain open.

## Nested rows and two simultaneous blockers

**PROVED with computer-assisted base cases, [Theorem 22](subagents/nested_REPORT.md).** With Proposition 17 partners one exceptional SBO node may have C ⊂ H of sizes r−1,r+1 and capacities r−2,r−1, plus compatible circuit-hyperplane rows. This gives WUC and affine ICP in all degrees. The two slacks differ by 1−y(H−C). Grouping the two rows permits a shared color even when both block. A unit change on the opposite side still gives recovery by choosing the correct endpoint of the removal polygon. Otherwise an ordinary blocker of minimum height gives a matching whose doubles must share a color. The height bounds then leave only rank four on nine points, handled without an additional census.

**EXACT.** [Replay](code/nested/README.md) checks both facets in a ten-point split-rigid example, the P7 minor and all 26,106 base pairs. The report also distinguishes an isolated gap −1, which requires disjoint rows or disjoint complements. Several interacting negative gaps and the general SBO question remain open.

## Several nested groups at the exceptional node

**PROVED with computer-assisted base cases, [Theorems 23–24](subagents/clusters_REPORT.md).** Two nested pairs of sizes r−1 and r+1 work in every rank among Proposition 17 partners, including singleton special rows in place of either pair. Require compatibility between groups and allow any number of compatible circuit-hyperplane rows. Minimize the sum of slacks in a blocking group. An improving switch cannot worsen its nested mate. Matched switches have forbidden singles, with each violation group used at most twice. Doubles between different groups share one color by the parity test and a tight triple when a label repeats. Bounding the combined gain on two blocking rows finishes the two-group case.

For any number of groups this leaves only rank five on ten or eleven points up to duality at the induction step resolved below. At least three special groups must remain and at least one must still have both rows. [Verification](code/clusters/README.md) includes a ten-element example with 224 bases, two negative gaps and no SBO split. The general paired reduction still lacks a proof.

## Closing the rank-five steps

**PROVED with computer-assisted base cases, [Theorem 29](subagents/groups_REPORT.md).** One SBO node among Proposition 17 partners may have any number of nested pairs of sizes r−1 and r+1, singleton rows of either kind and circuit-hyperplanes. Gaps between groups must be nonnegative. WUC and affine ICP hold in every degree.

At a minimum of the slack sum, match three improving exchanges. A common tight witness forces two loops or two coloops of the relaxed trace matroid when each literal has mass above one third. Opposite choices leave a single possible loop and force incompatible rows. With a common witness of height three the gain bound forces a fourth exchange. Two forbidden triples then determine two entire nested groups. The bases 12369 and 02458 survive all compatible completions, yet two forced exchanges together violate the common witness. [Exact replay](code/groups/README.md) checks all 24 bijections on their differences in each orientation. Removing the restrictions on row groups and the general SBO conjecture remain open.

## A shared circuit and negative gaps between hyperplanes

**PROVED with computer-assisted base cases, [Theorem 30](subagents/star_REPORT.md).** Among Proposition 17 partners allow one exceptional SBO node with rows C of size r−1 and capacity r−2, Hᵢ = C ∪ Mᵢ of capacity r−1 for disjoint pairs Mᵢ outside C, and compatible circuit-hyperplanes. WUC and affine ICP hold in all degrees, also dually.

For distinct leaves the slack sum is the C slack plus the exterior mass. At minimum C slack, averaging makes C safe and the identity restores the two-vertex comparison for the leaves despite their negative gap. A change of leaf then forces two loops. For an ordinary blocker, a pair of matched switches needs a common witness. Disjointness leaves at most four available positions in the last case, too few to witness all doubles. [Exact verification](code/star/README.md) covers the nine-element filter and the ten-point example. The two-star case is resolved below.

## Two stars and a bound on further interactions

**PROVED with computer-assisted base cases, [Theorems 31–32](subagents/forest_REPORT.md).** Allow two stars in either orientation at one exceptional SBO node among Proposition 17 partners, with compatible circuit-hyperplanes and nonnegative gaps across groups. WUC and affine ICP hold in every degree. Minimize center slack within each color. When the center is safe, submodularity separates competing leaf blockers. A repeated violation either swaps marks or forces a small row whose intersection with the blocker is too large if an extra neutral switch is allowed. At height two, two missing center points have at most one possible source. These arguments also exclude the twelve-point step for arbitrarily many stars.

For three or more stars, only coordinate minors of rank and corank (4,6), (5,5) or (5,6) up to duality can require another step, with at least three surviving special groups and one star with multiple leaves. The [exact checks](code/forest/README.md) include 435,234 proof-tree nodes and a ten-point example using both orientations. The remaining minors are settled below.

## Two sparse paving nodes: the two heights add up

**PROVED, conditional on small minors, [Theorem 36](subagents/twopaving_REPORT.md).** Relax both exceptional nodes to uniform matroids and cut the exchange paths at both. The changes between two bases then split into pure units on one node and halves that act on both and can be paired freely (Lemma 33). Forbidden traces are never adjacent. If every base with g = 1 has height at least a at the first critical row or at least b at the second, the sum of both heights is at least a + b − 2 (Lemma 34). Outside the band |n − 2r| ≤ 1 a node has at most one critical row, and then no other row blocks any base. So the sum is at least 2 on all bases, and averaging gives δ_K + δ_L ≥ (a + b)s, a contradiction.

This gives WUC and affine ICP for two sparse paving SBO nodes of any size whose minors inside the band are in 𝒦ˢ. Inside the band Proposition 38 treats nodes with one critical row in part. Two critical rows at one node are **open** when a second exceptional node is present, and so is the statement without the hypothesis on minors.

## A sparse paving node with several critical rows next to a second node

**PROVED, conditional on minors of bounded size at one node, [Theorem 41](subagents/band_REPORT.md).** A has |n − 2r| ≤ 1 and at least two critical rows, B has one critical row L with threshold b, and s < 1/3. Let W be the set of bases with g = 1 and f_L ≤ b − 1, all blocked on A. Lemma 39: a base with g = 0 and f_L ≤ b − 2 is within two exchanges on A of a base in W, so it is almost blocked too. Lemma 40: if a base in W has f_L ≤ b − 2, all bases are within three or four exchanges of it on A, which contradicts x(K) > (r − 1)(1 − s) for r ≥ 7. Otherwise f_L is at least about b − 1 on all bases with g = 1. That uses up the slack of L, and averaging over the bases with g = 0 gives a contradiction for n = 2r + 1, r ≥ 7 and n = 2r, r ≥ 9.

So for A only minors inside the band on at most 16 elements need a hypothesis. **Open** are these sizes and the unrestricted statement. The next section treats both nodes inside the band at once.

## Both sparse paving nodes with several critical rows

**PROVED, conditional on minors of bounded size, [Theorem 45](subagents/bothband_REPORT.md).** Let both nodes have |n − 2r| ≤ 1 and large rank. Lemma 42 extends the step with two bases to bases blocked on both nodes, if they have no blocking row in common and their deficits add up to at most s. Lemmas 43 and 44: if neither a good base nor such a pair exists, every base is within 16 exchanges of any given base v with g = 1, on A or on B, and on A if v is not blocked on B. So all bases with g = 1 are blocked on both nodes and close to each other. The heights of the two blocking rows then add up to more than their slacks allow. If one node has a single critical row of low threshold, then s < 1/3 and the argument for Theorem 41 applies.

The hypothesis concerns only minors with |n′ − 2r′| ≤ 1 on at most 163 elements, a bound that is not optimized. **Open** are these sizes as exceptional nodes, more than two such nodes, other SBO nodes, and the unrestricted statement.

## From sparse paving to paving nodes

**PROVED, conditional on minors, [Theorem 48](subagents/widepaving_REPORT.md).** Let A and B be paving nodes, K and L rows of them. If every base with g = 1 has f_K ≥ a or f_L ≥ b, and both are needed, then f_K + f_L ≥ a + b − 2 on all of them (Lemma 46). The proof takes a closest pair of bases that contradicts this. For an allowed trace w and a point c at most one set w + c − a is a nonbasis. So few joint exchanges are forbidden at either end, and counting excludes every number of halves.

If n ≤ 2r − 2, or any two hyperplanes with at least r points have together at most n − 2 points, a paving node has at most one critical row and no other row blocks a base (Lemma 47). For two such nodes the averages of Theorem 36 apply. Minors without this property must be in 𝒦ˢ. **Open** are nodes with several critical rows that are paving but not sparse paving, and the unrestricted statement.

## A sparse paving node with several critical rows next to a paving node

**PROVED, conditional on minors, [Theorem 51](subagents/mixedpaving_REPORT.md).** Let A be sparse paving with |n − 2r| ≤ 1 and large rank, and B paving with one critical row L of threshold b. Lemma 50: if there is no induction step, any base v with g = 1 that is not blocked on B is within 24 exchanges on A of every base with f_L ≤ b + 3, and within 12 of every base if f_L(v) ≤ b − 3. Take v with the least f_L. Then the bases with f_L ≥ b + 4 have weight at most 1/6, and the row of A that blocks v has too much height on the others.

This joins Theorems 45 and 48 into one statement. **Open** are nodes that are paving, not sparse paving and not wide, next to a second exceptional node, and the unrestricted statement.

## Arbitrarily many stars

**COMPUTER-ASSISTED, [Theorem 52](subagents/multistar_REPORT.md).** One exceptional SBO node can have any number of independently oriented stars of Theorem 30 and compatible circuit-hyperplanes, with nonnegative gaps across groups. Among Proposition 17 partners the conclusion is WUC and affine ICP in every degree. For an ordinary second color a neutral exchange translates two switches to a triple with an impossible unit drop. For a special second color the [exact replay](code/multistar/README.md) checks the three remaining sizes of Theorem 32. Unique matchings force traces in the relaxed matroid. Tight rows of completed groups then force allowed paths with constant color.

**Transfer lemma.** Let P be the relaxed trace matroid at g = 1. If some g = 0 trace omits a coloop a of P and contains a loop z, every P-base u gives a relaxed g = 0 trace u−a+z, including when u violates the exceptional node. Indeed both differences must use the one exchange path carrying g. Switching all remaining paths on the g = 0 side gives the claim. This resolves the last 14 graph cases using height-one events on that side. For any family of P-rank constraints tight at u and all exceeded by the other trace, the exceptional path must leave the exterior of their union and enter their intersection. The lemma is independent of the row sizes. General negative gaps across groups and the unrestricted paired reduction remain open.

## Transferring on the actual paired face

[Theorems 54 and 56, full argument](subagents/transfer_REPORT.md) · [exact replay](code/transfer/README.md).

**PROVED, Lemmas 53 and 55.** For u,v on opposite sides of a literal, take an increasing edge at u in their smallest common face. The midpoint partitions give one alternating cycle. At a compatible node tight rows split the changing bits into at most two blocks, giving at most two exchanges. For t(v) the smallest agreeing literal, the mean of 1/t is at least two, but each row f integrates less than one of this weight over vertices with f(x) < t(v)f(v). Thus no fractional cover of weight two by these rows suffices.

**COMPUTER-ASSISTED, Theorem 54.** Maximum single weight 7/18 at KF-P is below 5/12. Repeating the example forces vertices carrying 5/12 to vary in every factor. Enlarge the two padding sets of Theorem 15 by principal extensions in primal and dual. At an interior target with minimum literal above 5/12, mass off the original product face is small enough to preserve the bound on every low-dimensional face. This works also for two highly connected non-gammoid SBO partners with no affine product decomposition of the intersection. The negative conclusion concerns the dimension of a face containing the removal, leaving WUC and ICP open.

**PROVED conditional on minors, Theorem 56.** For two compatible nodes set d_K = r−a_K, e_K = |K|−a_K, m_K = min(r−d_K,q−e_K) and c_KL = n−d_K−e_K−d_L−e_L. Bound d,e by D. Require every coordinate minor with max(r,q) < 515D−218 and some c_KL < m_K + m_L to be a Proposition 17 partner. Among gammoid-covered partners this gives WUC and affine ICP. With all narrow minors of one node certified, allow Proposition 17 partners throughout. The proof uses Theorem 21, including its finite checks. Multiple possible blocking rows force traces within 4D−2 bits of fixed sets. Counting repeated row labels on cubes and on Johnson graph cliques bounds the distances in Lemma 33. Coupling two independently chosen pairs may require three vertices. The general SBO conjecture and the unconditional two-node step are open.

## Recovering simultaneous transfers without a dimension bound

**PROVED, [Theorem 57](subagents/sync_REPORT.md).** In either construction of Theorem 54 the nullity at a fractional point is the maximum of z(S)−r(S). On a maximizing cyclic flat S the restriction spans and the complement is independent in the contraction. With one side intact, round the at most three part counts in a local cell to consecutive values. Conservation determines the entire distribution of these rounded counts. A projected flow coordinates the choices, and forest coupling with a saturated local simplex recovers the coefficients from signed marginal sums. With both sides split, retain the old variables using gammoid independence networks for the dual restrictions and contractions. This gives WUC and affine ICP for arbitrary lists of pairs satisfying those local tests.

**COMPUTER-ASSISTED, Theorem 58.** Both padded families built from KF-P pass at all targets, for every number of copies and every allowed padding size. [Replay](code/sync/README.md) checks 527 cells, using JA on the original 67-vertex base face. **Proposition 59** separately removes two diagonal vertices of total minimum literal mass at the Theorem 54 targets. Unit changes in the old copy totals and the padding count recover the additional transfers. Seven masks suffice for each old residual. The general question remains open. Four part counts can have ambiguous state distributions, and uncut pairs still require local covers.

## Excess over independence and shortfall from spanning

**PROVED, [Theorem 60](subagents/defects_REPORT.md).** For paired padding, the only shared bound is the number of selected cross pairs toward C plus the sum of the blocks' nullities. Within a maximizing region round each nullity to two consecutive integers. The resulting local cell is a face of the full construction after fixing all but one padding bit and the other blocks. Conversely a single bit suffices to synchronize each local decomposition. This gives equivalence to the single-block tests separately for WUC and each degree of affine ICP, without assuming gammoids.

**PROVED, Theorem 61.** For a box point z use a = max_S(z(S)−r(S)) and h = r−z(E)+a. These counts add over direct sums and swap under complemented duality. Truncating by t spends up to t units of h and adds any remainder to a. A relaxed choice can only overestimate both counts by the same nonnegative amount, so zero at the root is sufficient. Keep the four-part cuts in the incidence system by completing independence nodes to bases with filler bits and using 𝒦ˢ presentations. At most three part counts determine their distribution and permit local recovery. This proves WUC for different groupings of matching leaves under the stated local tests.

**COMPUTER-ASSISTED, Corollaries 62 and 64 and Theorem 63.** No new local tests are needed for arbitrary SBO leaf pairs on at most eight points or for a connected compatible SBO matroid paired with a gammoid. A ten-point pair forces both non-gammoid cuts at a degree-100 point. The [replay](code/defects/README.md) verifies a determinant-one witness and covers 536 rounded cells and 238 paired cells. The intact-pair hypothesis still includes the general common-base problem.

## Parity on the single-block zero-cost face

**PROVED, [Theorem 65](subagents/seven_REPORT.md).** In a binary IDP polytope take nonnegative integral affine slacks with scaled values at most two. Maximize the number covered by repeated vertices. A parity relation involving a vertex positive on one of the slacks would improve that number by decomposing its half-sum twice. It remains to obtain support independent modulo two on the simultaneous zero face. The reduction can be repeated there.

**PROVED, Theorem 66 and Corollary 67.** At budget three maximize coverage by triples first, then by doubles. Each row touched by a parity relation joins a double to a singleton. On each closed component the difference of the two side sums lies in the common kernel on the homogeneous span of the minimal face. The differences are real-linearly independent and their span avoids nonzero vectors in the cone over the simultaneous zero face. Kernel dimension at most one, or two with a zero vertex, leaves at most one component. Halving and an endpoint switch give independence modulo two, hence affine ICP. In particular every degree works if each coordinate has minority count at most three. [Exact checks](code/seven/README.md) include KF-P starting at degree twelve.

A two-dimensional kernel without a zero vertex may allow two components. Controlling their combined difference does not control its partition after replacement. General SBO affine ICP and saturation at denominator seven remain open.

## Area descent for two components

**PROVED, [Theorem 68](subagents/descent_REPORT.md).** The common zero vertex assumption at kernel dimension two can be removed for affine ICP. With an empty zero face and one closed component, a primitive dependence would make all outside coefficients divisible by two indefinitely. With two components minimize the absolute determinant of their differences. If a replacement does not merge them or decrease the determinant, crossed assignments would permit a new triple. On unchanged row groups an integral shift in two triangles decreases the determinant.

**Corollary 69 and Proposition 70.** For SBO pairs up to two coordinate minority counts may exceed three in any degree. In a failure of the stronger modulo-two test, a minimum-area pair must merge from a combined difference divisible by four. A later split still obstructs that argument. [Exact checks](code/descent/README.md) include all 1,878,295 unordered partner base pairs for G. The general SBO question remains open.

## Midpoints of sums of doubles

**PROVED, [Theorem 71 and Corollary 72](subagents/line_REPORT.md).** With no common zero vertex, fix the columns outside the closed components. If two possible sums of doubles agree modulo two after quotienting by the outside columns, their midpoint is integral. Otherwise IDP would extend coverage on the outside rows. In a region projecting to a line, two-color bisection forces all feasible lattice points onto one line. Successive replacements would then halve the same difference indefinitely. A failure in kernel dimension three must reach three closed components with a one-dimensional intersection of the outside span and the kernel.

**PROVED, Theorem 73.** For three exceptional coordinates and no common zero of the other smaller literals in the minimal face, a failure needs at least eleven closed copies and five other nontripled copies after unit removals. Thus affine ICP holds through degree 15 for this class. [Exact verification](code/line/README.md) checks the finite arithmetic, a merger and a degree-22 target on G. The projected plane and common zero cases remain open.

## Tracking partitions through a sequence of replacements

**PROVED, [Lemma 74](subagents/orbit_REPORT.md).** At a two-component state, the incoming step and any outgoing step lie in the same plane containing the outside line. The line lemma forces the same row selection. At a three-component state use the differences as a basis. For every possible allocation of the old double vertices to new singleton groups, vary one new side while retaining the total. Reaching a triple before a negative coefficient excludes the allocation.

**COMPUTER-ASSISTED, Theorem 75 and Corollary 76.** Record the two side sizes and three difference coordinates in each closed component. Keep possible outside parities only if every even selection has a possible successor. Tracking actual binary totals on the sides eliminates further cycles. With kernel dimension three and no common zero vertex this forces at least 16 closed copies and three other nontripled copies for general small integral slacks. Affine ICP follows through degree 18 or in every degree up to minimal face dimension 10. Binary slacks improve the bounds to 19 and 11. For SBO pairs under Theorem 73’s three-exception and no-common-zero hypotheses a failure needs at least 18 closed copies, five other nontripled copies and thirteen independent untripled rows in some reachable state. Hence degree 22 or face dimension 14 suffices. [Replay](code/orbit/README.md). Arbitrary degrees and dimensions, common zero vertices and the general SBO question remain open.

## Necessary conditions for an intact cycle

**PROVED, [Lemma 77](subagents/intact_REPORT.md).** Track the ordered pair of partition sums on each fixed row set. A step changing only one unordered pair halves the absolute determinant. When the differences span the kernel, quotienting by the direction of a collinear group preserves the real prohibition on triples. An attempted triple downstairs either lifts or forces an earlier triple on the deleted group.

**COMPUTER-ASSISTED, Theorem 78 and Corollary 79.** With no common zero vertex a failure in dimension three of the kernel needs at least eleven distinct partition sums on any intact three-group cycle. A period of five needs at least twelve group selections, and shorter periods are impossible. In arbitrary kernel dimension h an intact cycle on h groups requires at least 2h+4 sums. The [enumeration](code/intact/README.md) retains all realizations under linear maps. The final five-step lists with ten sums either lack an outside parity or force a triple via a lattice point in a partition hull. Cycles with more choices and group changes remain unresolved, as does general SBO.
