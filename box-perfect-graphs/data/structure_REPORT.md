# General perfect graphs and Conjecture 9.1

> This report uses the combined manuscript’s numbering. See the [current papers](../README.md) and [correspondence table](../audit/second-round.md).

The [pool comparison](../code/audit/pools.py) finds 125 distinct classes in
the original lists and 126 in the 137 entries of the second audit, with 118 in common.

The [second review checks](../audit/second/README.md) include all eight
face-conditioned split certificates needed for the 86 K₄-free entries.
Theorem 9.2 still refutes the general conjecture. Section 12 asks what
happens if the split condition is relaxed.

The complete proofs are in [Section 9](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf) (see
[source](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.tex)). This report distinguishes the versions of the conjecture
and describes the exact tests. Nothing here assumes a bound on the clique number unless stated.

For intrinsic minimality, the free-pair rule and the extension to all graphs,
see [the follow-up report](intrinsic_REPORT.md).

## 1. Which conjecture?

**[PROVED] The witness version of Conjecture 9.1 is false.** This is the formulation
of the amended conjecture in [the nine-vertex census](census9_REPORT.md) §2.
A unit extension uses a basis of tight binary clique rows on a bad face, with a square block of determinant magnitude two and at least one unit column. Units may repeat. A split must satisfy the Split Lemma
for a bad face of the smaller perfect graph. The other operations are CGR unfolding
and complement followed by adjoining a universal vertex.

**Counterexample J (Theorem 9.2).** Its graph6 code is `Ilu]@_Wz_`. With labels 0–9,
make precisely the pairs contained in the following seven cliques adjacent.

| clique index | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| vertices | 0149 | 0169 | 0345 | 0459 | 129 | 237 | 348 |

It is perfect with clique number four. Its unique bad face F has tight indices
1,3,4,5,6. Its stable sets are 789, 39, 2568, 246, 1578 and 028. They form a
full-support 5-simplex. Its matrix on 01234 is the odd 5-cycle, with four unit
columns and a column of weight three at vertex 9. The six stable sets distinguish
every pair of graph vertices. Any Split-Lemma split from a bad face would yield
a bad face with two identical coordinates. There is also no candidate for the new
degree-two vertex of a CGR unfolding, and no universal vertex.

The proof of minimality uses two short arguments. In the row order 5,4,1,0,3,2,6
all columns are circular intervals with only one wrapping column. Alternating signs
and even weights in a binary minimally non-TU matrix force every bad face inside F.
Five facets of F have cyclic orders making all coordinates circular intervals.
The sixth has a bipartite incidence matrix after translation and sign changes.
These arguments cover all subfaces, including those with zero coordinates.
See the paper for the explicit orders and the six cases in the row argument.

**Scope [PROVED].** Keep the two qualifications when citing the counterexample.

* If splits are unrestricted, identifying 0 and 2 with the union of their
  neighbourhoods gives a chordal graph with an induced 3-sun. Reversing this is
  an unrestricted split producing J.
* The seven maximal clique rows are independent over the two-element field.
  Thus even allowing good faces cannot give a determinant-two extension using
  only maximal clique rows. If arbitrary clique rows and a good face are allowed
  together, however, rows 8, 27, 016, 035, 045, 059, 348 give an example in J
  with unit columns 1,2,6 and determinant −2 on the rest. The face forces x₈ = 1.
* **[OPEN]** The broader readings of the original sentence allowing arbitrary
  splits or a good face with nonmaximal clique rows are not refuted by J.
  The witness interpretation explains how a non-box-perfect graph is produced.
  An arbitrary graph split does not generally preserve non-box-perfection.

## 2. General theory [PROVED]

**Theorem 9.4.** For every bad full-support face with good covers, including
every maximal bad full-support face, let r be the tight rank.

1. Every bad elementary direction has r+1 nonzero entries, with magnitudes
   1,…,1,2 up to scaling. The separation of column lines in Theorem 8.11
   works without a row-weight bound. With three distinct magnitudes the
   separation condition would force just three coordinates, too few to span.
2. There is a tight-clique row basis B whose nonzero maximal minors have
   absolute values 1 and 2. An arbitrary row basis has these values up to a
   common factor. The integer right inverse comes from a flag of faces and
   the 0/1 slacks of stable sets. This qualification matters because arbitrary
   face-defining matrices may be rescaled.
3. For any maximum absolute determinant basis A of B, the columns of A⁻¹B
   are zero, unit vectors or dense sign vectors divided by two. At least one
   of the last kind occurs. An integral column supported on two or more
   indices would turn a dense half-column into a mixed column after a basis
   exchange. The dichotomy rules this out.

**Theorem 9.6.** The following procedure describes an obstruction family
independently of box-perfection. On n labels choose r sets B, n−r+1 sets S,
r marked labels C and a subfamily R of B. Require all of the following.

* Each member of B meets each member of S exactly once and S covers all labels.
* No nonempty subfamily of B has empty symmetric difference. No nonempty
  even-sized subfamily of S has empty symmetric difference.
* Each member of B contains a positive even number of marked labels. Each
  marked label lies in an even number of members of R, while the total number
  of incidences between R and C is 2 modulo 4.

Force edges inside members of B and nonedges inside members of S. Complete
the other pairs arbitrarily and keep perfect graphs. A perfect graph is box-perfect
iff no induced subgraph belongs to this family. Enumerating in increasing order
and excluding graphs containing earlier retained members gives exactly the minimal
obstructions. This is a set-system characterization. It does not imply a polynomial
recognition algorithm, uniqueness of the bad face or an operation-based decomposition.

The proof uses the graph criterion in [CGR](../papers/1804.08977v1.pdf), Thm 1.4
and §6, and the face-defining pair viewpoint of [Chervet–Grappe](../papers/WBPGT.pdf),
Thm 2. The parity requirement is obtained from the determinant-two basis in
Theorem 9.4. The converse follows by reducing a linear system with odd denominators
modulo two. Section 9 gives all arguments.

**Corollary 9.7.** A second description drops both independence tests and all
cardinality constraints. Choose a stable-set cover and use **all** maximal cliques
hitting every set of the cover as B. The last bullet then suffices for the
forbidden-induced-subgraph characterization. Searching just some of these cliques
without the other hypotheses would lose the proof of sufficiency.

## 3. Reproduction [COMPUTED]

Run from `box-perfect-graphs/` with Python 3.10+ and assertions enabled.

    python3 code/parity_obstruction.py 'Ilu]@_Wz_'
    python3 code/structure_exact.py

The first command searches induced subsets in increasing order and returns a
smallest witness using Corollary 9.7, or reports box-perfection for a perfect
input. The CLI accepts short graph6 strings. The example returns all ten vertices
with C = 01234 and R consisting of the five tight cliques. The search enumerates
intersections of families of stable sets hitting cliques. For any proposed cover,
enlarging it to all stable sets hitting its common cliques preserves those common
cliques. Thus this enumeration suffices. The two parity conditions are solved by
binary elimination. A second verifier enumerates vertex subsets directly to check
the common cliques in the reported witness. The search is exponential.

The second script checks the graph J by generating every nonempty face as an
intersection of tight inequalities. Integer determinants on tight rows and
on stable-set differences agree on all **13,263** faces of its polytope with
**52** vertices. Exactly one face is bad. The script checks the unrestricted
split and good-face examples as well.

For the other tests, faces in the table are proper nonempty full-support faces.
The parity column counts individual faces passing the stable-cover criterion
with positive even traces. A bad face having a bad cover need not pass it.

| input | graphs | faces | bad | parity | bad with good covers | maximum column bases checked | bad directions checked |
|---|---:|---:|---:|---:|---:|---:|---:|
| J | 1 | 127 | 1 | 1 | 1 | 1 | 5 |
| pooled lists | 125 | 32,299 | 125 | 125 | 125 | 125 | 403 |
| nonempty perfect NetworkX atlas graphs through 7 | 1,105 | 31,921 | 30 | 27 | 20 | 21 | 68 |
| random extensions | 100 | 15,720 | 508 | 488 | 172 | 191 | 719 |

The pooled lists are `cens9_small_obs.txt`, `cens9_minimal9.txt`,
`k4f_minimal_10.txt` and `minimal_nonTU_chordal_10.txt`. Random extensions
use seed 91027, adding one vertex to an obstruction from the first two lists
and retaining perfect outcomes. Samples can overlap. The tests verify the
flag construction, column normal form, elementary directions, the two set
families and the parity witness. They are separate from the hand proofs.
