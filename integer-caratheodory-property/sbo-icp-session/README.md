# Gijswijt–Regts Question 1 · Research history

**Open for arbitrary SBO pairs.** The [project proof guide](../README.md) explains the current results. For a new investigation, start with the [agent handoff](HANDOFF_PROMPT.md) and [reports by topic](subagents/README.md).

[Full question](#the-full-question) · [Four exceptions](#four-exceptions-and-pair-sums) · [Three exceptions](#three-exceptional-elements-without-further-restrictions) · [Fixed-demand exchanges](#exchanges-at-a-fixed-integer-demand) · [Preprints](../README.md) · [Exact checks](code/) · [Notebook](split_saturation.md)

The entries below record progress at different stages. Later proofs can supersede earlier open cases. Theorem numbers belong to the linked reports.

## The full question

**PROVED reduction, [Theorem 1](subagents/rounding_REPORT.md).** Suppose that for every point $x$ of $Q$ there are two laminar families such that every joint rounding of $x$ is a common base. Then $Q$ has a WUC, hence ICP in every degree. **COUNTEREXAMPLE, [exact](subagents/onefamily_REPORT.md).** Such families do not always exist for SBO pairs: $P_7$ against a gammoid fails at $x=(\frac37,\dots,\frac37)$. That point still has a saturated simplex. So the method fails, and Question 1 remains open.

**PROVED, [Lemma 1, Theorem 2 and Corollary 3](subagents/cells_REPORT.md).** If WUC fails for an SBO pair, it fails at a point that lies in no proper SBO cell of either matroid. Cells built from nodes of bounded size do not cover all SBO matroids, already in rank three. **EXACT.** 464 of the 2,714 rigid types on nine elements have a point in no proper SBO cell. **SAMPLING.** Pairs of these types showed no failure at shared points. Question 1 remains open.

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

## Removing a whole state

**PROVED.** [Theorem 1](subagents/whole_REPORT.md) computes the largest removable mass of any possible state by rank slacks and proves signed recovery at a tight unit bound. For two-element states or complements, Theorem 2 permits arbitrary overlap when the graph joining pairs in competing parallel classes has components of size at most three, or four with both inputs excluding $M(K_4)$. This gives a hand proof of those cases of the companion’s Theorem B. Theorem 4 treats some three-element states by two lists of pairs from private contractions. [Exact replay](code/whole/README.md). The new hand proof above treats the full middle case. The general SBO question remains open.

## Current preprints and size-independent repair

[The two papers](../README.md) · [Verification guide](../VERIFICATION.md). [Main proof audit and numbering](subagents/publication_REPORT.md). Earlier reports retain their original numbering. The four-element results now appear as Theorem B and Corollary 12.1 of the companion. See the [companion audit and numbering](subagents/companion_REPORT.md).

**PROVED.** [Theorem 8.2 of the companion](subagents/oddcycles_REPORT.md) gives saturation for two-element states or their complements on arbitrarily many symbols, assuming SBO inputs and individual edge bounds on both sides. A one-sided exchange argument forces a walk that eliminates at least one of two odd cycles. [Exact checks](code/oddcycles/README.md). General coupled bounds and general SBO pairs remain open.

## Earlier computer-assisted proof for four shared elements

**COMPUTER-ASSISTED.** [Theorem 1](subagents/shared6_REPORT.md) gives WUC and affine ICP for size-$k$ sets with selected and omitted independence tests covering the ground set and sharing at most four elements when both inputs exclude $M(K_4)$ as a minor, or both final partners are SBO. [Corollary 6 of the original report](subagents/shared6_REPORT.md) allows three shared elements per block for arbitrary tests across any number of blocks under one global size constraint. The [exact replay](code/shared6/README.md) verifies all 171,983 starting bases of equations. Regular unimodular triangulability at four and the general SBO question remain open.

## Multiple prescriptions and overlapping tests

**PROVED, [companion draft](../theory/overlap.tex).** [Theorem 3.1](../theory/overlap.tex) characterizes when any distribution of independent prescriptions extends at every dominated feasible total. A failed hyperplane test gives a two-layer integral obstruction. Theorems A and 6.1 give regular unimodular triangulations for size-$k$ sets whose selected and omitted elements pass independence tests on two sets covering the ground set and sharing at most three elements, or at most two per block with arbitrarily many blocks. The inputs can be arbitrary matroids. The final partners can both be non-gammoid SBO of arbitrarily high connectivity.

**Boundary of the earlier argument.** Four shared elements allow an intermediate fractional vertex. The new proof above chooses other weights. [Replays](code/overlap/README.md) • [Internal referee audit of the earlier draft](subagents/completion_referee.md).

## Arbitrary-rank completion and triangulations

**PROVED, research draft.** [Theorem 7.1 of the manuscript](../theory/completion.tex) gives a regular unimodular triangulation for the common bases of $M=\bigoplus_v M_v$ and the elongation to rank $r(M)$ of any matroid $H$ of rank at most $r(M)$ with rank at most one per block. Both partners can have Vámos minors. This covers a structured class of SBO pairs in every degree. Arbitrary SBO pairs remain open.

[The full proof](subagents/growth_REPORT.md) also gives regular unimodular triangulations and integral capacitated packing for matroid-restricted $b$-branchings with arbitrary local matroids, including simultaneous prescribed profiles. [Exact checks](code/growth/README.md) include all maximal lower cells of four examples and a failure of arbitrary distribution preservation with two forced elements in a block.

## Computational evidence (floating-point screen, not exact proofs)

`code/tri4.cpp` is a certifier of ICP in all degrees for one SBO pair. It is sound up to floating-point rounding and relies on IDP, which is known for SBO pairs. It builds on `cover/climb.cpp` from the EliotCassidy/Maths repo.

1. Compute the lattice spanned by the common bases.
2. Build a regular triangulation from random quadratic heights h(B) = Σ_{e<f∈B} q_ef, starting from the lower-hull cell found by the primal simplex method.
3. Accept if every cell is unimodular.
4. Otherwise, check each non-unimodular cell recursively. A cone cone(B) is covered if B is unimodular, or if some common base v exists such that every replacement B_i←v with (B^{-1}v)_i > 0 is covered. These cones contain cone(B).

Control: it correctly refuses the Bruns–Gubeladze–Henk–Martin–Weismantel 10-vertex example, leaving 25 uncovered cones.

| Sweep | Pairs | Certified |
|---|---:|---:|
| 9–14 elements, rank and corank ≥ 4 | 349,450 | all |
| 11–15 elements, rank and corank ≥ 5 | 350,817 | all |
| Two hardest pairs from the counterexample subagent (`code/cand15*.txt`) | 2 | both |

Pairs come from random SBO generators: paving cores, duals, truncations, matroids induced through bipartite graphs, and direct sums. Affine dimension is at least 6.

A further control used arbitrary matroid pairs, where SBO was not required. There were 22,900 pairs on 8–11 elements with rank and corank at least 4 and affine dimension at least 6:

- 100 failed IDP.
- Every pair with IDP was covered.

This supports a stronger conjecture: if two matroids have a common-base polytope with IDP, then it has a unimodular cover, and hence ICP. The SBO hypothesis may matter only through IDP.

`code/desc.cpp` tests determinant descent: does every non-unimodular simplex S have a common base v with all barycentric coordinates below 1? It is false. There were 46 failures among 291,095 sampled bases. So a cover needs deeper recursion than one replacement step.

## Subagent results (see `subagents/`)

- **Theorem A (hand proof): the local-gammoid reduction is false.**
  - Take AG(2,3), k = 3, w = 1. Any N with B(N) ⊆ B(AG) and 1 ∈ 3B(N) has every pair of points on a line of at least three points.
  - By Sylvester–Gallai, N is not real-representable, so it is not a gammoid.
- **Theorem C.** B(M) ∩ {x(S) = 1} has ICP for every matroid M. This is the one-block partition case and is elementary.
- **Proposition B: block-split criterion.** It is strictly stronger than the Gijswijt–Regts coordinate split. It resolves the repo's 7-element split obstruction.
- **Open sufficient condition (G2).** Find gammoids N1, N2 whose common bases are common bases of M1, M2, with w ∈ k(B(N1) ∩ B(N2)). No counterexample has been found.
- **Counterexample constructions all failed.**
  - Steiner-system, spike and geometry restrictions are almost never SBO; M(K4) minors appear.
  - Thin adversarial SBO pairs were all covered.
  - Binary polytopes with 0/±1 facet normals and IDP were never uncovered in dimensions 6 and 7.
- **Suggested route to a proof.** Show that binary polytopes with 0/±1 facet normals in every chart and IDP always have a unimodular cover.

## Unimodular-cover route: reduction to one lattice lemma (see `split_saturation.md`)

- **Proved:** if Lemma SS (split saturation) holds, every face of every SBO common-base polytope has a weak unimodular cover. That implies ICP in every degree, so GR Question 1 would follow.
  - Lemma SS says: for each non-vertex p there are an element e and a vertex (q0, q1) of the split polytope D(p) whose minimal faces have lattices L0, L1 with L0 + L1 saturated.
  - Unlike GR Theorem 1, the argument needs no integral split.
- **Equivalent form:** the block indicators of four tight-set partitions generate Z^{E−e}.
- **Evidence:** Lemma SS held at all 4,169 sampled face points of 430 SBO pairs, on 8–13 elements. It fails, as required, on a non-IDP control pair.
- **Obstructions found:** some vertices of D(p) are bad (index 2), so a proof has to choose the vertex. The global paramodularity that would allow uncrossing never holds.
- **Not proved:** Lemma SS itself.

### 14–18 element sweep (rank and corank ≥ 6)
Stopped after about 8 hours. At this size a single pair can run for hours, and the time limit is only checked between pairs. The 8 pairs that reached the stage-3 cover check all came back with uncovered=0. No FAIL lines were printed. The remaining output was buffered and lost when the processes were stopped, so this is a small sample.
- **Update:** the subagent found an SBO counterexample on 8 elements (Example A, checked independently) to the "every e", "every vertex" and lexicographic forms. Lemma SS itself (some e, some vertex) still has no counterexample. It is now proved for dim ≤ 3 and for laminar or uniform M2. See `subagents/lemmaSS_REPORT.md`.
- **Update:** Lemma SS is verified for dim ≤ 4 (proved reduction to the 4-cube plus an exhaustive exact z3 check, `subagents/dim4_REPORT.md`). Example B, checked independently, shows that the choice of e has to depend on p. Open: dim ≥ 5.

## Update: proof-direction subagent on Lemma SS

See `split_saturation.md` (last section) and `subagents/ssproof_REPORT.md`. Lemma SS is still **open** in general.

**What is new:**

- **Example D**, verified independently: an SBO pair whose 6-dimensional polytope has split vertices of index 3 and 4. Lemma SS still holds at the tested point.
- **The class 𝒦** (sparse paving M1 with a pairing M2) has an exact local theory. In this class, Lemma SS and WUC hold for rank ≤ 5.
- **The dim-4 rule for choosing e fails in dim 5**, with an exact witness that I verified independently.
- **A correction:** the SBO tests in `code/checkA.py` and `code/checkB.py` were one-sided. They are now strict (`code/sbo_strict.py`), and Examples A and B remain SBO.

## Update: the conjecture holds for sparse paving SBO M1 with the pairing M2, in every rank

`subagents/conjP_REPORT.md` proves Conjecture P by hand: (N) ⇒ (PY), via a closest-corner antipodal-pair argument. I re-derived the proof myself, and I checked it independently with exact computation (`code/verify_ssproof/apex_check.py`: 5,760 points, m = 6–10, 0 failures).

The consequence is that every face of B(M1) ∩ B(partition into pairs) has a weak unimodular cover when M1 is sparse paving and SBO. Hence affine ICP holds in every degree for these pairs, in all ranks.

The general conjecture is still open. Pyramids alone fail in general (Example D), and Conjecture J / Lemma SS remain unproved.

## Update: paving and copaving SBO with the pairing, all ranks

`subagents/general_REPORT.md` extends the sparse-paving theorem to every **paving or copaving** SBO N, paired with the partition into pairs: WUC holds on every face, hence ICP in every degree, in every rank. I checked the proof by hand and with my own exact code (`code/verify_ssproof/pav_check.py`: 5,640 points, 0 failures).

The general conjecture remains open. Pyramids fail on general SBO pairs, so a proof must go through splits (Lemma SS or Conjecture R2s) or other joins.

## Update: paving M1 with any partition matroid M2 (R2s agent)

`subagents/R2s_REPORT.md`. I checked both new theorems by hand and with my own code (`code/verify_ssproof/cs_check.py`, `k3_check.py`).

- **Theorem CS.** For M1 paving and M2 any partition matroid, every split vertex has index 1 or 2, and the bad vertices are exactly "crossed squares". It follows that Lemma SS holds at every point with a fractional element outside all big hyperplanes.
- **Theorem K3.** For transversal sparse paving M1 against a partition matroid whose blocks all have size ≥ 3, pyramids exist at every interior point.

Both give interior-point results only, not yet ICP. They do not yet give ICP for a new class: that still needs Conjecture K3m (mixed block sizes) or Lemma SS for class 𝒫. The general conjecture remains open.

## Update: ICP for sparse paving SBO M1 with any capacity-1 partition matroid M2 (Theorem W)

`subagents/K3m_REPORT.md` proves Conjecture K3m. Combined with Theorem P, this gives a weak unimodular cover on every face, hence affine ICP in every degree, for every pair (sparse paving SBO, ⊕U(1,S_j)), with any block sizes and any rank.

- I checked the proof line by line. I found one small gap (the case x′ = x in Lemma E) and closed it; the argument is in `split_saturation.md`.
- I also checked it with my own exact code (`code/verify_ssproof/k3m_check.py`, `k3m_z3.py`, plus a control that shows the search can find failures).

The general conjecture remains open. Capacities ≥ 2, non-sparse paving M1 and general SBO pairs are still unproved.

## Update: families stress test (dims 6–9)

No counterexample was found among 1,317 strictly SBO pairs: transversal, gammoid, laminar and truncation families. An exact whole-face certificate gives a WUC, hence affine ICP, for 183 of 187 instances of dimension 6–9. I checked the certificate's logic and spot-checked 6 instances with my own code. See `split_saturation.md` and `subagents/families_REPORT.md`.

## Update: ICP for paving SBO M1 with any capacity-1 partition matroid M2 (Theorem W′)

`subagents/pavpart_REPORT.md` proves: if M1 is paving and SBO and M2 = ⊕U(1,S_j), with any block sizes and any rank, then every face has a weak unimodular cover, hence affine ICP in every degree.

- The new step is a short "antipodal pair" pyramid lemma that needs no SBO.
- SBO enters only through (N′) on faces whose blocks all have size 2.
- I checked the proof line by line and found no gap.
- I also checked it with my own exact code (`code/verify_ssproof/ap_check.py`): about 1.78 million pairs with 0 failures, plus a control.

The general conjecture remains open. Partition matroids with capacities ≥ 2, and general SBO pairs, are still unproved.

## Update: gammoid pairs are a known case; the open core is non-gammoid SBO (bridge report)

`subagents/bridge_REPORT.md`, checked against the paper by me: Gijswijt–Regts 2012 already prove ICP for two **gammoids** (their Thm 11, via TU flow polytopes). So the transversal, partition and laminar families tell us nothing about the open part. A counterexample must involve an SBO matroid that is not a gammoid.

- **New (proved, checked by me):** every face of a gammoid-pair polytope, and more generally every projection of a TU 0/1 polytope, has a weak unimodular cover.
- **Lemma CC (proved):** between two common bases of an SBO pair there is a unimodular cube of common bases, with one dimension per exchange cycle.
- **Adversarial search on SBO pairs (exact):** at most 3 of 6 coordinates fail at one point (dim 6), and Lemma SS never fails. I re-checked the best instance with my own code (`code/verify_ssproof/bridge_check.py`).

The general conjecture remains open.

## Update: sparse paving SBO × partition matroid with any capacities, |E| ≤ 12 (caps report)

`subagents/caps_REPORT.md` reduces the capacity case to two finite lemmas, A‴ and B‴, about at most five bases. Given those lemmas, a hand-proved apex rule (no SBO needed) supplies a good pyramid apex. The agent checked the two lemmas exhaustively for every spec with |E| ≤ 12, by z3 and by exact Farkas certificates. Hence **affine ICP for sparse paving SBO M1 × any partition matroid with |E| ≤ 12**. This result is computer-assisted.

- I checked the hand proofs (Prop 1.1, Lemma 5.1, Theorem 5.2 and the capture criterion).
- I also ran my own exact ray-exit test: 0 failures in about 76,000 pairs, plus a control that does find failures.

Open: the two lemmas for every |E|, general paving with capacities, and general SBO pairs. The general conjecture remains open.

## Update: sparse paving SBO × any partition matroid, every size (caps2 report)

`subagents/caps2_REPORT.md` proves the two lemmas A‴ and B‴ by hand, for every size, using one short inequality. This removes the |E| ≤ 12 limit, so **sparse paving SBO × any partition matroid has affine ICP**, with no computer assistance needed. I checked the proof line by line and tested it with my own exact random check (about 123,000 configurations, 0 violations, plus a control that finds failures).

The core, general SBO pairs containing a non-gammoid matroid, remains open. A dedicated agent is working on it.

## Update: first proved family with an arbitrary non-gammoid matroid (core report)

**Theorem SC** (`subagents/core_REPORT.md`, checked line by line by me): for any matroid M and any base H, conv(B(M) ∖ {H}) has a WUC on every face, hence affine ICP. Equivalently, the pair (L_H, M) satisfies GR Question 1 for every M, including the Vámos matroid and every non-gammoid SBO matroid. Here L_H, the matroid with the single circuit-hyperplane H, is a gammoid, so this pairs a non-gammoid with a very thin gammoid.

- I re-checked it with my own exact code: 528 points, 0 failures, plus a control on the degenerate case.
- The agent also reduced (sparse paving SBO M1, any SBO M2) to one conjecture, SS-conn, which no sample has contradicted.
- Example A turns out to be a gammoid pair, which leaves Examples B and D of unknown status.

Still open: several caps on both sides (SS-conn), and pairs where neither matroid is sparse paving. The general conjecture remains open.

## Update: reduction of the whole conjecture to Conjecture V (SS-conn report)

> **Correction (vconj report):** Conjecture V is **false** for SBO pairs, and even for a transversal × partition pair, where a WUC is a theorem. Theorem V stays true as an implication, but it cannot settle GR Question 1. See the next update.

`subagents/ssconn_REPORT.md` proves **Theorem V** (I checked it line by line):
- **Statement.** For any matroid pair, Conjecture V implies a WUC on every face, hence affine ICP.
- **Conjecture V.** At every point of every face, for some element e, one of the two matroid split polytopes has a vertex inside the other.
- **Why it matters.** Conjecture V needs no lattice index, so proving it for SBO pairs would settle GR Question 1.

The report also gives a 3-line proof of Theorem SC and an exact index formula for bad vertices.

**Evidence:**
- **The agent:** 378 exact instances involving non-gammoid SBO matroids, with 0 failures. Its controls fail only for the non-SBO M(K₄) configuration.
- **My own check:** 216 points and 17,280 vertices on Vámos pairs, with 0 failures, plus a control that fails as predicted.

SS-conn with several caps is not proved, and no counterexample was found. The general conjecture remains open.

## Update: Conjecture V is false; two caps and all Vámos pairs are settled (V report)

`subagents/vconj_REPORT.md`; I checked the proofs line by line and the counterexamples with my own exact code.
- **Conjecture V is false**, even for a transversal × partition pair, so it cannot prove the main conjecture. ICP is not threatened at either failing point: both lie in many unimodular simplices.
- **Theorem 2C:** for any matroid N and bases H, K with |H∩K| ≤ r−2, conv(B(N)∖{H,K}) has a WUC on every face, hence affine ICP.
- **Theorem GC:** if both base polytopes are unions of gammoid base polytopes, the pair has affine ICP. The Vámos matroid has this property, so all pairs built from Vámos matroids and gammoids are settled.
- **The core is now smaller and harder:** pairs containing an SBO matroid that is *not* gammoid-covered, such as AG(2,3) (rank 3 itself is covered by `../matroids/rank_three.md`; see the next update). Earlier zero-failure counts on Vámos-type pairs say little about it.

The general conjecture remains open, and no counterexample was found.

## Update: AG(2,3) with every rank-3 matroid, and first results inside the open range (AG(2,3) report)

`subagents/ag23_REPORT.md`; I checked the lemmas by hand, read the main program, re-ran part of it and tested the results with my own code.
- **Correction:** ICP for SBO pairs of rank ≤ 3 was already claimed in [`rank_three.md`](../matroids/rank_three.md). The open range is n ≥ 9 with rank and corank ≥ 4.
- **Theorem (computer-assisted):** for every rank-3 matroid N, SBO or not, B(AG(2,3)) ∩ B(N) has a WUC on every face, hence affine ICP.
- **Rank 4 and 5:** an exact prover settled all 903 pairs it was given. They include every labelling of C10 × C10 (n = 10, r = 4), a non-gammoid-covered SBO matroid on both sides. These runs rest on one program.
- **Conjecture Peel** (open): for SBO pairs one of two simple peeling rules always applies. It would settle GR Question 1. **Correction: it is false; see the next update.**

The general conjecture remains open, and no counterexample was found.

## Update: Conjecture Peel is false; the question becomes a bound on k (Peel report)

`subagents/peel_REPORT.md`; I checked the proofs line by line and the counterexamples with my own exact code.
- **Conjecture Peel is false**, for a strictly SBO pair with n = 15, r = 7 containing non-gammoids, and even for a gammoid pair, where a WUC is a theorem. ICP is not threatened: the failing point lies in an explicit saturated simplex.
- **The question in [`rank_four.md`](../matroids/rank_four.md) has answer no:** a connected strictly SBO pair with n = 9, r = 4 has an interior target with no single removable base.
- **Proved:** removing k bases at a time (Rule k\*) is, with k unrestricted, equivalent to a WUC. Removing one base is enough whenever at most one non-tight flat is critical, for any two matroids.
- **Conjecture Peel 2\*** (open): for SBO pairs, k ≤ 2 is always enough. It would settle GR Question 1. It holds at all the points that refute Peel, but has only sampled evidence in general.
- **Two pairs with n = 10, r = 5 are undecided:** the exact prover ran out of its node budget on them. (Settled in the next update.)

The general conjecture remains open, and no counterexample was found.

## Update: the two undecided pairs are settled, and Property T (Peel2 report)

`subagents/peel2_REPORT.md`; I checked the proofs line by line, read the new prover, and tested its main claims with my own exact code.
- **Both undecided pairs (n = 10, r = 5) have a WUC on every face**, hence affine ICP, by two independent programs. Each contains a certified non-gammoid. All 1267 hard pairs are now settled; the 1123 easier ones rest on `peel.cpp` alone.
- **Peel 2\* was not broken, and is not proved.**
- **Property T** (new) implies Peel 2\* at a point and is proved to pass to direct sums of any matroid pairs. This rules out the blocking that broke Conjecture Peel for any parts that have it, including the parts that were used there.
- **Conjecture T** (open): every SBO pair has Property T. It would settle GR Question 1. It holds in every case tested, but only 144 of the 1267 pairs are real tests of it. **Correction: it is false; see the next update.**
- **Proved for all SBO pairs:** every point p with Np integral for some N ≤ 4 lies in a saturated simplex. For ICP alone this is weaker than the degree-11 result already claimed in [`../README.md`](../README.md).

The general conjecture remains open, and no counterexample was found.

## Update: Conjecture T is false; saturated simplices for denominators up to 6 (convt report)

`subagents/convt_REPORT.md`; I checked the proofs by hand and the counterexamples and certificates with my own exact code.
- **Conjecture T is false as stated**, for a gammoid pair with n = 12, r = 6, and for a pair of non-gammoids with n = 20 (the non-gammoid part there is only a bystander). ICP is not threatened: one base can be removed at the failing point.
- **Property S′** replaces it. It may use any slack instead of the smallest one, it still implies Peel 2\* and a WUC, and it is proved to pass to direct sums and duals. **Conjecture S′** (open): it holds for all SBO pairs. Evidence is sampling only.
- **Proved for all SBO pairs, in every rank (computer-assisted, two checkers):** every point p with Np integral for some N ≤ 6 lies in a saturated simplex. For ICP alone this is weaker than the degree-11 result already claimed in [`../README.md`](../README.md). The same statement for all N would settle GR Question 1. N = 7 is open. **Limit:** the proof uses only 0/1 coordinates and IDP, and with these alone the statement is false at N = 10 (exact example in `split_saturation.md`). A proof for all N needs more matroid structure.

The general conjecture remains open, and no counterexample was found.

## Update: affine ICP in every degree on all faces of dimension ≤ 6 (all-N report)

`subagents/alln_REPORT.md`; I checked the hand proofs line by line and the computer part with my own checker.
- **Theorem D6 (computer-assisted):** for every SBO pair, in any rank and including non-gammoids, every face of dimension ≤ 6 of the common-base polytope has a WUC, hence affine ICP in every degree. Before, all degrees were known only up to dimension 5. A counterexample now needs a face of dimension ≥ 7.
- **Family:** any SBO matroid of corank ≤ 6 with any partition matroid with capacity-1 blocks. This contains connected non-gammoids in every rank ≥ 4.
- **Theorem BD (by hand, every rank):** for SBO pairs, integral points of dqQ split into q points of dQ whose entries differ by at most 1.
- **Lemma H:** facet normals of projected faces have entries 0, ±1. This is what separates common-base polytopes from the known ten-vertex ICP counterexample.

The general conjecture remains open, and no counterexample was found.

## Update: a reduction theorem, and connected non-gammoid pairs of unbounded rank and dimension (ngam report)

`subagents/ngam_REPORT.md`; I checked the hand proofs line by line and re-ran the computer part.
- **Theorem U (by hand, any two matroids).** Suppose the ground set splits as E1 | E2 so that, in both matroids, bases with the same |B ∩ E1| can be recombined freely. Then a WUC, or ICP in every degree, follows from smaller pairs, which are minors of the two matroids.
- **Consequence:** a smallest SBO counterexample has no such common split with both sides of size ≥ 2. In particular, no two elements are clones in both matroids.
- **New non-gammoid class (gluing by hand, base cases computer-assisted):** common truncations of direct sums of AG(2,3) pairs (any relabelling), one P7 pair, 40 hard rank-4 pairs, and any gammoids. Rank, corank and dimension are unbounded. Smallest example: 12 elements, rank 4, dim Q = 11, both matroids connected.
- **No counterexample:** 245 further non-gammoid pairs outside this class have a WUC, each decided exactly at all points by one program.

The general conjecture remains open. What is missing is a theorem for pairs with no common split.

## Update: separations in one matroid only, and what a smallest counterexample looks like (onesided report)

`subagents/onesided_REPORT.md`; I checked the hand proofs line by line and re-ran the computer part.
- **Theorem 5 (by hand, any two matroids).** Theorem U now needs the split E1 | E2 in M1 only, if M2 is a direct sum whose summands that cross the split respect it, and at most two of them cross. Main case: M2 a partition matroid with two crossing blocks.
- **Theorem 3 (by hand, any partner).** Relaxing a circuit-hyperplane, or a hyperplane whose r-subsets are all circuits, keeps a WUC and keeps ICP in every degree.
- **Theorem 7 (by hand).** In a smallest SBO counterexample, neither base polytope can be cut along a level hyperplane into two SBO ones. Up to small exceptions, neither matroid has a free or cofree element or is a truncation of an SBO matroid, and all clones are parallel or in series. If M2 is a partition matroid (capacity 1), every split of M1 with both sides ≥ 3 is crossed by at least three blocks.
- **New non-gammoid class (computer-assisted base cases):** 2-sums along trees, and truncated sums, of AG(2,3), small SBO matroids and gammoids, against partition matroids with at most two blocks crossing each split. Example: AG(2,3) ⊕₂ AG(2,3), 16 elements, rank 5, dim Q = 11.
- **No counterexample:** of 232 pairs that none of these reductions touches, 222 have a WUC at all points (one program); 10 timed out and are undecided.

The general conjecture remains open. What is missing: splits crossed by three or more blocks, and pairs with no split at all.

## Three crossing blocks and two rank-three summands

**COMPUTER-ASSISTED.** [Theorem O and Corollary O2](subagents/oct_REPORT.md) give a WUC, hence ICP in every degree, for a direct sum or 2-sum of two simple rank-three sparse paving SBO matroids against any capacity-one partition of the same rank. This covers two copies of AG(2,3) with any number of crossing blocks. The proofs use the lightest element and one or two bases meeting the critical line demands. Z3 and cvc5 both checked the same six systems. [Reproduction instructions](code/oct/README.md).

The MS-AG timeouts 4, 5 and 10 are covered. This gives 225 of 232 pairs in the onesided list, leaving seven RR timeouts. The general question is open.

[The octahedron example](subagents/oct_REPORT.md) rules out requiring matching state weights from two saturated simplices. **PROVED and checked exactly** on a 2-sum of two affine planes. The point has a global saturated simplex.

## Arbitrarily long rank-three lines

**COMPUTER-ASSISTED.** [Theorem L](subagents/long_REPORT.md) removes the sparse paving assumption from Theorem O for simple rank-three SBO summands. All eight new cases passed Z3 and cvc5 on one encoding. Direct sums with more summands reduce recursively if the current partition permits cuts with at most two crossing blocks, down to leaves of one or two such summands. Parallel copies within a block can be restored. Theorem R below handles arbitrary parallel classes. Unrestricted cuts and the full question remain open. [Checks](code/long/README.md).

## Removing a summand meeting four blocks

**PROVED.** A rank-three SBO summand meeting four current blocks can be removed, merging the surviving portions of those blocks. Parallel classes may span several blocks. [Proof and example](subagents/four_REPORT.md) · [Check](code/four/README.md). This gives an iterative rule for more than two summands. In the 27-point example all three cuts have at least four crossing blocks. The general question remains open.

## A rank test for a gammoid partner

**PROVED.** [Theorem H1](subagents/onechoice_REPORT.md) gives WUC for direct sums of arbitrarily many SBO matroids of rank or corank at most three against a gammoid when a recursive rank test holds. At each split one child must have gammoid rank exceeding its prescribed rank by at most one, or its complement must satisfy that bound. The proof uses a Hall cut in the matching graph. For a partition, rank-three summands with two internal blocks can be split off even if they touch many shared blocks. [Exact checks](code/onechoice/README.md) include three affine planes sharing five blocks and a nonpartition transversal. Unrestricted cuts remain open.

## Two arbitrary rank-three summands

**COMPUTER-ASSISTED.** [Theorem R](subagents/multi_REPORT.md) removes the simplicity assumption from Theorem L. Arbitrarily long lines and parallel classes spanning any blocks are allowed in either summand. Direct sums and 2-sums have WUC against all capacity-one partitions of matching rank. Z3 and cvc5 checked all 18 cases on the same encoding. [Checks and 24-element example](code/multi/README.md). Arbitrary systems with at least three summands remain open.

## Two connected non-gammoid partners

**PROVED.** [Theorem H2](subagents/opposite_REPORT.md) applies H1 to two different 2-sums, each joining an SBO matroid of rank or corank at most three to a gammoid. A rank and overlap bound controls the number of ports used in unrestricted matchings. The [17-element example](code/opposite/README.md) has two connected non-gammoids with no common product separation. All 3,649 common bases were recovered exactly. See TF below for the unrestricted attachment result.

## Two rank-three port summands in an arbitrary matching graph

**Theorem TN (COMPUTER-ASSISTED).** [Proof](subagents/twonet_REPORT.md) · [Verification](code/twonet/README.md). Two rank-three SBO summands have WUC against any gammoid of matching rank. Short integral slack representations and alternating paths bound the possible line counts. A removal can use three matchings. All 15 systems passed Z3 and cvc5 on one encoding. H1 can now stop at pairs of rank-three summands. For three, one passing cut suffices. Refining a partition at the target also covers arbitrary capacities if at most three blocks cross a summand, including a three-plane example with 40,824 common bases. In a minimal failure with three rank-three port summands all three must have critical lines. Unrestricted triples and general SBO pairs remain open.

## Two cores on either side of the graph

**Theorem TF (COMPUTER-ASSISTED).** [Proof](subagents/facing_REPORT.md) · [Verification](code/facing/README.md). Two SBO port summands of rank or corank at most three, in any orientation, suffice for WUC with arbitrary additional gammoid summands. This extends the two-summand stopping rule of H1 to mixed pairs and removes the numerical assumptions of H2. Opposite orientations use the same count systems as TN, with D6 for a seven-path case. The independent D6 checker accepted all 3,913 classes again. An 18-element example has two connected non-gammoids, no common product separation and 5,136 common bases. Its unrestricted counts range from one to five. Three arbitrary cores and the general SBO question remain open.

## Three active rank-three port summands

**Theorem T3 (COMPUTER-ASSISTED).** [Proof](subagents/trinet_REPORT.md) · [Verification](code/trinet/README.md). In a minimal failure with three arbitrary rank-three SBO summands in a matching graph, all three must be active and at least one must have multiple critical lines. A weighted inequality for one flat per summand works in arbitrary rank under a crossing-slack hypothesis. For three single critical lines a 27-row test checked by Z3 and cvc5 forces three extremal rows and a missing intermediate count. Strong exchanges then force incompatible class weights. This restricts a minimal failure because the residual point can change the critical lines. The multiple-line cases and the general SBO question remain open.

## Four critical lines in three summands

**Theorem T4 (COMPUTER-ASSISTED).** [Proof](subagents/double_REPORT.md) · [Verification](code/double/README.md). In a minimal three-summand failure with four critical lines the two single-line demands must sum to strictly less than two. The proof accounts for one further crossing line in the weighted inequality. Z3 and cvc5 checked the same 72-row system. A further [step comparison](subagents/double_REPORT.md#5-excluding-a-surviving-table) rules out a four-row table below the threshold. The full smaller-sum regime, more critical lines and general SBO pairs remain open.

## Choosing state weights first

**PROVED, Theorem J.** [Proof](subagents/histogram_REPORT.md) · [Verification](code/histogram/README.md). Suppose X,Y,T partition the ground set, M permits all permutations of Y and N all permutations of X. For at most two elements in T the common bases have a WUC in arbitrary rank. The proof chooses feasible state weights by private rank inequalities, recovers them integrally from tight equations and only then constructs independent supports. No SBO hypothesis is needed.

**EXACT example and PROVED extension.** A connected non-gammoid SBO pair of rank six, corank eight and dimension 13 has no common product separation. Independent local representations cannot agree on state weights even at an explicit interior point of degree 903. The global simplex there is saturated. The phenomenon extends on faces to unbounded ranks and coranks. General SBO pairs and the seven historical RR timeouts remain open here.

**PROVED, [Theorem J5](subagents/fivelabel_REPORT.md).** For SBO partners the remainder T can have three elements. Two distinct effective pairings of four active labels on the same side would force an M(K₄) minor. Minimizing the sum of the effective pairing weights gives a vertex permitting integral recovery. The proof needs only exclusion of this minor in both partners. A [13-element example](code/histogram/five.py) shows exactly why arbitrary vertex selection fails. Four remaining elements and the general conjecture remain open here.

## State weights on split-rigid pairs

**PROVED, [Theorem JF](subagents/marked_REPORT.md).** Mark three or four elements. If the total changes by at most one on every edge, the nonempty conditional families form matroid bases for all bit patterns, and the rank tests hold, there is a WUC in arbitrary rank. The proof uses the common bases themselves and requires no interchangeable sets.

**EXACT.** [Six examples](code/marked/README.md) pass, including a rank-six pair of dimension twelve. Both partners in each are connected split-rigid non-gammoid SBO matroids without any nontrivial product separation. For a seventh pair every fixed list of simultaneously roundable integer affine labels leaving a matroid at every state has at least nine entries. The general conjecture and the seven historical RR timeouts remain open here.

## Pair G and adaptive coordinates

**COMPUTER-ASSISTED, [Theorem JA](subagents/adaptive_REPORT.md).** Pair G has a WUC and affine ICP in every degree. At each step choose a coordinate or its complement, represent its whole positive state by at most two common bases, and recurse on the opposite coordinate face. The proof permits nonmatroid conditional families. [Exact verification](code/adaptive/README.md) passed for both label orders. A degree-54 example needs at least three bases for the unique smallest bit, while a different bit works with two. The general SBO conjecture and the seven historical RR timeouts remain open here.

## The limit of adaptive coordinate choices

**PROVED with finite exact checks, [JP+ and JL](subagents/prefix_REPORT.md).** For each d ≥ 3 there are connected non-gammoid SBO pairs of rank 4d−1 with no common product separation and an open set of interior targets where every coordinate and every complement needs at least d distinct bases in any representation. Thus increasing JA's two-base allowance to any fixed number cannot suffice. A matching lift proves WUC for the entire family. Split rigidity is not asserted. The general SBO conjecture remains open.

**EXACT.** [Two programs](code/prefix/README.md) check the 25-element example at degree 736. Every state weighs at least 240 and any base weighs at most 118. A full-dimensional saturated simplex contains the target.

## Local matching lifts for two trees of 2-sums

**PROVED, [JR](subagents/routing_REPORT.md).** Under a balance and directed path test the two trees can use one matching proof per block. The cuts of the second tree recover how much of each route traverses an edge of the first. This gives a reduction for WUC and for affine ICP at any fixed degree.

**COMPUTER-ASSISTED, JR+.** [Two exact cover checks](code/routing/README.md) give WUC for all even t ≥ 4 in a family of rank 4t and dimension 9t−1. Both partners are connected split-rigid non-gammoid SBO with different 2-sum separations and no shared product cut. At t = 4 there are 68,906,250 common bases.

**PROVED with EXACT inputs, JX.** A single matching lift by edge coordinates and complements needs at least t+1 non-gammoid summands if each has rank or corank at most five. For G one such summand plus any gammoids cannot suffice. Other lifts and the general SBO question remain open.

## Local matching lifts without product separations

**PROVED, [JC and the cycle lemma](subagents/cycle_REPORT.md).** When reversing the second transfer system and deleting one return arc gives an acyclic graph from its head to its tail, one pending edge suffices to assemble the local covers. A vertex of the matching fibre supplies the transfer totals. On suitable cycles a split-rigid descendant retains every activation that omits an arc in each traversal class.

**COMPUTER-ASSISTED, JC+.** For every even t ≥ 8 this gives WUC and affine ICP in every degree for pairs of connected split-rigid non-gammoid SBO matroids of rank 4t on 9t elements, with no nontrivial product separation in either partner. Descent preserves the whole intersection of dimension 9t−1. [Exact checks](code/cycle/README.md) include a separate determinant replay for 72 elements. The general SBO question remains open.

## Several simultaneous paths

**PROVED, [JS and JS2](subagents/switch_REPORT.md).** A unit-capacity cut test allows local JC covers at every block that no binary circulation can visit twice. The rest form a smaller matching problem. In branching and merging trees the matching edges record entire paths between the remaining blocks.

**COMPUTER-ASSISTED, JS+.** For every h ≥ 1 a ring of h modules requires 2h return arcs and can use all of them simultaneously, visiting each hub twice. The split-rigid representatives on 81h elements have rank 36h, dimension 81h−1, no nontrivial product cuts in either partner and WUC. Both partners are connected non-gammoid SBO. The construction uses descent preserving the full intersection.

**EXACT.** [A degree-four witness](code/switch/README.md) forces four dependent states at a hub if one records only incident arc and diagonal bits. Keeping the pairing gives a saturated global support. Arbitrary networks with two returns and the general SBO conjecture remain open.

## Two return arcs through many shared blocks

**PROVED, [JT](subagents/lanes_REPORT.md).** For stages joined in a ring by pairs of arcs, maximize the common mass using both lanes. At a stage attaining the smallest upper bound, any single-path pairing with the right margins works. This opens the ring for forest couplings. The proof covers arbitrary binary flow connectors with integral balances and shared blocks satisfying a six-state test.

**COMPUTER-ASSISTED, JT+.** For every h ≥ 1 just two return arcs can carry simultaneous paths through h shared blocks. The connected split-rigid non-gammoid SBO representatives have no individual product cuts, rank 36h, dimension 81h−1 and WUC. They exist by finite descent. [Exact verification](code/lanes/README.md) includes 390 transfer states at h = 2 and a half-integral maximum for a different state pairing at degree two. Unrestricted interactions between shared blocks and the general SBO question remain open.

## Networks with bypasses and arbitrary flow connections

**PROVED, [JU](subagents/junction_REPORT.md).** Remove the two-arc boundaries between stages. Four-terminal hubs with tagged covers and opposite replacement can be wired by any binary flow network when the tagged inequalities have unit differences, with one exceptional type at one hub. The three deficits from the unconstrained state maxima sum to at most the free mass. This allows a recursive split on one varying edge and signed recovery by forest elimination.

**COMPUTER-ASSISTED, JU+.** A different gate assignment on the rank-four seeds passes all three unit tests. For every h ≥ 1 two return arcs suffice in a family of rank 44h and dimension 99h−1 where either of two shared blocks can be visited twice while bypassing the other. Both partners are connected split-rigid non-gammoid SBO without individual nontrivial product cuts. [Exact verification](code/junction/README.md) covers the 202 tagged columns in two orders and checks 38 transfer patterns at h = 1. Arbitrarily many nonunit hubs with arbitrary wiring, general two-return networks and the SBO conjecture remain open.

**PROVED, JU-I.** At integral targets allow the original JT test at every hub. Affine ICP follows if at most one hub has a nonintegral cap and another cap below the free mass. In particular doubling an integral target suffices for these tests with the original JT gates. This gives no descent back to the original target in general.

## Two exceptional hubs with arbitrary wiring

**PROVED, [JV and JV-I](subagents/crossing_REPORT.md).** Allow one nonunit type at each of two distinct hubs. Drop both types in the split problem. Either a vertex satisfies both missing bounds or an edge crosses both limits of the second bound. At an interior point every term of the smaller group can be required to select one end in a specified pair. This recovers the split without either missing row. Under the original JT local tests everywhere, affine ICP holds at integer targets with q ≤ 2 in the notation of JU-I. The general bound on the dimension of dependencies improves to max(0,q−2).

**EXACT.** [Tests](code/crossing/README.md) include a degree-twelve example requiring the interior step for the chosen split and 162,540 cases on two small graphs. The method does not yet handle arbitrarily many exceptional hubs. The general SBO question remains open.

## Ordered caps and simultaneous equations

**PROVED, [JW](subagents/sequence_REPORT.md).** Allow arbitrarily many omitted types at different hubs. In some order require the cap at j to be at least the sum of the free masses through j−2. For integer targets use this test after rounding. At q = 3 it suffices that the largest rounded exceptional cap be at least the smallest free mass. A separate simultaneous test can work outside this condition.

**COMPUTER-ASSISTED, JW+.** For every h ≥ 3 the modified JU+ modules give a split-rigid non-gammoid SBO pair without individual product cuts and an integral target with q = h admitting an independent integer representation. [Exact tests](code/crossing/README.md) also include 136,377 three-omission cases and a degree-twenty example needing two added equations for the chosen split. The general simultaneous test and the SBO conjecture remain open.

## Choosing which group supplies each equation

**PROVED, [JY and JY-P](subagents/residual_REPORT.md).** Allow simultaneous equations from either group of a split, with a separate cap test for each group. A second reduction replaces two parallel edges between a hub and an ordinary node by a single bit. Any number of hubs with such neighbours may be removed before the JV test.

**PROVED obstruction with EXACT data.** At q = 3 a degree-28 target on an 81-element non-gammoid SBO pair defeats JW's first-group test at the unique smallest literal. Residual equations work at that literal and an alternative literal works without extra equations. The [28 common bases](code/residual/README.md) have coprime maximal minors 2 and 335. Even the two-group test can fail at a fixed literal for abstract caps, where JY-P succeeds.

## Three exceptional hubs and the geometry of a split

**PROVED, [JZ-A, JZ-B and JZ-R](subagents/polygon_REPORT.md).** Three exceptions work whenever two hubs share an edge. With separated hubs it suffices that the two omitted pairs away from a smallest hub each have end totals summing to the mass. Two linear feasibility tests or a numerical bound also cover unbalanced cases. A remaining failure of first-group recovery would require an edge with two displaced equations.

**EXACT.** Both earlier JY examples pass the comparison tests at an alternative literal. On a new 65-element SBO pair all five vertices of a specified polygon fail and a boundary equation works. The [checks](code/polygon/README.md) include a direct saturated representation and 56,295 shared-edge splits.

## Changing the splitting event at three exceptional hubs

**PROVED, [KA and KB](subagents/portsplit_REPORT.md).** KA uses an implication along a path or paired ends in an even graph with a smallest edge at an exceptional hub. KB splits on a two-end state. A cut through other capped hubs computes its attainable maximum and can recover the split mass. In particular three exceptions work if one exceptional hub has a retained cap at most both other omitted caps.

**EXACT.** On a 45-element SBO pair the chosen state has local cap twelve and maximum four, attained at a cut through two other hubs. [Checks](code/portsplit/README.md) include a direct degree-32 certificate, 16,997 cut cases and 26,730 literal comparisons. In a separate abstract test an omitted row lowers the maximum from nine to four.

## A cut with an unavailable equation

**PROVED, [KC](subagents/barrier_REPORT.md).** At three exceptional hubs a retained cap at one hub need only be at most the larger omitted cap at the other two. When the limiting cut charges a missing equation, its count identity bounds the pair sum in a split on one terminal. The proof also gives a test for cuts charging two omissions and restrictions on ordinary nodes in a minimal orientation failure.

**EXACT.** On a rank-18 SBO pair with 45 elements all nine KB state choices fail at a degree-44 target, before and after rounding. A literal split works, and twelve common bases give a saturated simplex. [Checks](code/barrier/README.md) also include 373,741 polygon sections.

## Three exceptional hubs with arbitrary wiring

**PROVED, [KD and KD-I](subagents/threshold_REPORT.md).** Three omitted types at distinct hubs now work without any retained-cap comparison. At a balanced pair one can constrain the overlap of two bits inside a child. If this fails, follow the parent edge until a retained demand meets a cut in that child. The cut is locally constant on approach and the demand decreases at unit speed, giving integral recovery. Under the JT tests this proves affine ICP at all q ≤ 3 targets and reduces the nullity bound to max(0,q−3).

**EXACT.** [Replay files](code/threshold/README.md) include a degree-42 target on a 53-element SBO pair with sixteen distinct common bases, a repair of the fixed JY §7 split and 16,933 local threshold crossings. Unrestricted q ≥ 4, unrestricted two-return networks and the general SBO conjecture remain open.

## Four exceptional hubs and three simultaneous intervals

**PROVED, [KE](subagents/triple_REPORT.md).** A positive child cut threshold works if both remaining omitted caps have enough room. A separate cap test handles arbitrary wiring and imbalances. Weighted minimization also gives simultaneous equations for some unbalanced triples with no joint zero.

**EXACT.** [Certificates](code/triple/README.md) cover three q = 4 targets on 60 and 70 elements and sweeps of 85,617 four-omission cases. A separate abstract split has no feasible edge and defeats both JY orders. Seven orientations provide a saturated alternative. Unrestricted q = 4 and the general SBO conjecture remain open.

## Nine elements without product separations

**COMPUTER-ASSISTED, [KF](subagents/nine_REPORT.md).** Of 52,092 3-connected rank-four SBO types on nine elements, 2,714 are split-rigid and have no nontrivial product separation. For pairs from this class WUC and affine ICP hold if both partners have at most 91 bases or if they share at most 55 bases. The dual rank-five statement follows. The [exact sweep](code/nine/README.md) covers 6,827,857 representatives, including every relative labelling for three certified non-gammoid types against one another.

**PROVED with EXACT instance, KF-P.** A pair with 67 common bases has an open set where no vertex can be removed to the boundary with an integral affine recovery equation. At degree 24, two vertices together give determinant −1 and a saturated eight-base representation exists. The general conjecture and the larger nine-element cases remain open.

## Covering each partner by cells

**PROVED, every rank, [gcnine](subagents/gcnine_REPORT.md).** Matroids whose base polytope is a union of gammoid base polytopes on some of their bases are closed under minors, duals, direct sums, truncation, bipartite induction, 2-sums and relaxation of stressed hyperplanes. Series-parallel networks suffice as cells. The seven-point matroid P7 is SBO and not covered in this way, so no matroid with a P7 or P7* minor is.

**COMPUTER-ASSISTED, KG.** With ten further nodes on seven or eight elements, 1,404 of the 2,714 rigid rank-four types on nine elements are covered. All pairs of the resulting 91 cell types were [verified](code/gcnine/README.md) in every relative labelling. So any two of the 1,404 types have WUC and affine ICP in every degree, without the base-count restrictions of KF. The 1,310 other types are open outside the ranges of KF, and so is the general conjecture.

## Coning over cells: non-gammoid nodes in every rank

**PROVED, Theorem C, [coning](subagents/coning_REPORT.md).** If every ray from every base of a matroid N reaches a smaller cell through a wall at lattice height one, N can be used as a node. Any two matroids built from such nodes and gammoids by direct sums, 2-sums, duals, minors, bipartite induction and contraction have WUC and affine ICP in every degree, in every rank and relative labelling. The condition concerns one matroid at a time.

**PROVED, P7.** P7 satisfies it, by a hand argument with two cases. This settles P7 against every gammoid or gammoid-covered matroid, P7 against P7 in every labelling, and arbitrary sums and trees of 2-sums of copies of P7, P7* and gammoids. A line criterion gives further rank-three nodes of any size.

**COMPUTER-ASSISTED.** All connected SBO matroids on at most seven elements and 599 of the 602 connected SBO types of rank three or four on eight elements are in the class, as are 1,227 of the 2,714 rigid nine-element types ([verification](code/coning/README.md)). Three eight-element types were left open here and are treated next.

**PROVED, Theorems W and SP, [weak nodes](subagents/weak_REPORT.md).** If one matroid contains a single exceptional node, its base may be chosen by averaging, so a weaker condition is enough. A sparse paving matroid of rank r satisfies it if its minors of rank r′ on 2r′ − 1, 2r′ or 2r′ + 1 elements do.

**PROVED up to a finite check on at most seven points, Theorem T3.** Every rank-three matroid without M(K₄) minor qualifies, on any number of elements. So every SBO matroid of rank three has WUC and affine ICP with every member of the class above, in particular with every gammoid.

**COMPUTER-ASSISTED.** The rank-four exception qualifies too. So every SBO matroid on at most eight elements is settled against the whole class ([checks](code/coning/README.md#weak-nodes)). Pairs with several exceptional nodes and the general conjecture remain open.

## Several exceptional nodes

**PROVED, [reduction](subagents/multiweak_REPORT.md).** For any number of rank-three SBO nodes, WUC follows if at every interior target some common base on the side of the smallest coordinate meets every critical line. Such a base exists unless the common bases satisfy a certain linear certificate, which forces a large slack at some node, however many nodes there are. This is **conditional**: it needs Conjecture J, that the certificate is the only obstruction, and an extension to nodes with two critical lines.

**PROVED, negative.** A simpler lemma with one forbidden line per node fails for two nodes, although random searches had found no exception. **EXACT:** with one, two and three nodes the critical ratio can be as small as 3, 5/2 and 7/3, against the needed 2 ([checks](code/multiweak/README.md)). **SAMPLING:** Conjecture J had no exception in about 20.9 million correlated test systems. Sums of any number of rank-three SBO matroids against a general gammoid, and the general conjecture, remain open.

**PROVED up to a finite check on seven points, [Theorem 7](subagents/multiweak_REPORT.md#5-two-weak-nodes-an-exchange-proof).** WUC and affine ICP hold in every rank and labelling for two matroids built from gammoids, P7, P7* and other SBO nodes of the earlier class, together with **at most two** weak nodes in total whose long lines have three points, such as X₇, X₈, AG(2,3) and Pappus. The two nodes may be on different sides. **PROVED, Theorem 6:** for any number of such nodes, if no good base exists, the critical slacks add up to at least min(4s, 1 + s). The proof uses strong orderings of both matroids, and the constant 4 is attained.

**PROVED up to the same check, [Theorem 10](subagents/y8pair_REPORT.md#2-three-nodes-of-rank-three).** The same holds with **at most three** such weak nodes. **COMPUTER-ASSISTED, [Theorem 11](subagents/y8pair_REPORT.md#3-y₈-and-one-node-of-rank-three).** It also holds with one node Y₈ of rank four and at most one such node, on either side. The finite part has 8,501 cases with integer certificates, checked by a second program ([checks](code/y8pair/README.md)). Four or more weak nodes, and the general conjecture remain open.

**COMPUTER-ASSISTED, [Theorem 25 and Corollary 26](subagents/twonode_REPORT.md).** The same holds with **two copies of Y₈**, on the same side or on different sides. So up to **two nodes may be any SBO matroids on at most eight elements**, with all others from the earlier class. Lemma 27 states the exchange rule for two nodes at once. It is proved for any two SBO nodes. The finite part has 1,832 cases with 3,857,992 systems, all checked by a second program that also verifies that the cases are complete ([checks](code/twonode/README.md)). Three copies of Y₈, two nodes on nine elements and the general conjecture remain open.

## One arbitrary node

**COMPUTER-ASSISTED, [Theorem 12](subagents/onenode_REPORT.md).** All nodes may be from the earlier class except one, which may be **any SBO matroid on at most nine elements**. WUC and affine ICP then hold in every rank and labelling. So every SBO matroid on at most nine elements is settled against every gammoid and every SBO matroid covered by gammoid polytopes, including the 1,310 rigid types left open by KG. The exceptional node may also be any SBO sparse paving matroid of rank or corank four, on any number of elements.

The proof turns "every base is bad" and the exchange paths into a finite question about one matroid. The partner no longer appears. **EXACT:** the question has the answer needed for 52,090 of the 52,092 3-connected types of rank four on nine elements, with every proof tree checked by a second program. The other two are covered by gammoids ([checks](code/onenode/README.md)). **CONJECTURE N:** the same holds for every SBO matroid as the exceptional node. Two arbitrary nodes, for example two SBO matroids on nine elements outside the class, and the general conjecture remain open.

## One sparse paving node of arbitrary rank

**PROVED, [Theorem 15](subagents/nodecube_REPORT.md#1-theorem-15).** Conjecture N is equivalent to WUC for all SBO pairs. Pairing elements of one matroid with copies in the dual of the other reduces the general problem to a partition into pairs. The exceptional matroid can even have arbitrarily high connectivity and the all-halves point in its relative interior.

**PROVED with computer-assisted base cases, [Theorem 16](subagents/nodecube_REPORT.md).** Allow one SBO sparse paving node of **any size and rank** among gammoid-covered nodes, P7 and P7* in the two presentations. Then WUC and affine ICP hold in every degree. Exchange cubes force either a single removal or two adjacent traces with determinant-one recovery. A simultaneous cell on P7 handles the latter. Proposition 17 gives a sufficient condition on two traces for more general partner nodes. The [independent checker](code/nodecube/README.md) verified all 138 small proof trees. The full class 𝒦ˢ in the two-vertex step, general Conjecture N and the general SBO question remain open.

## One paving node and compatible rank bounds

**PROVED with computer-assisted base cases, [Theorems 18 and 19](subagents/pavingnode_REPORT.md).** The exceptional node may now be any SBO paving matroid or its dual, in every rank and size, among the nodes of Proposition 17. In particular WUC and affine ICP hold against every gammoid. A more general sufficient condition allows both short circuits and large hyperplanes. The proof uses a unique blocking inequality, a two-vertex removal with unequal height changes, and a square on which certain elements must stay fixed.

**COMPUTER-ASSISTED, Theorem 20.** A further ten-element split-rigid node with a P7 minor qualifies by its own tree. Neither it nor its dual is paving. [Replay](code/pavingnode/README.md) includes all 2,131 nine-point candidates for the reduction, the ten-point tree and twenty minors. The general SBO question and unrestricted Conjecture N remain open.

## Compatible rank bounds without extra gap conditions

**PROVED with computer-assisted base cases, [Theorem 21](subagents/mixedgap_REPORT.md).** One rank-r SBO node described by the box, rank equation and integral rows y(S) ≤ a_S with a_S + a_T ≥ r + |S ∩ T| for distinct rows gives WUC and affine ICP among Proposition 17 partners. This removes every additional gap and labelling requirement of Theorem 19. It covers the mixed zero-gap example of Theorem 20 directly. A matching of improving exchanges at minimum blocking height leads to two groups of equal size. The proof excludes the resulting balanced choices by SBO pair IDP or an additional forced exchange. The [exact replay](code/mixedgap/README.md) checks 662 connected types through eight elements. Arbitrary SBO nodes, in particular the general paired reduction of Theorem 15, remain open.

## One nested pair beyond compatibility

**PROVED with computer-assisted base cases, [Theorem 22](subagents/nested_REPORT.md).** Allow one size r−1 circuit inside one size r+1 hyperplane in the exceptional SBO node, with all other rows compatible circuit-hyperplanes. WUC and affine ICP hold among Proposition 17 partners. Two simultaneous blockers are handled in the removal polygon. The matching argument then leaves a rank-four case settled by hand. The [exact example](code/nested/README.md) is split-rigid with a P7 minor and two facets of gap −2. General incompatible lists and arbitrary SBO pairs remain open.

## Two nested pairs and a reduction for more groups

**PROVED with computer-assisted base cases, [Theorems 23–24](subagents/clusters_REPORT.md).** Allow up to two special groups at one exceptional SBO node among Proposition 17 partners. Each group consists of a circuit of size r−1 inside a hyperplane of size r+1, or either row alone. Other rows are circuit-hyperplanes, and all cross-group gaps must be nonnegative. WUC and affine ICP hold in every degree. For more groups it suffices to exclude a coordinate minor of rank five on ten or eleven elements up to duality, with at least three special groups and one surviving nested pair.

**EXACT.** [Replay](code/clusters/README.md) includes 623 connected rank-three types and 450 selected rank-four types on nine elements. A ten-element split-rigid example with a P7 minor has four indispensable special facets. Theorem 29 below closes the remaining small configurations for these groups.

## Arbitrarily many nested pairs at one SBO node

**PROVED with computer-assisted base cases, [Theorem 29](subagents/groups_REPORT.md).** The rank-five steps on ten and eleven elements in Theorem 24 both close by hand. Allow any number of groups at one exceptional SBO node among Proposition 17 partners. Each group is a circuit-hyperplane, a size r−1 circuit nested in a size r+1 hyperplane, or either special row alone. Require nonnegative gaps across groups. WUC and affine ICP follow in every degree. The [exact checks](code/groups/README.md) include a forced pair of bases on which every candidate strong ordering fails. Other incompatible groups, unrestricted Conjecture N and arbitrary SBO pairs remain open.

## Several hyperplanes through a common circuit

**PROVED with computer-assisted base cases, [Theorem 30](subagents/star_REPORT.md).** One exceptional rank-r SBO node may have a single size r−1 circuit in arbitrarily many size r+1 hyperplanes with disjoint extra pairs, plus compatible circuit-hyperplanes. This also works dually. Among Proposition 17 partners WUC and affine ICP hold in every degree. The leaves have gap −1 with one another. At minimum circuit slack their residual slacks still separate competing blockers.

**EXACT.** [Replay](code/star/README.md) includes 1,610 nine-element types and a ten-point split-rigid example with a P7 minor and three mutually incompatible indispensable facets. Theorems 31–32 below handle two such families and reduce further families to small minors.

## Two stars at one exceptional node

**PROVED with computer-assisted base cases, [Theorems 31–32](subagents/forest_REPORT.md).** Allow two stars of Theorem 30, independently in either orientation, with compatible circuit-hyperplanes and nonnegative gaps across groups. WUC and affine ICP hold in all degrees among Proposition 17 partners. For any number of stars it suffices to exclude a coordinate minor with at least three special groups and some star with at least two leaves, of rank and corank (4,6), (5,5) or (5,6) up to duality. The report gives a direct sufficient test using five rows.

**EXACT.** [Replay](code/forest/README.md) includes 192 additional nine-point types and a ten-point split-rigid example with a P7 minor and six indispensable special facets. Theorem 52 below closes the remaining sizes.

## Two sparse paving nodes of any size

**PROVED, conditional on small minors, [Theorem 36](subagents/twopaving_REPORT.md).** At most **two** exceptional nodes, on the same side or on different sides, may be sparse paving SBO matroids of any rank and size, if their minors of rank r′ on n′ elements with |n′ − 2r′| ≤ 1 are in 𝒦ˢ. All other nodes are in 𝒦ˢ. WUC and affine ICP hold in every degree. The proof has no case lists. It cuts all exchange paths at both nodes (Lemma 33) and shows that the two critical heights add up to at least a + b − 2 on every base with g = 1 (Lemma 34).

**Checks.** The two lemmas are tested exhaustively in the abstract exchange model by two programs, and by sampling on real systems ([replay](code/twopaving/README.md)). **OPEN:** two sparse paving nodes without the hypothesis. The missing case is a node with |n − 2r| ≤ 1, mainly one with two critical rows. It is partly settled below. General SBO pairs remain open.

## A sparse paving node inside the band next to one outside

**PROVED, conditional on minors of bounded size at one node, [Theorem 41](subagents/band_REPORT.md).** Two exceptional nodes, on the same side or on different sides, may be sparse paving SBO matroids A and B of any rank and size, among Proposition 17 partners. For B all minors with |n′ − 2r′| ≤ 1 must be Proposition 17 partners, for A only those **on at most 16 elements**. A itself may have |n − 2r| ≤ 1 and several critical rows. WUC and affine ICP hold in every degree.

**Checks.** [Replay](code/band/README.md): the exchange lemmas in the abstract model, one of them on real systems, and the final inequalities. **OPEN:** the small sizes at A, and general SBO pairs. Both nodes with |n − 2r| ≤ 1 at once are treated next.

## Two sparse paving nodes, only minors of bounded size matter

**PROVED, conditional on minors of bounded size, [Theorem 45](subagents/bothband_REPORT.md).** Two exceptional nodes, on the same side or on different sides, may be sparse paving SBO matroids of any rank and size, among Proposition 17 partners. The only hypothesis is that their minors of rank r′ on n′ ≤ 163 elements with |n′ − 2r′| ≤ 1 are Proposition 17 partners. WUC and affine ICP hold in every degree. Both nodes may have |n − 2r| ≤ 1 and several critical rows.

**Checks.** [Replay](code/bothband/README.md): the finite claims by two programs without shared code. The theorem itself is not sampled, since new cases have at least 164 elements at each node. **OPEN:** the band sizes up to 163 as exceptional nodes, more than two such nodes, other SBO nodes, and general SBO pairs.

## Two paving nodes with one critical row each

**PROVED, conditional on minors, [Theorem 48](subagents/widepaving_REPORT.md).** Call a paving matroid *wide* if n ≤ 2r − 2, or if any two hyperplanes with at least r points have together at most n − 2 points. Two exceptional nodes, on the same side or on different sides, may be paving SBO matroids of any rank and size, or duals, among nodes of 𝒦ˢ, if all their minors that are not wide are in 𝒦ˢ. WUC and affine ICP hold in every degree. The sum inequality for two nodes (Lemma 46) holds for all paving nodes. In corank four, for any rank, the hypothesis only concerns Y₈ and minors of rank five on nine elements (Corollary 49, computer-assisted).

**Checks.** [Replay](code/widepaving/README.md): the sum inequality exactly in the exchange model and by sampling, and the theorem by sampling. **OPEN:** paving nodes that are not wide, more than two such nodes, other SBO nodes, and general SBO pairs.

## A sparse paving node next to a paving node

**PROVED, conditional on minors, [Theorem 51](subagents/mixedpaving_REPORT.md).** Each of two exceptional nodes among Proposition 17 partners may be a sparse paving SBO matroid of any size whose minors with |n′ − 2r′| ≤ 1 on at most 163 elements are such partners, or a paving SBO matroid whose minors that are not wide are such partners, or a dual. The new case has one node of each kind, and the sparse paving one may have several critical rows. WUC and affine ICP hold in every degree.

**Checks.** [Replay](code/mixedpaving/README.md): the facts on forbidden traces and the constants exactly, and the exchange lines by sampling on random matroids. The theorem itself is not sampled, since new cases have at least 164 elements at one node. **OPEN:** paving nodes that are neither sparse paving nor wide, more than two exceptional nodes, other SBO nodes, and general SBO pairs.

## Arbitrarily many stars at one exceptional node

**COMPUTER-ASSISTED, [Theorem 52](subagents/multistar_REPORT.md).** Allow arbitrarily many stars of Theorem 30, independently oriented, with compatible circuit-hyperplanes and nonnegative gaps across groups. WUC and affine ICP hold in all degrees among Proposition 17 partners. This closes the rank-four step on ten points and both rank-five steps on ten and eleven points, including the duals.

**EXACT.** The [replay](code/multistar/README.md) checks 23,443 witness systems with 46,907 integer certificates. In 14 graph cases the proof transfers a forced relaxed trace across a coloop and loop to the opposite literal value. This lemma works without the star hypotheses. Incompatibilities across groups, unrestricted Conjecture N and the general SBO question remain open.

## Paired transfers and two nodes beyond paving

**PROVED, [Lemmas 53 and 55](subagents/transfer_REPORT.md).** The forced relaxed flip of Theorem 52 alone fails on M ⊕ L*. Keeping both matroids gives an edge transfer through simultaneous tight blocks with at most two exchanges at every compatible node. Any fractional cover of failed single-ray steps by strict rank-row obstructions has weight greater than two.

**COMPUTER-ASSISTED, Theorem 54.** For any T there are interior targets with minimum literal s > 5/12 where every face of dimension below T has mass less than s in every representation. This holds for the paired reduction and for two arbitrarily highly connected non-gammoid SBO partners with indecomposable common polytope. The [exact replay](code/transfer/README.md) finds an edge removal at the minimum literal on KF-P and all eight paired Rule 1′ targets. The obstruction is to a universal bounded-face rule.

**PROVED conditional on minors, Theorem 56.** Two compatible SBO nodes with rank deficits and size excesses at most D work among gammoid-covered partners if each narrow coordinate minor with maximum of rank and corank below 515D−218 is a Proposition 17 partner. Narrow means some pair K,L has c_KL < m_K + m_L as in §4. If one node passes this test on narrow minors of all sizes, the other partners may all satisfy Proposition 17. WUC and affine ICP follow, using Theorem 21 with its computer-assisted base cases. Removing the minor hypothesis and the general SBO question remain open.

## Simultaneous transfers across high-dimensional faces

**COMPUTER-ASSISTED, [Theorem 58](subagents/sync_REPORT.md).** Both families of Theorem 54 have WUC and affine ICP at **every target**, for any number of KF-P copies and every allowed padding size. This includes the paired construction and two arbitrarily highly connected non-gammoid partners with indecomposable common polytope. The [exact replay](code/sync/README.md) certifies 527 local cells. Proposition 59 gives a separate integral recovery at the original targets. Two vertices carry the minimum literal mass although their smallest common face has unbounded dimension.

**PROVED, Theorem 57.** Both padding operations preserve WUC under two local tests. At proper nonempty cyclic cuts require gammoids for the dual restriction and contraction. When one side remains whole, require WUC on the local cells obtained by rounding the part counts to consecutive integers. A flow coordinates all blocks, and coupling by forests recovers integral weights. Removing the local hypotheses and the general SBO conjecture remain open.

## Non-gammoid proper cuts

**PROVED, [Theorems 60–61](subagents/defects_REPORT.md).** Paired padding has WUC exactly when each block passes on its own, without the gammoid assumption. This equivalence also holds separately for affine ICP in each degree. For both constructions of Theorem 57 the proper cuts may use 𝒦ˢ presentations. The two sides can group the same leaves differently by direct sums, truncations and dual truncations.

**COMPUTER-ASSISTED, Corollaries 62 and 64 and Theorem 63.** Arbitrarily many SBO leaf pairs on at most eight points work without new tests. The families include a ten-point split-rigid pair with forced P7 cuts, and compatible nodes of unbounded rank paired with gammoids. [Exact verification](code/defects/README.md) covers 536 rounded cells and 238 paired cost cells. A degree-100 target forces two cuts for which even pointwise gammoid replacement fails. Arbitrary intact pairs and the general SBO question remain open.

## Small slacks on the unrestricted zero-cost face

**PROVED, [Theorems 65–66 and Corollary 67](subagents/seven_REPORT.md).** For any binary IDP polytope, integral slacks one and two transfer independence modulo two from a common zero face. Use rows of value at most three on the homogeneous span of the minimal face. If their common kernel has dimension at most one, or two with a simultaneous zero vertex, the target has a decomposition independent modulo two and therefore affinely independent. This applies on Theorem 60's zero-cost face without any restriction on the SBO block. It includes all degrees with each minority coordinate count at most three.

**EXACT.** [Verification](code/seven/README.md) covers a two-parameter family on the nine-element KF-P pair and the endpoint switch in the proof. Saturation at denominator seven and general SBO affine ICP remain open. The next case in the proof has two kernel directions and no simultaneous zero vertex.

## Two free directions without a common zero vertex

**PROVED, [Theorem 68 and Corollary 69](subagents/descent_REPORT.md).** For affine ICP the common zero vertex condition in Theorem 66 is removed. In any binary IDP polytope, slacks of value at most three suffice when they leave kernel dimension at most two on the homogeneous span of the target's minimal face. This covers any SBO pair with at most two coordinates having minority counts above three.

**Proposition 70.** A minimum-area pair in a failure of the stronger modulo-two test must merge, and its combined difference before merging must be divisible by four. [Exact checks](code/descent/README.md) cover a degree-22 target on G and a nine-vertex merger example. The full modulo-two extension and the general affine ICP conjecture remain open.

## Two interacting components in kernel dimension three

**PROVED, [Theorem 71 and Corollary 72](subagents/line_REPORT.md).** With no common zero vertex, a failure cannot persist through parity replacements involving only one or two closed components. In kernel dimension three a failure must reach an optimal decomposition with three closed components. The span of the unchanged outside columns intersects the kernel in a line.

**PROVED, Theorem 73.** For arbitrary SBO pairs allow three coordinates with minority counts above three and require no simultaneous zero of the other smaller literals on the minimal face. Then affine ICP holds through degree 15. A failure in this class needs at least 16 copies outside tripled vertices after unit removals. [Exact checks](code/line/README.md) include a dimension-three kernel at degree 22 on G. The full kernel-three case and the general SBO question remain open.

## Three-component replacements and small integral slacks

**PROVED, [Lemma 74](subagents/orbit_REPORT.md).** In a failure, a parity replacement leaving two closed components forces the same rows to be selected again. With three components one can test both ends of a transition by following real coefficients until a vertex drops out.

**COMPUTER-ASSISTED, Theorem 75 and Corollary 76.** For a binary IDP polytope, take integral nonnegative slacks of value at most three whose common kernel on the homogeneous span of the minimal face has dimension three and contains no vertex of that face. Affine ICP holds through degree 18 or in all degrees up to face dimension 10. For binary slacks the bounds are 19 and 11. For arbitrary SBO pairs with three exceptional coordinates, all remaining minority counts at most three and no common zero of the chosen smaller literals, the bounds are **22 and 14**. [Exact enumeration and checks](code/orbit/README.md) track bit counts across successive replacements. The common-zero case, unrestricted kernel dimension three and general SBO remain open.

## Cycles of intact row groups in arbitrary degree

**PROVED, [Lemma 77](subagents/intact_REPORT.md).** A cycle keeping all row groups intact must change at least two unordered pairs of partition sums in one step. When the differences span the kernel, groups with collinear choices can be projected away.

**COMPUTER-ASSISTED, Theorem 78 and Corollary 79.** In a failure with kernel dimension three and no common zero vertex, an intact cycle on three groups needs at least eleven distinct partition sums and at least five steps. At five steps it needs at least twelve individual group selections. Thus if all reachable replacements from a three-group optimum stay intact and use at most ten sums, affine ICP holds, with no degree bound. In dimension h an intact cycle on h groups needs at least 2h+4 sums. [Exact verification](code/intact/README.md) uses formal vectors and tests the possible lattices. More choices, splitting or merging groups and the general SBO conjecture remain open.
