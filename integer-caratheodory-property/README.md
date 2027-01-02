# Integer Carathéodory property

Eliot Cassidy · Université Paris Dauphine–PSL

**[Question 2 of Gijswijt and Regts](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=9) has an affirmative answer in [Corollary 1.1](papers/branchings.pdf#page=2).** The rooted arborescence polytope has the integer Carathéodory property in every degree.

**Question 1 remains open.** Does the same property hold for the common bases of any two strongly base orderable (SBO) matroids? The companion gives structural results. Separate research notes prove the [three-exception theorem](sbo-icp-session/subagents/threefree_REPORT.md) and give partial results for four exceptions in [general criteria](sbo-icp-session/subagents/fourplane_REPORT.md) and [four](sbo-icp-session/subagents/diamond_REPORT.md) [successive](sbo-icp-session/subagents/onebase_REPORT.md) [steps](sbo-icp-session/subagents/twobase_REPORT.md) [towards](sbo-icp-session/subagents/adjacent_REPORT.md) a [theorem](sbo-icp-session/subagents/square_REPORT.md) on a single pair equation.

| Preprint | Read | Source | Submission files |
|---|---|---|---|
| Regular unimodular triangulations of matroid-restricted $b$-branching polytopes | [PDF · 13 pages](papers/branchings.pdf) | [LaTeX](theory/completion.tex) | [ZIP](papers/branchings-arxiv.zip) |
| Prescribed sets and weak unimodular covers for common matroid bases | [PDF · 21 pages](papers/common-bases.pdf) | [LaTeX](theory/overlap.tex) | [ZIP](papers/common-bases-arxiv.zip) |

Both preprints contain hand proofs and await independent review. The later results on exceptional elements are research drafts outside the papers.

[Main proof](#rooted-arborescences-and-branchings) · [Companion proof](#common-bases-and-shared-elements) · [SBO research](#exceptional-elements-in-a-demand) · [All reports by topic](sbo-icp-session/subagents/README.md) · [Verification](VERIFICATION.md) · [Agent handoff](sbo-icp-session/HANDOFF_PROMPT.md)

## What the proofs have to show

For a polytope $P$ with incidence vectors as vertices, fix a positive integer $k$ and an integral demand $w\in kP$. The **integer Carathéodory property (ICP)** asks for distinct vertices $v_1,\ldots,v_s$ and positive integers $m_1,\ldots,m_s$ satisfying

$$
\sum_i m_i=k,\qquad \sum_i m_i v_i=w,\qquad
\operatorname{rank}_{\mathbb Q}\big[(1,v_i)\big]_{i=1}^s=s.
$$

The rank condition says the support is affinely independent. The integer decomposition property (IDP) asks only for the two equalities. IDP is known for SBO pairs. The difficulty is to achieve independence while keeping the multiplicities integral and nonnegative.

A **weak unimodular cover** (WUC) puts each point in a simplex whose homogenised vertices recover integral coefficients from every integral vector in their span. Apply this to $w/k$ and scale by $k$ to get ICP. A **regular unimodular triangulation** gives such simplices from one lifting, with compatible choices across their common faces.

## Rooted arborescences and branchings

The [main paper](papers/branchings.pdf) allows a different matroid on the arcs entering each vertex. It also lets a packing specify how many members have each indegree profile. The proof separates reachability from the remaining local choices.

1. **Choose a reachable forest (§4).** Grow each forest from its roots. When an arc reaches a new vertex, the amount that can use it is limited by the mass still available, the arc capacity and the entering cuts that would lose slack. The growth lemma shows that the cut conditions suffice and that a fixed order of choices works for every demand.
2. **Complete the local bases (§§2–3).** The forest prescribes at most one incoming arc at each vertex. The completion lemma shows how to fill the remaining places without changing the prescribed forest weights. The transfer theorem combines the two selections into a single list of linear objectives. A unique choice that is integral on integral data yields the regular unimodular triangulation.
3. **Recover the packing (Theorems A and B, §§5–6).** For fixed total use, check indegree totals, local ranks and entering cuts. For variable indegrees, dummy arcs from a new root fill deficits. Under capacities, Theorem 5.1 gives an integral feasible aggregate polytope for integral data, so linear costs on total use admit integral optima. Proposition 6.1 computes the packing for a given aggregate in strongly polynomial time with rank oracles.
4. **Specialise to a single root (Corollary 1.1).** Set the root indegree to zero and every other indegree to one. The cuts force reachability. In a unimodular simplex containing $w/k$, the barycentric weights multiplied by $k$ are integers. Keeping the positive weights proves the claim.
5. **Transfer to common bases (§7).** One partner is a direct sum over blocks. The other requires a set of the same size to span a matroid of rank at most one on each block. A basis of that matroid plays the role of the forest, so the same completion argument works.

**Other routes to Question 2.** The [direct construction](theory/branchings.md) recovers the weights by an integer left inverse. The [fixed-order refinement](theory/triangulation.md) gives a triangulation. The [short proof](theory/short_proof.md) combines an earlier packing bound with a rank argument. The main paper goes further by treating local matroid restrictions and labelled profiles. See [literature and scope](LITERATURE.md) and the [main proof audit](sbo-icp-session/subagents/publication_REPORT.md).

## Common bases and shared elements

In the [companion](papers/common-bases.pdf), partition the ground set into $A,B,C$. A fixed-size set must pass an independence test on the elements selected from $B\cup C$ and another on those omitted from $A\cup C$. The **shared elements** are the elements of $C$. They depend on the presentation of the matroids. Taking $C=E$ can encode the unrestricted common-base problem.

| Result | Why the argument works |
|---|---|
| **Theorem 3.1** · Prescribed sets | A hyperplane test on ordered pairs of layers determines whether every feasible aggregate respecting the prescriptions can be completed. Any failure already occurs with two unit masses. |
| **Theorem A** · At most three shared elements | Round each private count to one of two adjacent integers. Two extra symbols record the rounding choices. With at most five symbols the remaining nontrivial states can be treated as edges or their complements. The rank bounds reduce to individual edge bounds, and the integral selection gives a regular unimodular triangulation. |
| **Theorem 8.2** · Arbitrary overlap under extra hypotheses | For two-element states or complements, SBO inputs and individual edge bounds on both sides allow exchanges that repair disjoint odd cycles. The [proof](theory/oddcycles.tex) gives a saturated simplex at the target. Coupled bounds remain a separate difficulty. |
| **Theorem B** · At most four shared elements | If neither input has an $M(K_4)$ minor, or both final partners are SBO, the polytope has a WUC. [Sections 9–11](theory/shared6.tex) remove several states together. Lemma 9.2 tests feasibility at any overlap. With six symbols, a switch and two complementary maxima recover weights that would otherwise require division by two. |
| **Theorem 6.1 and Corollary 12.1** · Many blocks | With both tests split across the same blocks and a single global size, round the block sizes together. Two shared elements per block give a regular unimodular triangulation. Three per block give a WUC. |

The [six-symbol hand proof](sbo-icp-session/subagents/joint_REPORT.md) supersedes an [earlier finite calculation](sbo-icp-session/subagents/shared6_REPORT.md). The [companion audit](sbo-icp-session/subagents/companion_REPORT.md) records that earlier version. [Verification notes](VERIFICATION.md) identify the changes in numbering and proof dependencies.

## Exceptional elements in a demand

An element $e$ is **exceptional** if $\min(w_e,k-w_e)>3$. This depends on the demand and can change even for a fixed pair. A bound on exceptions and a bound on shared elements answer different questions.

**At most three exceptions.** The [all-degree theorem](sbo-icp-session/subagents/threefree_REPORT.md) applies to any intersection of two matroid base polytopes with IDP. The proof has three steps.

1. Record the less frequent bit at every other element. Its total is at most three. When a selection of distinct columns sums to an even vector, decompose its half by IDP and use the new columns twice. [Small slacks](sbo-icp-session/subagents/seven_REPORT.md), [descent](sbo-icp-session/subagents/descent_REPORT.md) and the [midpoint argument](sbo-icp-session/subagents/line_REPORT.md) control which groups of columns can change.
2. [Reserve one layer](sbo-icp-session/subagents/reserve_REPORT.md) before doubling the remainder. With three free elements, the rank inequalities at fixed degree become individual intervals cut by one sum. The [reduction](sbo-icp-session/subagents/uniformtail_REPORT.md) removes the outside columns and leaves three residue patterns when several bases avoid all chosen bits.
3. In the [final cases](sbo-icp-session/subagents/threefree_REPORT.md), failed exchanges force tight inequalities. Redistributing the exceptional counts between two groups allows a replacement that contradicts the assumed failure. [Exact examples](sbo-icp-session/code/threefree/README.md) cover all three patterns.

**Four exceptions.** The new issue is that rank inequalities can constrain pair sums. On homogeneous changes $(d,u)$, set the chosen bit forms to zero and impose base size. Restrict to that space every rank slack $d\,r(S)-u(S)$ of value at most three at $(k,w)$, from either partner.

- [Theorem 1](sbo-icp-session/subagents/fourplane_REPORT.md) proves ICP at the demand if the restrictions have rank at least two, force $d=0$, or determine one exceptional coordinate from $d$. For fixed degree, a rounding lemma handles all three complementary pair splits. An integral centre permits simultaneous replacement.
- [Theorem 5](sbo-icp-session/subagents/fourplane_REPORT.md#6-a-second-approach-via-coordinate-splits) splits on an exception according to whether each base contains it. A parity test allows the two child supports to be chosen jointly in any local dimension. A unique integral split suffices, even if neither endpoint of a segment is integral.
- **One case remains in general,** where the restrictions all vanish. A [first step](sbo-icp-session/subagents/zerorank_REPORT.md) reduces it and shows where the earlier method stops. The [possible shapes](sbo-icp-session/subagents/shapes_REPORT.md) of three or four groups are now classified. In the other case left by the criteria their span gives just one pair equation $u_i+u_j=a d$. This case is settled by a [computer-assisted theorem](sbo-icp-session/subagents/square_REPORT.md), in the steps described next. These equations concern changes, so the demand itself need not satisfy them. [Corollary 3](sbo-icp-session/subagents/fourplane_REPORT.md#5-a-pair-equation-with-only-one-further-pair-split) handles part of the pair case. The [pair-equation theorem](sbo-icp-session/subagents/diamond_REPORT.md) settles it, with one finite computer check, when no common base in the minimal face annihilates the low rows. The [next theorem](sbo-icp-session/subagents/onebase_REPORT.md) allows one such base. So a failure in the pair case needs two distinct such bases in one optimal decomposition. By the [third theorem](sbo-icp-session/subagents/twobase_REPORT.md) it also needs a decomposition with three copies of such bases, and it reduces to demands whose low counts are all zero or three. By the [fourth theorem](sbo-icp-session/subagents/adjacent_REPORT.md) two of these bases in the face must differ in both pairs, which forces $u_1+u_2=u_3+u_4=d$. The [last step](sbo-icp-session/subagents/square_REPORT.md) excludes this too. [Exact checks](sbo-icp-session/code/fourplane/README.md) document the tested ranges.

## Other approaches and limits

| Scope | Proof or evidence |
|---|---|
| All SBO pairs | Open. Rounding along two laminar families is [sufficient](sbo-icp-session/subagents/rounding_REPORT.md) but [not always possible](sbo-icp-session/subagents/onefamily_REPORT.md). See [cells](sbo-icp-session/subagents/cells_REPORT.md) and [refuted statements](REFUTED.md) |
| Two matroids with IDP, near a face of codimension at most three | [Covered](sbo-icp-session/subagents/nearface_REPORT.md) if the face is, and up to codimension five when only coordinates are fixed (computer-assisted) |
| Any two matroids, far from all but one high rank facet | [One base can be removed](sbo-icp-session/subagents/deep_REPORT.md) onto a proper face, so covered if the proper faces are |
| Removing two bases at once | [Allowed onto any wall of height one](sbo-icp-session/subagents/twowall_REPORT.md) of a cover of a proper face. That such a wall always exists is open |
| Pairs without a gap wall | [Covered](sbo-icp-session/subagents/gapwall_REPORT.md), if there is a saturated simplex of full dimension |
| Two matroids with IDP, near a common base | [Covered](sbo-icp-session/subagents/local_REPORT.md) when at most three elements of the base are exchanged |
| One matroid against pairs, near a common base with symmetric exchanges | [Covered](sbo-icp-session/subagents/symmetric_REPORT.md) in every rank, given IDP |
| A matroid carried to its dual by swapping pairs, against these pairs | [Every point is in a simplex of index a power of two](sbo-icp-session/subagents/selfdual_REPORT.md). Coverage is open |
| Simplices of index two with a half-sum of four bases | [Two swaps give a unimodular simplex](sbo-icp-session/subagents/swaps_REPORT.md) if coordinates are at most one |
| Self-dual class, split cells of index two | [Covered if a decomposed half-sum has small facet heights](sbo-icp-session/subagents/cellface_REPORT.md) |
| All SBO pairs, and all polytopes with IDP | [For each prime p, every point is in a simplex of index prime to p](sbo-icp-session/subagents/prime_REPORT.md) |
| Smallest counterexample to covering, SBO matroid against pairs | [Has no comparable pair](sbo-icp-session/subagents/comparable_REPORT.md) |
| Number of bases for almost all demands, every SBO pair | [At most one more than ICP for dimension seven, and a bound in general](sbo-icp-session/subagents/extra_REPORT.md) |
| Smallest counterexample to covering, any SBO pair | [Lies in a slab of a rank inequality, and dimension seven is a finite problem](sbo-icp-session/subagents/slab_REPORT.md) |
| Covering in dimension seven | [A third of the cases proved, 8 of 35 types closed, and the IDP results extended to reorderable matroids](sbo-icp-session/subagents/slab7_REPORT.md) |
| Any 0/1 polytope with splitting in degree two | [Vertices of weight above 1/5](sbo-icp-session/subagents/level_REPORT.md) can be made to span a saturated lattice |
| All matroid pairs at a fixed point | [Solver test and two obstructions](sbo-icp-session/subagents/allpairs_REPORT.md), evidence only |
| Arbitrary SBO pairs | [Strong exchanges at a fixed demand](sbo-icp-session/subagents/defect_REPORT.md) generate each partner’s face-direction lattice separately. The signed directions still have to yield one nonnegative integral decomposition. |
| Computer-assisted proofs in the archive | [Degree at most 11](higher/README.md), [at most eight elements](matroids/eight_elements.md), [rank or corank at most three](matroids/rank_three.md), [sparse paving pairs](matroids/extension.md) and [WUC through face dimension six](sbo-icp-session/subagents/alln_REPORT.md). Each link states its own hypotheses. |
| Minimal counterexamples | [Separation and relaxation arguments](sbo-icp-session/subagents/onesided_REPORT.md) restrict the partners. The [nine-element census](sbo-icp-session/subagents/nine_REPORT.md) has explicit base-count limits and includes an obstruction to removing a single base. |
| Unresolved methods | [Split saturation](sbo-icp-session/split_saturation.md), [coordinate splits](splitting_search/README.md) and [unimodular-cover searches](cover/README.md). A failed removal or a failed cover does not establish failure of ICP. |

## Verification and further reading

[Build the papers and replay the checks](VERIFICATION.md) · [Literature](LITERATURE.md) · [Research archive](RESEARCH_INDEX.md) · [Reports by topic](sbo-icp-session/subagents/README.md) · [Session history](sbo-icp-session/README.md) · [Next-agent handoff](sbo-icp-session/HANDOFF_PROMPT.md)

The [main paper](theory/completion.tex) and [companion](theory/overlap.tex) describe the use of AI assistance. The reports have local theorem numbers. Older entries preserve the status at the time of writing.
