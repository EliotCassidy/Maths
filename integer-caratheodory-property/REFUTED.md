# Refuted conjectures and dead ends

**Before working on a statement or a direction, search this list and the reports.** Use `grep -rni "keyword" --include=*.md .` from this directory. Add every new refutation here, with a link, in the same commit. Each entry concerns a method or an auxiliary statement. None refutes [Question 1](README.md).

## General mechanisms

| Statement | Status | Where |
|---|---|---|
| Every point of an SBO pair can be rounded along two laminar families | False: $P_7$ against a gammoid at $(3/7)^7$ | [onefamily §1](sbo-icp-session/subagents/onefamily_REPORT.md) |
| One laminar family suffices for an SBO matroid against pairs | False, same pair | [onefamily §1](sbo-icp-session/subagents/onefamily_REPORT.md) |
| Every SBO matroid is covered by gammoid cells | False: $AG(2,3)$, $P_7$ | [gcnine §4](sbo-icp-session/subagents/gcnine_REPORT.md) |
| Cells built from nodes of bounded size cover every SBO matroid | False, already in rank three | [cells §3](sbo-icp-session/subagents/cells_REPORT.md) |
| Conjecture V | False for SBO pairs | [vconj §4](sbo-icp-session/subagents/vconj_REPORT.md) |
| Conjecture Peel: one base can always be removed at height one | False, 15 elements; also at the barrier point KF-P | [peel](sbo-icp-session/subagents/peel_REPORT.md), [nine](sbo-icp-session/subagents/nine_REPORT.md) |
| Conjecture T, and one base for SBO against pairs | False, 12 and 14 elements, gammoids | [convt](sbo-icp-session/subagents/convt_REPORT.md) |
| Local reduction to gammoids for each matroid separately | False | [proof](sbo-icp-session/subagents/proof_REPORT.md) |
| Conjecture D (forest version), two-block forest property | False, even for gammoids | [proof §5](sbo-icp-session/subagents/proof_REPORT.md) |
| Excluding $M(K_4)$ minors gives IDP | False in rank four | [allpairs §2](sbo-icp-session/subagents/allpairs_REPORT.md) |
| IDP alone covers 0/1 cones of dimension six | False: the cone over C10P. True up to dimension five | [nearface §2](sbo-icp-session/subagents/nearface_REPORT.md) |
| Exchanging at most two vertices lowers the index of a simplex | False for an SBO pair | [allpairs §3](sbo-icp-session/subagents/allpairs_REPORT.md) |

## Selection rules and special classes

| Statement | Status | Where |
|---|---|---|
| Every fractional element has a good vertex, also in lexicographic form | False for SBO against pairs | [lemmaSS](sbo-icp-session/subagents/lemmaSS_REPORT.md) |
| The antipodal pair rule AP-c | False for SBO | [caps §4](sbo-icp-session/subagents/caps_REPORT.md) |
| Conjecture AV | False | [core §3](sbo-icp-session/subagents/core_REPORT.md) |
| The ω-rule | False in dimension five | [ssproof](sbo-icp-session/subagents/ssproof_REPORT.md) |
| (PY) without SBO with capacities | False: Fano plane | [pavpart §6.3](sbo-icp-session/subagents/pavpart_REPORT.md) |
| One forbidden line per node, for two nodes | False; 287,000 random systems had shown no exception | [multiweak](sbo-icp-session/subagents/multiweak_REPORT.md) |
| Gluing along a middle slab from $N_i\oplus_2$ uniform pieces | False for general matroids | [onesided](sbo-icp-session/subagents/onesided_REPORT.md) |
| Entry times: a good wall is always met before a bad one | False at most sampled points | [coning §7](sbo-icp-session/subagents/coning_REPORT.md) |

## Lessons for searches

- Random and annealed searches over **paving** matroids missed the first two refutations. Include parallel elements and matroids that are not paving.
- Uniformly random points are a weak test. Use points near the fractional part of a simplex of index above one ([allpairs](sbo-icp-session/subagents/allpairs_REPORT.md)).
- Pairs of the 464 certified nine-element types were swept at shared primitive points with no failure ([cells §4](sbo-icp-session/subagents/cells_REPORT.md)). Repeating this sweep is of little use.
- Annealing on the share of index-one simplices did no better than plain sampling there, also on matroids that are not SBO.
- Points near faces of small codimension are [covered](sbo-icp-session/subagents/nearface_REPORT.md). Small margins at centres of six-element minors with no tight rank inequality are not a sign of a counterexample.
- The [latest search](sbo-icp-session/subagents/hunt_REPORT.md) lists more dead ends: dense types at random points, paired forms with at most six pairs, and heuristic tests for being primitive.
- Annealing against Conjecture Peel 2* over $X_8$, $AG(2,3)$, $P_7$, nine-element and transversal nodes [found no failure](sbo-icp-session/subagents/deep_REPORT.md). For 0/1 polytopes in general the averaging bound there is sharp, so counting critical facets cannot finish the proof without IDP or SBO. With IDP it is strict, but the blocking sum $L$ need not be at least 2 at every base: it is $\frac32$ at a base of a pair on 14 elements.
- Removing two bases with equal weights: the largest total is not always $1-m$ or more ($U_{1,3}$ with itself at $(\frac12,\frac14,\frac14)$). That a total $m$ is possible [also held](sbo-icp-session/subagents/twowall_REPORT.md) at all sampled points for $M(K_4)$ with opposite pairs, so it cannot prove a cover.
- At a gap wall, one base on each side always gives a saturated simplex around the point: [false](sbo-icp-session/subagents/gapwall_REPORT.md) for gluings of $P_7$, $X_8$ and $AG(2,3)$. Random points do not show it.
- The digraph conjecture of the [local report](sbo-icp-session/subagents/local_REPORT.md) survived an adversarial search on up to 10 vertices. Repeating it there is of little use.
- For delta-matroid polytopes with IDP, every coordinate has a saturated split: [false](sbo-icp-session/subagents/selfdual_REPORT.md) for $\emptyset$, all pairs and all triples on four elements. Some coordinate always worked in the tests.
- There, two coordinates cannot both fail: [false](sbo-icp-session/subagents/selfdual_REPORT.md#6-how-to-choose-the-coordinate) for a direct sum of two copies. The coordinate nearest to 0 or 1 always works: false for one copy. Failures occur only near a base: [false](sbo-icp-session/subagents/selfdual_REPORT.md#7-search-for-a-point-where-every-coordinate-fails) on five elements.
- A point where every coordinate fails was not found, over all types on at most five elements and gluings on up to eight. Repeating this search is of little use.
- For delta-matroid polytopes with IDP, two swaps always lower the index: [false](sbo-icp-session/subagents/swaps_REPORT.md) on six elements, though true at 20 million points on at most five. The flip rule at gap walls is false there too, on five elements.
- Two swaps suffice for a half-sum of four vertices whatever the coordinates: [false](sbo-icp-session/subagents/cellface_REPORT.md) on six elements. A split cell with one decomposed half-sum, or with all of them, always covers itself: false in samples on five and six elements. Other common bases are needed.
- With IDP, simplices of index prime to two given primes cover: [false](sbo-icp-session/subagents/prime_REPORT.md) for C10P and the primes 2 and 3. It is true for one prime.
- Unimodular simplices span all simplices modulo two: false for 800 of 1,738 small delta-matroid types. The polytope itself was always in the span.
- Joined cells of index two are always left with odd index: false, the sublattice changes between cells.
- The complex of saturated vertex sets of a delta-matroid polytope with IDP has homology only in the top degree: [false](sbo-icp-session/subagents/comparable_REPORT.md) for one type on five elements. It is false for [SBO matroids against pairs](sbo-icp-session/subagents/binary_REPORT.md) too, by the same polytope. Do not try to prove Question 1 by showing that this homology vanishes. Unimodular binary covers existed in all cases.
- Every point is in a unimodular simplex with an edge in a given direction $e_i$: false in samples. Some direction worked each time.
- IDP and covered facets give a unimodular cover: false for C10P. They give [one extra point](sbo-icp-session/subagents/extra_REPORT.md) at most, and C10P needs it. An argument that uses SBO only through IDP cannot do better.
- Removing the extra base by one exchange from a fixed choice: false for every base, and false for the base of [least ratio](sbo-icp-session/subagents/slab_REPORT.md#3-rules-for-the-choice-refuted), for an SBO matroid of rank five. Some base worked at all points tried.
- Not refuted but a dead end: proving all classes of simplices in dimension seven by reuse, as in dimension six. The proof [does not spread](sbo-icp-session/subagents/slab7_REPORT.md#4-why-more-time-does-not-help-yet). Use the slab cases.
- Count integers $x(S)$ exactly. Rounding errors on facets produced false failures.

## Already proved, and rediscovered

- Sparse paving matroids against a partition into pairs: [conjP](sbo-icp-session/subagents/conjP_REPORT.md).
- Reduction of all SBO pairs to one SBO matroid against a partition into pairs: [Theorem 15](sbo-icp-session/subagents/nodecube_REPORT.md).
