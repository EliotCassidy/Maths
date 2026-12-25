# Incidence graphs, verification and the complexity of recognition

> This report uses the combined manuscript’s numbering. See the [current papers](../README.md) and [correspondence table](../audit/second-round.md).

The preprint now writes Γ(X₀,M) for the host denoted H(J,M) below.
The restricted complexity claims in Theorem 10.5 assume the host promise.

Theorem A in §1.1 also gives a direct proof of the graphical criterion.
Theorem 10.2 decides admissibility and computes forced vertices. Its
elimination procedure does not by itself extract a list of transversals.

See [Sections 10.1–10.3 of the paper](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf), and the
[proofs in TeX](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.tex). The terminology is from
[Definition 9.8](intrinsic_REPORT.md). The complexity statements concern
graphs of unbounded clique number.

## [PROVED] Three different questions

| Input | Task | Result |
|---|---|---|
| Bipartite graph with its sides specified | Realise it as the incidence graph of some admissible pair | Binary elimination and an explicit split host |
| Perfect host and proposed pair | Verify admissibility | At most 2n + 1 maximum-weight stable-set calls |
| Perfect host and proposed pair | Find its forced vertices | At most (n − size of C + 1)(2n + 1) calls |
| Perfect host alone | Decide whether any pair exists | NP-complete even on the represented hosts below |
| Same hosts and a cycle length supplied with the input | Find whether a pair with that incidence cycle exists | NP-complete |
| Arbitrary graph | Decide box-perfection | coNP-complete |

**Theorem 10.1.** With k ≥ 3 clique vertices, take a basis of the binary
even-weight subspace of dimension k − 1. Append arbitrary nonzero even
columns, then the sum modulo two of all columns so far. Reject a zero final
column and require total weight 2 modulo 4. Up to reordering the mark
columns, this generates exactly the possible graphs. Repetition is allowed.
To see that no ambient condition is missing, make the marks a clique and
attach one independent vertex to the marks on each row. This realisation
does not assert minimality. With mark degrees two, suppression gives the
connected loopless Eulerian multigraphs with an odd number of edges.

**Theorem 10.2.** On perfect inputs, admissibility is equivalent to expressing
C as the symmetric difference of an even number of stable transversals.
At most n + 1 suffice. The algorithm finds a rational spanning family
of transversal differences by retaining both varying directions and
objectives proved constant. The sum of the two dimensions increases at
every iteration. Binary elimination needs care. A rational basis can lose
rank modulo two, so the algorithm first replaces a participating row in
each binary dependence by half the corresponding integral sum. A fixed
nonzero maximal determinant halves each time. The flag lemma guarantees
that the resulting space modulo two equals the span of actual differences.

The implementation in [incidence.py](../code/incidence.py) accepts a
maximum-weight stable-set callback. The general polynomial bound uses
[Grötschel, Lovász and Schrijver, §6](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1984b.pdf).
For the reduction hosts we implement the oracle directly. For tests on other
small graphs we use exhaustive maximisation. The code does not include
a general ellipsoid-based optimiser.

## [PROVED] Why a general polynomial search would imply P = NP

**Theorem 10.3.** Start with a simple graph J. Make its vertices a clique
and add a vertex for each edge adjacent to both endpoints. Add a matching
M between these new vertices. Call the resulting graph H(J,M). A set of
edges is compatible if it contains no matched pair. H is weakly chordal.
It fails box-perfection precisely when J has a compatible odd cycle or
three compatible edges at one vertex. A cycle gives an odd sun and the
three edges give the complement of the 3-sun with a universal vertex.

The key converse rules out unintended obstructions. At a face of the
stable-set polytope, clear zero coordinates. If both endpoint triangles
of a matched pair are tight, the entire positive core support lies in the
union of their endpoints and the core is tight. After eliminating redundant
matching rows, each outside column has at most one nonzero entry.
With slack core the remaining edge rows are compatible and bipartite.
With tight core and at least four positive core vertices they form paths
and even cycles, whose edge rows remain totally unimodular with the ones
row added. With smaller support, subtracting the core row reduces each
two-entry row on the core to at most one entry. Thus all faces are good.
The proof of this equivalence can use the face criterion directly without
the general normal form in Section 9.

**Corollary 10.4.** For a supplied J and M, check triples at each vertex.
Then delete one edge of each matched pair in all possible ways and test
bipartiteness. This takes 2 to the power |M| times a polynomial. With a
bounded matching it is a polynomial detector. The algorithm returns the
marked core and the corresponding cliques, adding the full core row for
the three-edge case.

**Theorem 10.5.** The direct reduction from
[3-SAT, Karp problem 11](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf)
makes J subcubic and triangle-free. Local matches prevent compatible
three-edge stars. Each odd cycle traverses a series of variable and
clause choices and a fixed odd return path. The remaining matches forbid
selecting a literal made false by the chosen assignment. All routes have
the same length, so even the required incidence cycle length can be given
in advance. That length grows with the input. The number of maximal
cliques of H is at most 1 + |E(J)| + |M|. The coNP upper bound for
box-perfection also appears in [Ding, Zang and Zhao, Theorem 1.5](../papers/1608.04572v2.pdf).

**[PROVED]** The reduction here uses an unbounded core clique.
[Section 10.4](k4_hard_REPORT.md) gives a different reduction for K₄-free
perfect graphs. The specified cycle length above is allowed to grow.
For a constant length in the K₄-free class, enumerating all candidate
cycles and testing them is polynomial.

## [COMPUTED] Reproduction

From the project directory with Python 3.10+, NetworkX, NumPy and SymPy,
run with assertions enabled.

    python3 code/incidence_check.py
    python3 code/ear_conflicts_check.py
    python3 code/ear_conflicts.py

The third command demonstrates a 5-cycle, the same cycle with one
matched pair, and a three-edge star. The first and third give explicit
pairs. The second gives None. In the Python API label vertices of J by
range(len(J)) and write each edge with the smaller endpoint first.

    from ear_conflicts import find_pair, host, host_oracle
    from incidence import forced_vertices, verify_pair
    import networkx as nx

    J, M = nx.cycle_graph(5), []
    H, labels = host(J, M)
    c, rows = find_pair(J, M)
    oracle = host_oracle(J, M)
    assert verify_pair(H, c, rows, oracle)
    assert forced_vertices(H, c, rows, oracle) == (1 << len(H)) - 1

Run this snippet with the code directory on the Python import path.
All marked sets, rows and stable sets in the API are integer bitmasks.

### Abstract incidence graphs and pair verification

The [incidence tests](../code/incidence_check.py) enumerate multisets of
nonempty even neighbourhoods on a labelled clique side. They compare
the binary test with direct enumeration of every proper nonempty row
subfamily. For k ≤ 4 every accepted list gets an explicit host test.
For each larger k the first 25 accepted lists get that test.

| k | Marks | Multisets | Accepted | Host tests |
|---|---|---:|---:|---:|
| 3 | 3–7 | 110 | 10 | 10 |
| 4 | 4–7 | 3,312 | 136 | 136 |
| 5 | 5–7 | 166,668 | 2,952 | 25 |
| 6 | 6 | 1,947,792 | 6,912 | 25 |

The same tests compare both admissibility and the exact forced mask
against the direct definition as implemented by the earlier
[intrinsic checker](../code/intrinsic.py). They include every candidate
parity pair using maximal cliques on the listed inputs and check the
oracle-call bound. Counts concern pairs, so a graph can contribute zero
or several. A separate test checks recovery of full binary rank on
integral bases with powers of two introduced by scaling.

| Sample | Graphs | Accepted | Rejected |
|---|---:|---:|---:|
| Perfect NetworkX atlas, including empty graph | 1,106 | 21 | 228 |
| Pooled obstruction lists | 125 | 129 | 231 |
| Random perfect extensions | 100 | 187 | 210 |

The pooled files are cens9_small_obs.txt, cens9_minimal9.txt,
k4f_minimal_10.txt and minimal_nonTU_chordal_10.txt. The extension
sample uses seed 102243 and adds one random vertex to a graph from
the first file, retaining perfect outcomes with replacement.

### Hosts and formulas

The [reduction tests](../code/ear_conflicts_check.py) use each NetworkX
atlas J on one through five vertices with at most five edges and every
matching on its edge set. The 313 inputs are counted before any
isomorphisms of the hosts. They yield 135 claw witnesses, 33 cycle
witnesses and 145 negative results, testing for claws first. The exact
face check enumerates 2,768,759 nonempty faces, of which 7,924 are bad.
It skips determinant comparisons when there are fewer than four stable
points or fewer than three distinct tight rows after clearing zeros.
These cases are good by dimension or by the binary row bound.

For 150 additional random hosts there are 63 claw witnesses, 12 cycle
witnesses and 75 negative results. All 463 inputs are checked against the
previous exhaustive pair finder. Every positive output is verified using
the polynomial host oracle. Ten signed weight vectors per host also
compare that oracle with exhaustive stable-set optimisation. The oracle
tries no core vertex and each possible single core vertex, then chooses
the highest positive available weight in each outside matching component.

The formula suite uses one to three clauses, with three literals per
clause from two variables, up to reordering clauses and literals, allowing
repetitions. It enumerates 171,552 simple terminal paths for 1,770 formulas
including 66 unsatisfiable formulas. Another 100 random formulas over
three variables contribute 52,530 paths and are all satisfiable. The
tests check degrees, matched pairs, triangle-freeness, bipartiteness
after removing the return path, common path length, and agreement of
compatible path existence with truth tables. The formula tests use J
directly. The much larger hosts of the reduction are covered by the
proof, not an exhaustive face enumeration. The random host and formula
batches use a single generator seeded with 10021.
