# Second referee review of 77352c1

The [PDF](report.pdf) and [text](report.md) record an internal AI-assisted
review of [77352c1](https://github.com/EliotCassidy/Maths/tree/77352c103ffbb3c2329e6fafe3d949efe3716d65/box-perfect-graphs).
The report refers to the earlier 39-page manuscript. The [revision](https://github.com/EliotCassidy/Maths/blob/cd11f70f9a3f46232502d7a986fec1d7c06a4b7d/box-perfect-graphs/paper/main.pdf)
incorporates the direct proof as Theorem A in §1.1 and retains the structural
proof in §§8–10. It also strengthens the exclusion of four to the positive
minimum in even order and gives an analytic proof for both matrices in
Proposition 5.8. Section 12 reflects these changes.

Run `sh audit/second/check.sh` from `box-perfect-graphs/` with assertions
enabled. The programs in [code/audit/second](../../code/audit/second)
were tested with Python 3.13 and NetworkX 3.7. They read the [data](../../data)
in this repository. Only the graph labels are used from the graph files.
The script compares fresh output in a temporary directory with each saved log.
To typeset the historical report with Pandoc and a populated Tectonic cache,
run `sh typeset.sh` from this directory.

* verify.py filters possible non-TU blocks, tests exact determinants on stable-set differences, and tests reverse operations. It uses zero-based graph6 labels. U means a determinant-two block with unit complement, F means a valid unfolding, and UF means both. When neither holds, S means a verified face-conditioned split, C means complement followed by a universal vertex, and NONE means no witness found. A split record gives x, y, added neighbours of x after merging, and a common parent clique. The report's proof explains the row projection. An unfolding record gives the two copies and the removed middle vertex. The split search is used for positive witnesses. The exclusion for J follows from its unique bad face and unequal coordinates as in the paper.
* circuits.py uses the graph labels in verify.log. It computes all primitive bad directions up to sign on the indicated faces, checks the odd basis exchange and tests binary span membership, also after pruning the rows. Counts include graph list overlaps.
* chains.py checks the minimal supports in the four-triangle reduction. Columns give the formula (signed literals), graph order, number of bad faces and number of distinct minimal supports. Truth-table choices are compared as sets, not just by counts.
* maxima.py computes feasible extension sizes for the supplied perfect cores. Orders four to six use all supplied doubly ordered arrays, orders seven and eight use class representatives. It skips imperfect cores. The groups compare maximum rows with their given column labels. Additional assertions check the four-row case split on all 256 families of even subsets and the path and interval orders of Proposition 5.8. Its final test checks all proper square minors of the two order-six examples.

The review is an internal AI-assisted assessment. The scripts provide finite tests. Global census completeness and priority claims are outside their scope.
