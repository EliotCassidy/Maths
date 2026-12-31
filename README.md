# Maths

A repository dedicated to solving or refuting open problems and conjectures in several fields (combinatorics, graph theory, discrete optimization...).

## Status Tags

- **`STILL OPEN`** — Active research; no complete proof or counterexample yet.
- **`IN REVIEW`** — Manuscript completed and currently undergoing review/feedback.
- **`SOLVED`** — Complete proof or counterexample finalized and verified.
- **`PUBLISHED`** — Accepted and published in a peer-reviewed venue.

## Projects

### [`box-perfect-graphs/`](./box-perfect-graphs/) — `[IN REVIEW]`

Two standalone preprints by Eliot Cassidy are available for discussion and await independent review.

- [**Characterisation and recognition complexity of box-perfect graphs**](./box-perfect-graphs/recognition/recognition.pdf) answers the forbidden-configuration formulation of the Cameron–Edmonds question. It gives short certificates of non-box-perfection, a test for induced minimality and a polynomial algorithm on chordal graphs. Recognition is coNP-complete even on $K_4$-free perfect graphs with exactly four triangles.
- [**Unit extensions and minimal obstructions to box-perfection**](./box-perfect-graphs/extensions/extensions.pdf) characterises the nonempty sets of unit columns that can be added to a binary minimally non-TU matrix to define a stable-set face. Feasibility is preserved under enlargement and is polynomial-time decidable for a prescribed set. On an odd cycle, at least three gaps between selected edges must be odd, and this suffices. The paper also constructs infinite families of minimal obstructions.

[Sources and arXiv archives](./box-perfect-graphs/README.md) · [Verification bundle](./box-perfect-graphs/replication/box-perfect-replication.zip) · [Revision notes](./box-perfect-graphs/audit/positive-feasibility.md)

### [`integer-caratheodory-property/`](./integer-caratheodory-property/) — Question 2 `[IN REVIEW]` · Question 1 `[STILL OPEN]`

**[Gijswijt–Regts Question 2](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=9) has an affirmative answer in [Corollary 1.1 of the main preprint](./integer-caratheodory-property/papers/branchings.pdf#page=2).** The rooted arborescence polytope has the integer Carathéodory property. In every positive integer dilation, each lattice point decomposes into arborescence incidence vectors with affinely independent support.

Question 1 remains open for general pairs of strongly base orderable matroids. Both preprints by Eliot Cassidy await independent review.

- [**Regular unimodular triangulations of matroid-restricted $b$-branching polytopes**](./integer-caratheodory-property/papers/branchings.pdf) gives a single triangulation that selects integer packings with affinely independent support for every feasible demand. It allows arbitrary matroids on incoming arcs, prescribed indegrees and repeated profiles. Given the aggregate, the selected packing can be computed in strongly polynomial time with rank oracles. With arc capacities, minimum-cost packing takes polynomial time for costs on total use.
- [**Prescribed sets and weak unimodular covers for common matroid bases**](./integer-caratheodory-property/papers/common-bases.pdf) characterises when prescribed independent sets can always be completed to bases. When the two independence tests cover the ground set, Theorem A gives regular unimodular triangulations for up to three shared elements. Theorem B gives a computer-assisted weak unimodular cover for up to four when both inputs exclude the cycle matroid of $K_4$ as a minor or both final partners are strongly base orderable. The [independent calculation](./integer-caratheodory-property/sbo-icp-session/code/companion/README.md) reproduces all four enumeration cases.

A [follow-up proof](./integer-caratheodory-property/sbo-icp-session/subagents/whole_REPORT.md) handles the two-element states of Theorem B and their complements by hand. It allows arbitrary overlap under a condition on parallel classes, including some bounds on sums of edge weights. The full three-element case still uses the finite proof. Question 1 remains open.

[Sources and arXiv archives](./integer-caratheodory-property/README.md) · [Verification](./integer-caratheodory-property/VERIFICATION.md) · [Literature](./integer-caratheodory-property/LITERATURE.md)
