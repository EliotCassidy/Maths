# Recognition on K₄-free perfect graphs

> This report uses the combined manuscript’s numbering. See the [current papers](../README.md) and [correspondence table](../audit/second-round.md).

The preprint calls the two parts V₀ and V₁. This report retains the original labels.

The [second replication](../audit/second/chains.log) compares the actual
minimal supports with truth-table choices on nine small formulas using
[chains.py](../code/audit/second/chains.py). The bounded-maximum-degree
question remains open in §12.

Full proofs in [§10.4 of the paper](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf), and
[TeX source](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.tex).

## [PROVED] Theorem 10.6 and Lemma 10.7

On perfect inputs of clique number at most three, recognising box-perfection
is coNP-complete. Deciding existence of a clean odd clique cycle is
NP-complete, both in the given graph and allowing an induced subgraph.
The same construction proves all three claims. It only uses four triangles,
and only one vertex can have degree greater than six.

| Additional restriction on a K₄-free perfect graph | Box-perfection |
|---|---|
| At most three triangles | Always |
| Exactly four triangles | coNP-complete |
| At most one vertex deletion needed for bipartiteness | Always |
| Exactly two vertex deletions needed for bipartiteness | coNP-complete |

For the easy side, a minimal obstruction has a maximal bad face whose
tight rows are a clean odd cycle by Corollary 8.12. All vertices occur
in these rows, since an unused vertex could be removed. The face has
dimension at least three, so there are at least three vertices outside
the marks, each requiring a distinct selected triangle. The marked odd
cycle itself contains a triangle by perfection. Any vertex common to all
triangles would then be a mark in three selected rows, which is impossible.
With exactly four triangles the face has dimension three, which yields
the four-transversal certificate via Theorem 10.2.

The large clique of the [ear-matching construction](recognition_REPORT.md)
is absent here. These are separate hardness results. The new reduction
does not impose weak chordality.

## [PROVED] Reduction and converse

Start with [3-SAT, Karp problem 11](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf).
Use nonempty clauses of one to three literals and only variables which
occur. The [constructor](../code/k4_hard.py) uses two bipartite chains.

* In the clause chain, junctions s through a are on the left. One
  right vertex per literal occurrence joins the corresponding consecutive
  junctions. A path through this chain picks one occurrence per clause.
* In the variable chain, junctions b through t are on the right. A pair
  of internally disjoint paths represents the two truth values for each
  variable. Each path has length twice the larger sign count. Assign
  each occurrence a distinct left vertex on the path making it false
  and join the occurrence to that vertex.
* Add st, ab, a left vertex q adjacent to every right vertex on the
  variable chain, and c adjacent to s,t,q. Add p on cs and r on ab,
  each seeing only its two endpoints. The four triangles are cst, csp,
  ctq and abr. Deleting c,r leaves a bipartite graph. To prove perfection,
  remove the simplicial p,r. In any induced subgraph containing c, its
  remaining neighbours either lie on one side of the bipartition or
  include an edge. In the first case the bipartition extends, and in
  the second a triangle exists and a third colour suffices.

A satisfying assignment plus a true occurrence per clause gives an odd
cycle via c, both paths and ab. Four stable transversals, displayed in
the paper, certify cleanness even in the full graph. The key to the
converse is that the two selected cliques at c must be csp and ctq.
The unselected cst is missed by some stable transversal. This forces
p and q, so no right vertex on the variable chain can be in that set.
Alternation must break at abr, with r present. Before ab the path must
stay on the clause chain because every variable-side left vertex has
at most one neighbour outside the forbidden right vertices. After ab
all clause junctions have already been visited. Every occurrence has
at most one remaining neighbour, so the path stays on the variable
chain. The chosen occurrence vertices and the selected variable-side
left vertices are simultaneously in the stable set. Thus the literal
choices are true.

The second converse proof needs only the face criterion and the
odd-cycle submatrix lemma. In the positive support of a bad face a tight
odd cycle forces the same two triangles at c. If cst is tight too, row
differences give p = t and q = s. Substitution and sparse-column
expansion reduce the row space to a TU basis from bipartite incidence,
a contradiction. Hence some stable vertex of this face misses cst.

**Corollary 10.8.** Every satisfying choice gives a minimal obstruction
on exactly 6 + 2m + 2Σ dⱼ vertices for m clauses and maximum sign counts
dⱼ. Every induced obstruction contains one of these supports. The common
order proves minimality and excludes any others.

## [COMPUTED] Failed shortcut

Sharing one conflict endpoint per sign gives a false positive on the
unsatisfiable formula (x ∨ y) ∧ (x ∨ ¬y) ∧ (¬x ∨ y) ∧ (¬x ∨ ¬y).
Two occurrences can be linked through the shared endpoint, bypassing a
clause junction. The corrected construction uses a matching of conflicts.
The regression test reconstructs the failed graph, verifies a positive
certificate there, and rejects the corrected graph in both SAT modes.

## [COMPUTED] Reproduction

Run from the project directory using Python 3.10+ with NetworkX, NumPy,
SymPy and python-sat including CaDiCaL 1.9.5. Keep assertions enabled.

    python3 code/k4_hard.py 'EyuG' 'FxVD?'
    python3 code/k4_hard.py --full 'EyuG' 'FxVD?'
    python3 -u code/k4_hard_check.py

The first graph is the 3-sun and the second is box-perfect. The CLI
accepts short graph6 strings. The library function parity_pair assumes
a perfect graph and checks the clique bound. Its certificate gives
cycle vertices, selected maximal cliques and stable sets with symmetric
difference equal to the cycle marks. Such a certificate establishes an
obstruction. It does not generally assert cleanness in the ambient graph.

The SAT detector knows only graph adjacency. It selects an odd number
of maximal cliques and an even list of stable sets meeting them all.
Their symmetric difference gives the marks. Each selected row must
contain a mark, hence exactly two by parity and the clique bound.
Marked incidence degrees are even. Extract an odd simple cycle from
this odd Eulerian multigraph and restrict the stable sets to the union
of the cycle rows. Full mode allows up to the largest even integer ≤
the graph order plus one, padding with equal pairs. Default mode stops
early below four triangles and uses four sets at equality. Both modes
are exact. Worst-case search time is exponential.

The [tests](../code/k4_hard_check.py) compare both modes on 4,717
box-perfect census entries of orders one through eight and all 87
minimal K₄-free obstructions through order ten. All agree. No minimal
example has a vertex common to all triangles. Exactly 25 have four
triangles, distributed as 1, 2 and 22 at orders 6, 8 and 10. Each
default certificate there covers the graph with four distinct stable
sets and has exactly three unmarked vertices.

The path test searches for all simple detours from s to t after removing
c,p,q,r and st. It propagates the transversal missing cst for both choices
of r, pruning unstable prefixes. It assumes neither the location of ab
nor the order of the chains. Its complete family of vertex supports
agrees with enumeration by truth tables and true occurrence choices.
For every such choice, the tests check the four transversals against
all maximal cliques of the actual graph.

| Formula sample | SAT | UNSAT | Path prefixes visited | Witness supports | Graph-only SAT tests |
|---|---:|---:|---:|---:|---:|
| All clause multisets in the small suite | 1,704 | 66 | 1,694,936 | 23,744 | 216 |
| Random, including planted contradictions | 73 | 27 | 23,596 | 432 | 100 |

The first sample uses the four signed literals of two variables in
multisets of three per clause, then multisets of one to three clauses.
The graph-only test runs in default mode on all one-clause instances,
every thirteenth multiset at each size starting at index zero, and all
unsatisfiable cases. The second sample uses seed 10404, one to four
clauses over the signed literals of three variables and an extra pair
of opposite unit clauses every fourth instance. It uses full mode on
the first ten graphs and default mode on the rest. Maximum orders
were 53 and 51. The formula tests and the SAT checks are separate
comparisons. The two samples may overlap.

The test also checks minimality by single vertex deletions for five
supports of orders 10, 12, 14, 18 and 22. For the one-clause formula
(x) and the contradiction (x) ∧ (¬x), a separate test enumerates
nonempty faces as intersections of tight constraints. It drops forced
zero coordinates, skips dimension at most two and fewer than three
tight rows where applicable, and compares maximal minors by exact
integer arithmetic on the rest. The first graph has 72,427 nonempty
faces including three bad faces, the second 679,455 and none. The
minimal bad-face supports agree with the predicted vertex sets.

**[OPEN]** The reduction leaves the bounded maximum degree problem open.
