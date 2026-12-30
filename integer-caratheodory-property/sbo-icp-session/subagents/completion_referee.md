# Internal referee audit of the branching manuscript

**Assessment.** I found one overstatement in the abstract of [the audited revision](https://github.com/EliotCassidy/Maths/blob/a81eb82/integer-caratheodory-property/theory/completion.tex) and several points where the reader could reasonably infer a stronger conclusion than the proof gives. I found no counterexample to the numbered results or gap requiring weaker hypotheses there. The [revision](../../theory/completion.tex) incorporates the clarifications. This is a self-audit, with no external referee or priority determination.

**EXACT.** [Replay and scope](../code/overlap/README.md). The new direct forest enumeration agreed in all 921,600 cases. The original triangulation, prescribed-total and free-capacity transcripts replayed unchanged. Neither enumeration establishes the general claims.

## Findings and proposed disposition

1. **Qualify completion in the abstract.** The phrase “within the available capacities” can be read as applying to arbitrary raw upper capacities. With one nonroot of required degree two, one available incoming arc suffices for a first arrival and cannot furnish a full local base. Even when a full packing exists, a raw capacity on a matroid loop can admit an unusable arrival. For example take three arcs from the root with a rank-two matroid having one loop and two coloops, all capacities one. Lemma 5 actually fixes an aggregate satisfying the local scaled base constraints. The abstract now says so. Theorem 8 selects a suitable aggregate under upper capacities.
2. **Distinguish designated forest membership from final membership.** The proof of Lemma 7 only rules out later use as a forest arc along a rejected path. No restriction on arbitrary decorations should be inferred. The argument in Theorem 6 first optimizes the designated witness weights in the full decorated fiber. Every such distribution is completable by Lemma 5. Only then are ties broken on residual bases. The revised text separates these steps.
3. **Keep the cost and integrality quantifiers.** Theorem 8 concerns nonnegative masses, and integral masses and capacities for integrality. Unit capacities give disjoint packing with integral masses. Costs are linear on aggregate arc use. Different costs for different labels, equitable sizes and polynomial-time construction of the triangulation do not follow. A fixed finite list may be exponentially long.
4. **Preserve the distinction between the local model and the literature.** The draft allows local rank below the bound. The [matroid-restricted formulation of Kakimura, Kamiyama and Takazawa](https://arxiv.org/pdf/1802.02381) uses local rank equal to the bound. The adjusted wording marks the extension. The proof discards a label exceeding a local rank because its contribution to the whole-head inequality has a strictly positive shortfall. No other label can cancel it.

## Attempts to break the proof

### Lemmas 3 and 4 — coherence, lattice and layer totals

An infinitesimal chosen separately at each target would prove no regularity statement. Here the support transfer works because the null direction from an optimum to a competitor is nonnegative off that support. Feasibility at any representative with exactly that support follows by taking a sufficiently small positive step. One ordinary choice of height therefore works across all fibers. On a lower face the supporting plane makes every nonnegative combination optimal in its own fiber by homogeneity. Integral recovery on the cone alone would leave a lattice question, but shifting by the sum of the columns takes every integer vector in their span into the cone. The argument uses the full relative lattice.

At a layer vertex, replace tight sets by a maximal chain **within each layer**. Consecutive differences are disjoint, including when a layer has zero mass. A coordinate at zero gives a unit row. The rank argument concerns this transformed active system at the vertex. It does not assert total unimodularity of the entire inequality description. Recursive deletion and contraction only invoke the already established selection of layer totals before recursing on fewer elements. There is no circular use of a triangulation theorem.

### Lemmas 5–7 — the distribution and the cut proof

A designated nonloop can reduce the rank of a set missing it. The rank loss on $S$ is one exactly when the designated element belongs to its closure. Enlarging $S$ to the common closure preserves all quotient ranks and marks exactly those losses. Whole-block equality is essential. The [companion result](overlap_REPORT.md) proves a converse for arbitrary prescriptions and gives integral obstructions when this reasoning fails.

In the cut update the apparent dangerous event is an increase of slack when the demand falls. That event requires the head to be in the set and the old reached set to miss it, so entering capacity drops by the same amount. A cut meeting the old reached set and entered by the arc loses slack. These are all possibilities. The intersection used in the progress proof both meets the reached set, by strict uncrossing, and contains the outside head. It is proper because it omits the tail. Thus the positive test is genuine. The extremal cases $R=V$, zero capacity, zero mass and repeated root sets do not require singleton tightness.

The fresh audit enumerates all directed forests of the loopless complete four-vertex graph by incoming degree and reachability. For each ordered pair of nonempty root sets it constructs the best disjoint pair at each binary capacity by enumerating the pairs and all supersets of their union. It compares with testing cut feasibility after unit growth, permitting reconsideration of rejected arcs. Exactly 414,856 cases are feasible. This tests that persistent rejection loses no feasible better forest.

### Theorem 8 — integrality with free aggregate

Crossing vertex sets may contain an arc on both sides. Uncrossing keeps such an arc in both the union and the intersection. An arc covered once stays covered at least once. After uncrossing as a multiset one copy of each maximal set covers the union. An arc covered twice still has one copy left since distinct maximal sets are disjoint. This proves the claimed submodularity, including repeated maximal sets. Nonnegative costs permit discarding the other copies for a single cover.

The polymatroid intersection calculation uses a common threshold with the second cutoff complementary to the first, up to measure-zero ties. In the lower bound on $c(E\setminus A)$, contributions at the chosen disjoint sets must add. They do because the rank is a sum over **heads**. Arc-disjointness alone would not justify addition for a general submodular rank. Integral optimization is on the maximum-total face and Theorem 2 is applied after an aggregate vertex has been chosen.

### Theorems 1 and 9 — projection and common bases

Projection of a regular unimodular triangulation need not work by itself. Here the dummy totals fiber is exactly a product of capped simplices. Cuts containing the added source have zero demand, now explicit in the text. Once dummy totals are chosen the upstairs list acts in the fixed fiber. Discarding inferior decorations is justified only after this combined selection.

For Theorem 9 the rank-one condition is on the auxiliary lower-rank matroid before elongation. The witness family after excluding local loops is a restriction provided rank survives, and otherwise no allowed column has that label. In the example the 28 elements contracted are loops of the auxiliary matroid only. They are independent in the elongation by adjoining a witness. Any remaining basis after that contraction has size four and spans the auxiliary matroid, so is one of its bases. The new check independently verifies strong bijections on all 2,080 distinct unordered pairs of Vámos bases. The non-gammoid assertion uses [Bonin and Savitsky, p. 2](https://arxiv.org/pdf/1507.05521#page=2).

## What remains before submission

The drafts give mathematical proofs with reproducible finite checks. Independent expert review and a priority search beyond the targeted sources remain appropriate. In particular distinguish the triangulation theorem from earlier ordinary branching decomposition, earlier support bounds, and the project's previous forest result. The application to common bases does not resolve Question 1 of [Gijswijt and Regts](https://arxiv.org/abs/1004.4552).
