# Maths

A repository dedicated to solving or refuting open problems and conjectures in several fields (combinatorics, graph theory, discrete optimization...).

## Status Tags

- **`STILL OPEN`** — Active research; no complete proof or counterexample yet.
- **`IN REVIEW`** — Manuscript completed and currently undergoing review/feedback.
- **`SOLVED`** — Complete proof or counterexample finalized and verified.
- **`PUBLISHED`** — Accepted and published in a peer-reviewed venue.

## Projects

### [`box-perfect-graphs/`](./box-perfect-graphs/) — `[IN REVIEW]`

Investigates the structure, recognition complexity, and unit-vector extensions associated with box-perfect graphs (Cameron–Edmonds, 1982).

**Main Results:**
- **Recognition complexity (coNP-completeness):** Proved that recognizing box-perfect graphs is coNP-complete, even when restricted to weakly chordal graphs or $`K_4`$-free perfect graphs with exactly 4 triangles.
- **Structural characterizations:**
  - *Chordal graphs:* Showed that a chordal graph $`G`$ is box-perfect if and only if its clique-vertex matrix $`B_G`$ is totally unimodular (enabling polynomial-time recognition).
  - *$`K_4`$-free perfect graphs:* Characterized box-perfection via the absence of clean odd clique cycles (with a sharp 3- vs. 4-triangle threshold).
- **Combinatorial certificate (Theorem A):** Replaced real-space equimodularity conditions with a purely combinatorial parity and binary rank certificate.
- **Counterexamples & enumerations:** Found a 10-vertex counterexample $J$ refuting the witness version of Conjecture 9.1, refuted small-order formulas on $`r^+(A)`$ for binary mnTU matrices at order $m = 8$, and completed exhaustive enumerations (general connected perfect graphs up to $`n = 9`$; $`K_4`$-free and chordal up to $`n = 10`$; mnTU binary matrices up to $`m = 8`$).

### [`integer-caratheodory-property/`](./integer-caratheodory-property/) — `[STILL OPEN]`

Studies the integer Carathéodory property for rooted arborescences and intersections of matroid base polytopes.

- **Rooted arborescences** — A [constructive proof](./integer-caratheodory-property/theory/branchings.md) and a [second argument from published results](./integer-caratheodory-property/theory/short_proof.md) establish affine independence in every dilation. The proofs await independent review.
- **Unrestricted matroid pairs** — The [classical six-edge example](./integer-caratheodory-property/matroids/README.md) fails integer decomposition already at $k=2$.
- **Strongly base orderable pairs** — A [computer-assisted proof draft](./integer-caratheodory-property/higher/README.md) covers $k \le 11$ in every rank. The [dimension-six proof](./integer-caratheodory-property/higher/dimension_six.md) extends this to $k \le 15$ on faces of affine dimension at most six. See the [remaining degree-twelve cases](./integer-caratheodory-property/higher/twelve/README.md) in arbitrary dimension. All degrees are covered on [faces of dimension at most five](./integer-caratheodory-property/higher/dimension_five.md) and on [ground sets of at most eight elements](./integer-caratheodory-property/matroids/eight_elements.md). The general question remains open here.
- **Rank-three pairs** — A [computer-assisted proof draft](./integer-caratheodory-property/matroids/rank_three.md) covers every degree for any two strongly base orderable matroids of rank at most three, and by duality of corank at most three. Parallel classes may be unrelated. It builds on the [simple case](./integer-caratheodory-property/matroids/simple_rank_three.md) and awaits independent review. A counterexample would need rank and corank at least four and at least nine elements. The [rank-four note](./integer-caratheodory-property/matroids/rank_four.md) describes the first open cases. ICP is also [proved in draft](./integer-caratheodory-property/matroids/twin_classes.md) when each matroid is a rank-three matroid plus a two-element class, for every ground set. With [classes of any size](./integer-caratheodory-property/matroids/large_classes.md), disjoint, a smallest failure would have at most twelve elements outside the classes. The classes stay unbounded, so that family is not settled.
- **Gammoid and strongly base orderable partner** — A [matching proof draft](./integer-caratheodory-property/matroids/rank_three_network.md) covers every degree when the partner has rank or corank at most three. The [network reduction](./integer-caratheodory-property/matroids/two_networks.md) also covers higher ranks obtained by attaching gammoids by 2-sums.
- **Splitting search** — A [bounded search](./integer-caratheodory-property/splitting_search/README.md) found no strongly base orderable target where every coordinate split lacks an integer vertex, including nongammoid Vámos extensions on nine elements. Exact checks show that two transversal matroids already fall outside the Gijswijt–Regts box-integrality class, and that gammoid covers fail for $`AG(2,3)`$.
- **All-degree results** — A [proof draft for binary polytopes with integer decomposition](./integer-caratheodory-property/higher/short_circuits.md) applies when every affine circuit of vertices has at most six members. [Sparse paving pairs](./integer-caratheodory-property/matroids/extension.md) are covered for every rank and corank. A [coordinate split](./integer-caratheodory-property/higher/splitting.md) gives a sufficient condition for other common-base intersections.

See the [research plan](./integer-caratheodory-property/RESEARCH_PLAN.md), [literature review](./integer-caratheodory-property/LITERATURE.md) and [reproduction instructions](./integer-caratheodory-property/README.md#reproducible-checks).
