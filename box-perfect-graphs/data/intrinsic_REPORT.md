# Intrinsic minimality and graphical forbidden structures

> This report uses the combined manuscript’s numbering. See the [current papers](../README.md) and [correspondence table](../audit/second-round.md).

Theorem A gives the graphical characterisation in the introduction.
Section 1.1 proves it directly. The structural route below also identifies
the vertices forced by a pair, which yields the minimality test.
The [second checks](../audit/second/circuits.log) test the shorter proof on
137 entries with overlaps, including 446 primitive bad directions up to sign.

Full arguments in [the paper](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf),
[TeX source](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.tex), Definition 9.8 through Proposition 9.11.
The proof starts from [Corollary 9.7](structure_REPORT.md).

## [PROVED] A whole-graph test

Choose marks C and maximal cliques R with 3 ≤ |R| ≤ |C| ≤ n − 3.
Their bipartite incidence graph has positive even degrees on both sides
and 2 modulo 4 edges. Every proper nonempty subfamily of R has odd degree
at some mark. For each clique Q with an odd number of marks, let T(Q) be
the stable transversals of R disjoint from Q.

* An admissible pair has T(Q) nonempty for every such Q.
* A pair forces v when some such Q has v in every member of T(Q).
* In a perfect graph the existence of an admissible pair is equivalent
  to non-box-perfection. Given existence, minimality means that **every
  admissible pair forces every vertex**. For a perfect completion under
  Definition 9.5 existence follows from Theorem 9.6.
* More generally G[W] is non-box-perfect exactly when one pair permits
  a choice from every T(Q) within W. A different choice is allowed for each Q.
  In particular the vertices forced by all pairs are exactly the intersection
  of all minimal obstruction supports, when at least one exists.

The choices cover their own union and every mark. All cliques common to this
cover have even trace. Additional common cliques with empty trace cause no
problem in the flag-basis argument. In the reverse direction, after taking
a minimal even dependence restrict the cover to the union of the remaining
rows before discarding unused marks. This preserves avoidance. Extend each
row to a maximal clique of G only after this step. No mark can enter a row
during extension because that would give an unavoidable odd clique.

Test only odd maximal cliques and occurrence of each mark c. For the latter
use one selected K containing c and take Q = K − {c}. Any other odd clique
extends to an odd maximal clique or can be avoided by including a new mark
from an even maximal extension. The reduction works within any W.

The paper also gives a Boolean formula in the free pairs alone. For any
candidate family whose rows become cliques, and each v, some odd set Q
must become a clique and every set disjoint from Q and v meeting each row
exactly once must acquire an internal edge. This accounts for competing
patterns without generating any smaller graphs.

## [PROVED] Boundaries and examples

* For B = R = {015, 126, 237, 34, 40}, S = {4567, 036, 147, 245},
  C = 01234, let p, q, r, s denote edges 02, 07, 13, 35 respectively.
  Perfection is p or r. Within perfect completions, minimality requires
  and suffices to avoid both conjunctions pq and rs. The original pair
  always forces all vertices. Adding 07 to the completion with only 02
  creates a competing 3-sun on 012567.
* In the minimal graph `GCrmt[` every admissible pair has four cliques and
  five marks. A square restriction in Definition 9.8 would fail.
* For arbitrary graphs add odd holes and odd antiholes to the forbidden
  structures by the [strong perfect graph theorem](https://annals.math.princeton.edu/2006/164-1/p02).
  Both types are minimal because bipartite and cobipartite graphs are box-perfect.
* Induced minors cannot work. Every graph is an induced minor of a bipartite
  graph by subdivision. In the perfect graph `FxVD?`, contracting 34 yields
  a 3-sun. The labels of a, b, c, x, y in Proposition 9.11 are 0, 1, 2, 4, 3.

## [COMPUTED] Reproduction

Run from the project directory with Python 3.10+ and the project dependencies.

    python3 code/intrinsic.py 'GxfB@_' 'GxfBD_' 'GCrmt[' 'FxVD?' 'Ilu]@_Wz_'
    python3 code/intrinsic_check.py

The first command reports minimal, nonminimal, minimal, box-perfect, minimal.
The second graph has dispensable vertices 3 and 4. Each can be omitted
individually while retaining an obstruction. The list alone makes no assertion
about omitting an arbitrary collection simultaneously. The CLI counts pairs
with maximal rows and shows one pair with one forcing clique per forced
vertex, preferring an example that fails to force everyone. On imperfect
inputs the CLI classifies minimality by the odd-hole and odd-antihole test.

The verification script checks the atlas by computing chromatic numbers
on all induced subsets with a stable-set recurrence. Among all 1,253 graphs
there are 147 imperfect graphs, three minimal. In the 1,106 perfect graphs
including the empty graph, 1,088 are box-perfect, two minimal and 16
nonminimal non-box-perfect.

For perfect inputs the script compares enumeration by independent prefixes
with direct enumeration of row subsets, subfamilies and all odd cliques.
Independently it enumerates all nonempty faces, including zero-coordinate
faces, by intersecting the sets of stable points tight on each constraint.
It compares absolute maximal minors on a row basis by exact integers.
For **each** W it compares the predicted existence of choices inside W
with containment of an actual bad-face support. Counts below are per sample,
with possible overlaps across and within samples.

| Perfect inputs | Graphs | Nonempty faces | Bad faces | Subsets W | Parity pairs before avoidance | Admissible |
|---|---:|---:|---:|---:|---:|---:|
| Atlas through 7 | 1,106 | 815,930 | 50 | 126,715 | 249 | 21 |
| Four free pairs, perfect outcomes | 12 | 29,492 | 74 | 3,072 | 25 | 21 |
| Contraction example, 3-sun and J | 3 | 14,449 | 2 | 1,216 | 2 | 2 |
| Random perfect extensions | 100 | 507,388 | 682 | 45,952 | 536 | 173 |
| Pooled census entries | 125 | 1,861,455 | 125 | 105,408 | 360 | 129 |

All comparisons agreed. The template test additionally enumerates
nonmaximal candidate rows on all 12 perfect outcomes and checks the four
imperfect outcomes. It obtains five minimal and seven nonminimal perfect
completions. The contraction is checked by graph isomorphism.

The pooled files are `cens9_small_obs.txt`, `cens9_minimal9.txt`,
`k4f_minimal_10.txt` and `minimal_nonTU_chordal_10.txt`. All 125 entries are
minimal. Of these, 121 have one admissible pair using maximal cliques.
The other four have two each, of sizes (4,5) for `GCrmt[` and (5,6)
for `H@MQW~^`, `HAGX|Z^` and `HCXHg}~`. Random samples use seed 9517,
choosing from the first file with replacement and adding one vertex
with a uniformly sampled neighbourhood, rejecting imperfect outcomes.
All 100 are nonminimal as expected from the construction.

**[PROVED]** [Section 10](recognition_REPORT.md) now distinguishes
polynomial verification of a proposed pair from NP-complete detection
in a perfect graph. Theorem 10.2 computes the forced set of each pair
without enumerating maximal cliques. Theorem 10.6 gives [hardness at clique
number three](k4_hard_REPORT.md). Unrestricted splits remain **[OPEN]**.
