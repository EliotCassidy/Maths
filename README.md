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

### [`integer-caratheodory-property/`](./integer-caratheodory-property/) — `[STILL OPEN]`

Studies the integer Carathéodory property for rooted arborescences and intersections of matroid base polytopes.

- **Rooted arborescences** — A [constructive proof](./integer-caratheodory-property/theory/branchings.md) and a [second argument from published results](./integer-caratheodory-property/theory/short_proof.md) establish affine independence in every dilation. The proofs await independent review.
- **Unrestricted matroid pairs** — The [classical six-edge example](./integer-caratheodory-property/matroids/README.md) fails integer decomposition already at $k=2$.
- **Strongly base orderable pairs** — Computer-assisted drafts cover [degrees through eleven](./integer-caratheodory-property/higher/README.md) in every rank and all degrees on [faces of dimension at most six](./integer-caratheodory-property/sbo-icp-session/subagents/alln_REPORT.md) or [ground sets of at most eight elements](./integer-caratheodory-property/matroids/eight_elements.md). A [new computer-assisted proof](./integer-caratheodory-property/sbo-icp-session/subagents/multi_REPORT.md) covers direct sums and 2-sums of two rank-three SBO matroids with arbitrary line sizes and parallel classes against every capacity-one partition of matching rank, including all partitions for two copies of AG(2,3). A [four-block reduction](./integer-caratheodory-property/sbo-icp-session/subagents/four_REPORT.md) allows further rank-three summands with parallel classes. A [recursive rank test](./integer-caratheodory-property/sbo-icp-session/subagents/onechoice_REPORT.md) covers arbitrarily many summands of rank or corank at most three against a gammoid. A [computer-assisted extension](./integer-caratheodory-property/sbo-icp-session/subagents/twonet_REPORT.md) removes the final cut for two rank-three summands, so one passing cut suffices for three. A [further reduction](./integer-caratheodory-property/sbo-icp-session/subagents/trinet_REPORT.md) shows that a minimal failure with three rank-three port summands needs at least four critical lines. [Theorem T4](./integer-caratheodory-property/sbo-icp-session/subagents/double_REPORT.md) further restricts the four-line case by a demand bound and a forbidden count pattern. The general question remains open.
- **Two non-gammoid partners** — [Theorem TF](./integer-caratheodory-property/sbo-icp-session/subagents/facing_REPORT.md) covers an SBO core of rank or corank at most three in each partner with arbitrary gammoid attachments by direct sums and 2-sums. This computer-assisted extension removes H2’s rank and overlap bounds. A connected example on 18 elements has no common product separation.
- **Rank-three pairs** — A [computer-assisted proof draft](./integer-caratheodory-property/matroids/rank_three.md) covers every degree for any two strongly base orderable matroids of rank at most three, and by duality of corank at most three. Parallel classes may be unrelated. It builds on the [simple case](./integer-caratheodory-property/matroids/simple_rank_three.md) and awaits independent review. A counterexample would need rank and corank at least four and at least nine elements. The [rank-four note](./integer-caratheodory-property/matroids/rank_four.md) describes the first open cases. ICP is also [proved in draft](./integer-caratheodory-property/matroids/twin_classes.md) when each matroid is a rank-three matroid plus a two-element class, for every ground set. With [classes of any size](./integer-caratheodory-property/matroids/large_classes.md), disjoint, a smallest failure would have at most twelve elements outside the classes. The classes stay unbounded, so that family is not settled.
- **Gammoid and strongly base orderable partner** — A [matching proof draft](./integer-caratheodory-property/matroids/rank_three_network.md) covers every degree when the partner has rank or corank at most three. The [network reduction](./integer-caratheodory-property/matroids/two_networks.md) also covers higher ranks obtained by attaching gammoids by 2-sums.
- **Splitting search** — A [bounded search](./integer-caratheodory-property/splitting_search/README.md) found no strongly base orderable target where every coordinate split lacks an integer vertex, including nongammoid Vámos extensions on nine elements. Exact checks show that two transversal matroids already fall outside the Gijswijt–Regts box-integrality class, and that gammoid covers fail for $`AG(2,3)`$.
- **All-degree results** — A [proof draft for binary polytopes with integer decomposition](./integer-caratheodory-property/higher/short_circuits.md) applies when every affine circuit of vertices has at most six members. [Sparse paving pairs](./integer-caratheodory-property/matroids/extension.md) are covered for every rank and corank. A [coordinate split](./integer-caratheodory-property/higher/splitting.md) gives a sufficient condition for other common-base intersections.

See the [research plan](./integer-caratheodory-property/RESEARCH_PLAN.md), [literature review](./integer-caratheodory-property/LITERATURE.md) and [reproduction instructions](./integer-caratheodory-property/README.md#reproducible-checks).
