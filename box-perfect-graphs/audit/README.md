# Internal review and revision notes

Start with the [positive feasibility revision](positive-feasibility.md) and the [replication guide](../REPLICATION.md). The [previous revision](post-split.md) covers the first changes after the split. The [two-paper revision](second-round.md) records the split. The [editorial revision](revision.md) and the notes below refer to earlier manuscripts.

See also the [second internal review](second/README.md) of revision 77352c1,
including the short proof and the checks added in the subsequent revision.

The [PDF](report.pdf) and [text](report.md) record an AI-assisted referee-style
assessment of [6b7451e](https://github.com/EliotCassidy/Maths/tree/6b7451efa67ebe9c2da5a1d7f5b5231e3e855fed/box-perfect-graphs).
The recommendation and original numbering refer to that earlier manuscript.
This review is internal. It provides no external peer endorsement.
See the [revised preprint](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf).

## Changes in the preprint

* The abstract and introduction state the scope of the answer to Cameron and Edmonds. The graph-only formulation follows from Corollary 9.10 and Theorem 10.2. The introduction compares it with Chervet and Grappe (2024).
* Sections 1–5 specify the permitted binary rows, perfect host, extension conventions, positive minimum and the hypotheses of the fractional witness. Proposition 4.2 proves the conditional bound for two rows. The order-three case is separate.
* Section 6 distinguishes the two five-vertex cores and the repeated-unit example. Theorem 6.4 proves minimality for two specified families. Proposition 6.5 settles former Section 12, item 6 negatively with a twelve-vertex graph. Theorem 7.2 is independent of the removed historical Leaf Lemma remark.
* Sections 8–10 distinguish the witness conjecture from unrestricted splitting, specify basis and promise assumptions and clarify the parity argument. Section 12 retains the bounded-degree problem.
* Section 11 counts six classes at (6,6) and two at (4,5) for maximum row weight and positive minimum. They represent 112 and 38 doubly ordered arrays, respectively.

## Running the checks

Use a C++17 compiler, a POSIX shell and Python 3.11 or newer with NetworkX.
Keep assertions enabled. From `box-perfect-graphs/` run the following command.

    sh audit/check.sh

The implementations in [code/audit](../code/audit) read the archived inputs in
[data](../data). This regenerates five logs and places intermediate files in a temporary directory. The programs do not import the author's testing code. The run can take several minutes. To typeset the report, use Pandoc 3 and Tectonic with the usual LaTeX packages cached locally, then run `sh render.sh` in this directory. The PDF does not require the source files for reading.

## Checks and boundaries

* enumerate.cpp uses packed signed column sums to evaluate the Ghouila-Houri signing criterion on proper row subsets. classes.cpp tries every ordering of the rows, sorting columns for a canonical representative. matrix_checks.py compares the exact arrays with mntu_dlex_3.txt through mntu_dlex_8.txt and determines extension sizes independently of the archived optimisers.
* graph_checks.py computes tight sets of faces from stable-vertex masks and compares basis minors after removing identically zero coordinates. Sparse rows and columns are peeled only to certify TU. Failure of that shortcut falls back to the original rows. The graph labels come from cens9_small_obs.txt, cens9_minimal9.txt and k4f_classify_out.txt. These checks do not regenerate the full lists. The revised tests enumerate bases at full tight rank. In `graphs.log`, `[True]` denotes a witness with distinct units, `[False]` requires repeats and `[]` excludes all such mnTU witnesses. The 39 witnesses on the K₄-free list allow any determinant-two block.
* parity_checks.py tests all candidate rows and odd cliques on nonempty perfect atlas graphs, and compares binary-list feasibility and forced-set intersections against those face tests. For J and the twelve perfect completions it restricts the selected rows to maximal cliques. For the unequal-sides graph it permits every clique.
* extension_checks.py verifies the twelve-vertex witness for Proposition 6.5 and the GCrr}{ table entry.
* reduction_checks.py tests matching hosts and three small chain formulas. The columns in the formula output give the formula, vertex count, face count, satisfiability and number of bad faces. These are spot checks. The universal arguments are in the report.

The included outputs are matrices.log, graphs.log, parity.log, extensions.log and small.log.
