# Integer Carathéodory for branchings and common bases

Eliot Cassidy · Université Paris Dauphine–PSL

Two preprints for discussion, awaiting independent review. The [main paper](papers/branchings.pdf) answers the rooted arborescence question of [Gijswijt and Regts (2012)](https://arxiv.org/abs/1004.4552). The [companion](papers/common-bases.pdf) develops tools for their question on strongly base orderable matroids.

| Preprint | Read | Source | arXiv files |
|---|---|---|---|
| Regular unimodular triangulations of matroid-restricted $b$-branching polytopes | [PDF · 13 pages](papers/branchings.pdf) | [LaTeX](theory/completion.tex) | [ZIP](papers/branchings-arxiv.zip) |
| Prescribed sets and weak unimodular covers for common matroid bases | [PDF · 17 pages](papers/common-bases.pdf) | [LaTeX](theory/overlap.tex) | [ZIP](papers/common-bases-arxiv.zip) |

## What the main paper adds

A planner needs several directed networks. Each has to reach every vertex from its roots. Incoming arcs at a vertex may be incompatible, and a shared arc has a capacity across all networks. **Theorem 5.1** tests feasibility by local matroid ranks and directed cuts. For integral capacities and profile multiplicities, a minimum-cost aggregate has an integral optimal realization for any linear costs on total arc use. **Theorem B** treats a specified aggregate instead.

**Theorem A** provides the geometric structure behind these packings. A single choice of heights works for every feasible aggregate. Within each simplex the multiplicities are linear in the homogenized demand and integral on lattice points. This holds both for unrestricted indegrees and for a list of complete indegree profiles with labels. Rooted spanning arborescences are a special case, giving an affirmative answer to Question 2.

**Proposition 6.1** computes the selected packing for a given aggregate in strongly polynomial time with rank oracles, even when multiplicities are written in binary. Under capacities the minimum-cost version takes polynomial time. Neither algorithm needs to list the triangulation.

Earlier [packing bounds](https://doi.org/10.1007/s10107-015-0948-4) already give a route to the rooted affine-independence conclusion, explained in §1.2. The main advance claimed here is the **regular unimodular triangulation** and its scope. [Kakimura, Kamiyama and Takazawa](https://arxiv.org/abs/1802.02381) prove packing and integer decomposition for ordinary $b$-branchings and study optimization with local matroids. The paper imposes local independence separately in each member of a packing. [Backman and Liu](https://arxiv.org/abs/2309.10229) prove regular unimodular triangulability for a single matroid base polytope. The additional step here is to choose a reachable forest before completing the incoming sets to bases.

## How the companion advances Question 1

Can an integral demand for common bases of two strongly base orderable matroids always be realized using affinely independent common bases? **The general case remains open.** The main paper’s Theorem 7.1 gives a triangulation when one partner is a direct sum and the other requires spanning a matroid of rank at most one on each block. The companion asks what happens when several elements must be chosen together.

- **Theorem 4** characterises exactly when every prescribed distribution can be completed. Any failure already occurs with two unit masses.
- **Theorems 1 and 7** give regular unimodular triangulations when the selected and omitted independence tests cover the ground set and share at most three elements, or two per block with a single global size constraint. The examples include two highly connected non-gammoid partners.
- **Theorem 9** repairs two disjoint odd cycles for two-element states on arbitrarily many symbols, assuming strongly base orderable inputs and individual edge bounds on both sides.
- **Theorem 10 and Corollary 14** give weak unimodular covers through four shared elements when both inputs exclude the cycle matroid of $K_4$ as a minor or both final partners are strongly base orderable. Arbitrary local tests may share three elements per block. These two results use the finite proof in Lemma 13.

## Open questions

Can the main triangulation be extended to prescribed cardinalities with unspecified indegrees? Can the companion’s cycle repair handle a single inequality controlling several edges? Can the uncrossing argument lead to a determinant descent for arbitrary overlap? See §8 of the main paper and §13 of the companion.

## Verification and sources

[Main proof audit](sbo-icp-session/subagents/publication_REPORT.md) · [Exact replays and build instructions](VERIFICATION.md) · [Literature and scope](LITERATURE.md) · [Research archive](RESEARCH_INDEX.md)

The main paper and the companion through Theorem 9 have proofs independent of computation. The companion’s finite proof checks 171,983 starting bases of equations. Both papers describe the use of AI assistance. The source archives each contain a standalone build with `main.tex`.
