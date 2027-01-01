# Integer Carathéodory for branchings and common bases

Eliot Cassidy · Université Paris Dauphine–PSL

**[Corollary 1.1](papers/branchings.pdf#page=2) answers [Gijswijt–Regts Question 2 (2012)](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=9) affirmatively.** The rooted arborescence polytope $P_r$ has the integer Carathéodory property. For every integer $k\ge 1$, each lattice point in $kP_r$ is a sum of $k$ incidence vectors of spanning arborescences rooted at $r$. Repetitions are allowed, and the distinct vectors can be chosen affinely independent.

**Question 1 remains open** for general pairs of strongly base orderable matroids. The [companion](papers/common-bases.pdf) develops tools for that question. Both preprints await independent review.

| Preprint | Read | Source | arXiv files |
|---|---|---|---|
| Regular unimodular triangulations of matroid-restricted $b$-branching polytopes | [PDF · 13 pages](papers/branchings.pdf) | [LaTeX](theory/completion.tex) | [ZIP](papers/branchings-arxiv.zip) |
| Prescribed sets and weak unimodular covers for common matroid bases | [PDF · 21 pages](papers/common-bases.pdf) | [LaTeX](theory/overlap.tex) | [ZIP](papers/common-bases-arxiv.zip) |

## What the main paper adds

A planner needs several directed networks. Each has to reach every vertex from its roots. Incoming arcs at a vertex may be incompatible, and a shared arc has a capacity across all networks. **Theorem 5.1** tests feasibility by local matroid ranks and directed cuts. For integral capacities and profile multiplicities, a minimum-cost aggregate has an integral optimal realization for any linear costs on total arc use. **Theorem B** treats a specified aggregate instead.

**Theorem A** provides the geometric structure behind these packings. A single choice of heights works for every feasible aggregate. Within each simplex the multiplicities are linear in the homogenized demand and integral on lattice points. This holds both for unrestricted indegrees and for a list of complete indegree profiles with labels. Corollary 1.1 follows by taking unit bounds and a single profile with indegree zero at the root and one elsewhere.

**Proposition 6.1** computes the selected packing for a given aggregate in strongly polynomial time with rank oracles, even when multiplicities are written in binary. Under capacities the minimum-cost version takes polynomial time. Neither algorithm needs to list the triangulation.

Earlier [packing bounds](https://doi.org/10.1007/s10107-015-0948-4) already give a route to the rooted affine-independence conclusion, explained in §1.2. The main advance claimed here is the **regular unimodular triangulation** and its scope. [Kakimura, Kamiyama and Takazawa](https://arxiv.org/abs/1802.02381) prove packing and integer decomposition for ordinary $b$-branchings and study optimization with local matroids. The paper imposes local independence separately in each member of a packing. [Backman and Liu](https://arxiv.org/abs/2309.10229) prove regular unimodular triangulability for a single matroid base polytope. The additional step here is to choose a reachable forest before completing the incoming sets to bases.

## How the companion advances Question 1

Can an integral demand for common bases of two strongly base orderable matroids always be realized using affinely independent common bases? **The general case remains open.** The main paper’s Theorem 7.1 gives a triangulation when one partner is a direct sum and the other requires spanning a matroid of rank at most one on each block. The companion asks what happens when several elements must be chosen together.

- **Theorem 3.1** characterises exactly when every prescribed distribution can be completed. Any failure already occurs with two unit masses.
- **Theorems A and 6.1** give regular unimodular triangulations when the selected and omitted independence tests cover the ground set and share at most three elements, or two per block with a single global size constraint. The examples include two highly connected non-gammoid partners.
- **Theorem 8.2** repairs two disjoint odd cycles for two-element states on arbitrarily many symbols, assuming strongly base orderable inputs and individual edge bounds on both sides.
- **Theorem B** gives a weak unimodular cover through four shared elements when both inputs exclude the cycle matroid of $K_4$ as a minor or both final partners are strongly base orderable. **Corollary 12.1** allows arbitrary local tests sharing up to three elements per block. Both now have proofs independent of computation.

**How the proof handles division by two.** [Lemma 9.2](papers/common-bases.pdf#page=13) tests simultaneous removal of states at arbitrary overlap. For three-element states on six symbols, [Lemma 11.2](papers/common-bases.pdf#page=16) shows that one kind of doubled coefficient forces two complementary maxima in the same distribution. A two-column exchange handles the other kind. The [proof report](sbo-icp-session/subagents/joint_REPORT.md) gives the full argument and its limits. The [earlier removal theorem](sbo-icp-session/subagents/whole_REPORT.md) also handles two-element states under a condition on parallel classes with no bound on overlap.

**Four exceptional elements.** The [new proof](sbo-icp-session/subagents/fourplane_REPORT.md) handles all pair-sum bounds when the low counts and rank slacks of value at most three determine the degree. It also covers the case where they determine one exceptional coordinate from degree. A separate [split criterion](sbo-icp-session/subagents/fourplane_REPORT.md#6-a-second-approach-via-coordinate-splits) works in every dimension. In particular a unique integral split on an exceptional element suffices even if the split polytope has no integral vertex. [Exact checks](sbo-icp-session/code/fourplane/README.md). A single pair equation or no extra equation can still leave the problem open.

**Three exceptional elements in every degree.** A new [hand proof](sbo-icp-session/subagents/threefree_REPORT.md) gives affine ICP for every SBO pair at every integral demand $w$ in degree $k$ for which at most three elements satisfy $\min(w_e,k-w_e)>3$. There is no condition on how many bases avoid the chosen bits. The proof closes all three patterns in the [earlier reduction](sbo-icp-session/subagents/uniformtail_REPORT.md) and uses a redistribution between two groups of bases in the two hardest cases. [Exact checks](sbo-icp-session/code/threefree/README.md) include explicit examples of all three patterns.

**Further research on Question 1.** A [separate hand proof](sbo-icp-session/subagents/defect_REPORT.md) recovers each partner’s full lattice of face directions from strong exchanges between common bases occurring together at a fixed integral demand, for all SBO pairs. In a least-degree failure of ICP, even removing a maximum number of copies of one base must preserve both exchange component partitions. [Exact checks](sbo-icp-session/code/defect/README.md) include six-element examples showing why the separate exchange lattices do not directly give a single independent support.

## Open questions

Can the main triangulation be extended to prescribed cardinalities with unspecified indegrees? Can the removal argument handle connected graphs of competing parallel pairs on five or more labels? Can complementary maxima be used to recover weights on larger sets of symbols? See §8 of the main paper and §13 of the companion.

## Verification and sources

[Main proof audit](sbo-icp-session/subagents/publication_REPORT.md) · [Companion proof audit](sbo-icp-session/subagents/companion_REPORT.md) · [Exact replays and build instructions](VERIFICATION.md) · [Literature and scope](LITERATURE.md) · [Research archive](RESEARCH_INDEX.md)

Neither paper now depends on computation. The [new exact checks](sbo-icp-session/code/joint/README.md) test the rank inequalities and projected matroids. The [previous finite argument](https://github.com/EliotCassidy/Maths/blob/f652a71/integer-caratheodory-property/theory/shared6.tex) checked 171,983 starting bases of equations. A [standalone Python calculation](sbo-icp-session/code/companion/README.md) independently reproduces all four cases, including 29 assignments requiring two moves under the stated test. Both papers describe the use of AI assistance. The source archives each contain a standalone build with `main.tex`.
