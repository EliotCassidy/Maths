# Box-perfect graphs · verification bundle

This archive contains the verification programs, reference logs and the
inputs needed to run them. The original software in `code/` is distributed
under the [MIT licence](../code/LICENSE). This grant covers the original
code only. No third-party papers, working notes or referee reports are
included.

## Environment and commands

Use Python 3.13.3, NetworkX 3.7, a C++17 compiler supporting signed
integer overflow checks and nauty 2.9.3. Only the last census command
needs nauty. Install [nauty](https://pallini.di.uniroma1.it/) separately
and put its `geng` or `nauty-geng` executable on PATH. From the extracted
root, before running the checks, verify the manifest with
`shasum -a 256 -c SHA256SUMS`. Keep Python assertions enabled.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
sh audit/check.sh
sh audit/second/check.sh
python3 code/audit/pools.py
python3 code/audit/chordal.py
python3 code/audit/feasible_sets.py
python3 code/audit/split_examples.py
python3 code/audit/final_checks.py
python3 code/audit/census.py
```

The first command after installation regenerates the five primary logs,
including the exact matrix enumeration and distribution of extension
minima. The second compares four sets of output against saved logs,
including the split witnesses. The pool check compares isomorphism
classes across two lists of test instances. The chordal check builds
connected parents by adjoining a simplicial vertex to a nonempty clique
and tests total unimodularity by exact signings.

## Unit columns and split examples

The fifth command checks the coordinate-hyperplane argument on all
full-dimensional subsets of each four-bit parity class. It tests every
nonempty row set of every supplied doubly ordered matrix through order
eight, using integer elimination. It checks single-row enlargement on
perfect column-intersection graphs and reduction of each feasible
four-row set to a feasible triple. For odd holes it tests one fixed
perfect core with a distance-two chord. The outputs count row sets in
these hosts, including multiplicities of labelled arrays.

The sixth command reconstructs the eight zigzag examples from path
positions, compares them with graph6 labels in the second suite's log,
and checks the overlap with its larger examples. It also tests the split
at a good face, the stable sets of J and the three complement parents.
The reference outputs are in [feasible_sets.log](../audit/feasible_sets.log)
and [split_examples.log](../audit/split_examples.log).

## Testing the gap criterion and the graph constructions

The seventh command compares affine ranks on all cycle packings against
the odd-gap test for all 2,723 nonempty row sets of odd cycles of lengths
3 through 11. It builds 105 perfect cores, tests for odd holes and
antiholes, and enumerates maximal cliques. For every qualifying triple
and every superset, it checks affine rank in that core and solves the
perturbed edge equations in integers after scaling by $16m$. This tests
the strict inequalities on endpoint triangles in all 16,245 cases.

The same file checks the six-vertex bad face of $J$ among 13,263 nonempty
faces and the matching construction on all 516 labelled base graphs with
partial edge pairings on one through four vertices. It uses exact integer
elimination independently of the earlier suites. See
[final_checks.log](../audit/final_checks.log).

## Regenerating the graph censuses

The last command uses `geng -cPq n` for orders 6 through 9 and
`geng -ckPq 10` for the connected perfect K₄-free hosts of order 10.
No earlier obstruction list enters generation or the minimality test.
Comparison with the stored labels by isomorphism follows each level.

A minimal obstruction is connected by the product rule for stable-set
polytopes. Every bad face in one has full support, since a coordinate
identically zero could be deleted. Its tight maximal cliques cover the
vertices. Otherwise restricting a positive relative-interior point to
the other vertices preserves all tight cliques and their minors. A
full-support bad face has codimension and dimension at least three. In
rank at most two every independent binary row family is equimodular.
In dimension at most two, subtract a fixed stable vertex from the other
vertices of an affine basis and flip its occupied columns to make the
differences binary. Complementary minors then give the same conclusion.
Thus the search starts at order six.

The C++ filter enumerates maximal stable sets and maximal cliques.
It intersects families of maximal stable sets meeting selected cliques.
When all vertices are in common tight rows, every transversal must be
maximal, so this family is the full vertex set of a face. Its common
cliques give all tight rows, as vanishing coordinates have been excluded.
The filter compares nonzero maximal minors of a row basis by exact
elimination and determinant expansion. Signed overflow aborts the run.

To reach any target face, choose a row covering a still uncovered vertex.
The filter branches on all such rows, then on all further strict
intersections. Intersections that lose support or have fewer than four
points cannot reach the target. Once covered, a strict subface raises
codimension, so recursion stops at rank n−3. The Python driver rejects
any surviving graph containing a previously generated smaller obstruction,
using degree signatures only to filter exact induced isomorphism tests.
At order ten the restriction to K₄-free graphs is valid by heredity.

The original generator version was not recorded. Versions above identify
the new run. Comparisons are independent of graph6 labellings.
