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
- [**Prescribed sets and weak unimodular covers for common matroid bases**](./integer-caratheodory-property/papers/common-bases.pdf) characterises when prescribed independent sets can always be completed to bases. When the two independence tests cover the ground set, Theorem A gives regular unimodular triangulations for up to three shared elements. Theorem B now has a [proof by hand](./integer-caratheodory-property/sbo-icp-session/subagents/joint_REPORT.md) of a weak unimodular cover for up to four shared elements when both inputs exclude the cycle matroid of $K_4$ as a minor or both final partners are strongly base orderable.

The companion’s simultaneous removal criterion works at any overlap. The argument for recovering all the weights uses four shared elements. [Exact checks](./integer-caratheodory-property/sbo-icp-session/code/joint/README.md) supplement the proof. Question 1 remains open.

[Four exceptional elements and pair sums](./integer-caratheodory-property/sbo-icp-session/subagents/fourplane_REPORT.md) · In every degree, affine ICP holds when the low counts and rank slacks of value at most three determine the degree or determine one exceptional coordinate from degree. A unique integral split on an exceptional element also suffices in every dimension. [Exact checks](./integer-caratheodory-property/sbo-icp-session/code/fourplane/README.md). The full four-exception case remains open.

[Three exceptional elements in every degree](./integer-caratheodory-property/sbo-icp-session/subagents/threefree_REPORT.md) · For every SBO pair, a demand $w$ in degree $k$ admits an integral decomposition with affinely independent support whenever at most three elements satisfy $\min(w_e,k-w_e)>3$. The proof closes all three remaining residue patterns. [Exact checks](./integer-caratheodory-property/sbo-icp-session/code/threefree/README.md).

[Research update on Question 1](./integer-caratheodory-property/sbo-icp-session/subagents/defect_REPORT.md) · For all strongly base orderable pairs, exchanges between common bases occurring together at a given demand recover each partner’s lattice of face directions separately. Recovering a single affinely independent decomposition remains open.

[Sources and arXiv archives](./integer-caratheodory-property/README.md) · [Verification](./integer-caratheodory-property/VERIFICATION.md) · [Literature](./integer-caratheodory-property/LITERATURE.md)
