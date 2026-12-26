# Reproducing the enumerations

For the two preprints use the [standalone verification bundle](replication/box-perfect-replication.zip)
and its [instructions and search proof](replication/README.md). It contains
the pinned Python dependency, a SHA-256 manifest and the MIT licence for
original code. The exact checks below supersede the historical searches.

For the original exploratory programs, work in a fresh copy of the archived project. Some original scripts write into
`data/`, cache intermediate levels, or resume a previous search. Keep the
distributed files for comparison. The census labels depend on the version of
nauty. Regenerate all lower levels with the same version if labels differ.

## Checks on archived data

From `box-perfect-graphs/`, with Python 3, NetworkX and a C++17 compiler, run

```sh
sh audit/check.sh
sh audit/second/check.sh
python3 code/audit/pools.py
python3 code/audit/chordal.py
python3 code/audit/feasible_sets.py
python3 code/audit/split_examples.py
python3 code/audit/final_checks.py
python3 code/audit/census.py
```

The first command regenerates the doubly ordered matrices through order
eight, classifies them by exhaustive row permutations and sorted columns,
and checks the original graph lists and small reduction examples. See
[audit](audit/README.md) for the scope of each test. The second runs the
[second suite](audit/second/README.md). Neither regenerates all graphs.

The third compares graph6 encodings by exact graph isomorphism. The first
pool consists of 11 entries through order eight, 27 of order nine, 80
K₄-free entries of order ten and seven chordal entries of order ten.
The second comprises 38 small entries, 86 K₄-free entries, twelve further
test cases and J. It contains 115 singleton classes and 11 classes occurring
twice. The two pools share 118 isomorphism classes.

The fourth command regenerates connected chordal graphs from a single
vertex by adjoining a simplicial vertex on each nonempty clique. Each
connected chordal graph of order at least two has a simplicial vertex
whose removal preserves connectivity. Isomorphism testing removes
duplicates. Stored graphs are used only for comparison. The check tests
total unimodularity by exact Ghouila–Houri signings. For a TU parent,
an extension at a maximal clique preserves TU. At a proper subclique the
new row is added to the old rows and the new vertex column is a unit.
Column expansion reduces the test to adjoining that row on the parent
columns. On deletion of an old vertex, use the inclusion-maximal nonempty
traces of the enlarged clique family. The [counts](audit/chordal.log)
include all regenerated parent classes and agree with the archived
obstructions at orders nine and ten.

The fifth command checks the four-dimensional parity argument and tests
every nonempty row subset on the prescribed cores of the 2,606 supplied
arrays. The [log](audit/feasible_sets.log) counts equivalent arrays
separately. For an odd hole the test uses one distance-two chord.

The sixth command reconstructs all eight exceptional zigzags, checks the
five overlaps between samples and tests the three complement parents,
the split at a good face and the six points of $J$. See the
[graph checks](audit/split_examples.log).

The seventh command compares the packing and gap criteria on all 2,723
nonempty row sets of odd cycles of lengths 3 to 11. It checks all
16,245 pairs of a qualifying triple and a superset in the corresponding
105 cores. It also checks the uniqueness of the bad face of $J$ and
the recognition paper’s Theorem 6.3 for all 516 labelled graphs with
partial edge pairings on one to four vertices. See the [log](audit/final_checks.log)
and [test details](replication/README.md#testing-the-gap-criterion-and-the-graph-constructions).

The last command additionally requires nauty 2.9.3. It regenerated all
minimal obstructions among perfect graphs through order nine and K₄-free
perfect graphs through order ten. The [counts](audit/census.log) agree
up to isomorphism with the stored lists. The new search took 145.2 seconds
locally with Python 3.13.3 and NetworkX 3.7. These timings are indicative.
The original nauty version is unknown.

## Historical generators

An archived research environment contained NetworkX 3.7, NumPy 2.5.5,
SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0, python-sat 1.9.dev27 and six
1.17.0. The precise versions used in each early run were not recorded.

For the original programs change to `code/`. Install NumPy, SymPy, SciPy,
NetworkX and python-sat. Put nauty's `geng` and `labelg` on PATH under
the names `nauty-geng` and `nauty-labelg`. The quiet option suppresses
diagnostics and the connectivity option restricts the final level.
Use a scratch data directory in the copied project for regenerated files.

* Through seven vertices use the NetworkX graph atlas. For order eight
  `python3 census8.py` calls `nauty-geng -c -q 8`. The archived inputs
  for order nine include `data/census_8.txt`. Run `python3 cens9_levels.py`
  to generate all lower levels with `nauty-geng -q k` for k from 2 to 8
  and the connected top level with `nauty-geng -c -q 9`. For each i in
  {0,1} run `python3 cens9_run.py i 2` with that digit substituted.
  The two candidate slices together give the [nine-vertex list](data/census9_REPORT.md).
* For K₄-free perfect graphs, `python3 k4f_census.py 10` uses
  `nauty-geng -kPq k` below the last level and adds `-c` at the last
  level. To regenerate from scratch start without the cached
  `k4f_good_*.txt`. The resumable top-level alternative uses those
  caches through nine. Run `python3 k4f_census10.py i 2` for i in {0,1}
  with no existing progress files. It calls `nauty-geng -ckPq 10 i/2`.
  Collect the first fields of records ending in BAD in both progress files.
  Compare with the [K₄-free census](data/k4free_REPORT.md) up to isomorphism.
* For chordal inputs use `python3 chordal_minimal.py n` for orders 6–9.
  One can regenerate the connected chordal inputs of order nine by filtering
  `nauty-geng -c -q 9` with `networkx.is_chordal` after graph6 decoding.
  The supplied file has 11,911 graphs. Run
  `python3 gen_minimal_chordal.py 10 ../data/chordal_conn_9.txt 2`.
  This extends each of the 10,043 TU parents at each nonempty nonmaximal
  clique, tests deletions, and deduplicates with `nauty-labelg -q`.
  The original screening program uses floating-point determinants with
  cutoff 1.5. The checks on the stored witnesses do not by themselves
  certify exhaustiveness of that search.

## Recorded times

These are elapsed times from the original logs. The graph timings cover
the candidate loops, excluding input generation. Neither total CPU time
nor machine specifications were recorded for all runs.

| Stage | Seconds | Logs under data/ |
|---|---:|---|
| Order nine, slices 0 and 1 | 2744 and 2713 | cens9_run_0.log, cens9_run_1.log |
| K₄-free order ten, slices 0 and 1 | 7455 and 7957 | k4f_c10_0.out, k4f_c10_1.out |
| Order-eight doubly ordered matrices | 675.846 | enum8.log |

The original chordal parent log `gen10.log` records counts only. With
Python 3.13 and NetworkX 3.7 the new exact chordal rerun took 19.7 seconds.
The two audit shell scripts took 86.6 and 47.4 seconds in separate local
runs. These are elapsed times, with no expectation of identical performance
on other machines.

## Supplementary experiments from the combined manuscript

These are historical test results. The compact ZIP targets the exact checks
above. The larger exploratory scripts and reports remain here in the repository.

* **Chordal graphs.** The original test covered 2,224 connected chordal graphs
  of clique number at most three through order nine. The exact chordal rerun
  gives 1, 1, 1, 3 and 7 minimal obstructions on 6 through 10 vertices.
  The original [order-nine](data/minimal_nonTU_chordal_9.txt) and
  [order-ten](data/minimal_nonTU_chordal_10.txt) representatives are retained.
* **Projection.** All 87 minimal K₄-free obstructions through order ten have
  a clean odd clique cycle. Among 1,351,767 tested families on at most seven
  coordinates, 32 had only regular facets. Each projected to an odd cycle.
  On the census and 100 random extensions, the tests found a bad cover for
  all 51 dependent bad faces of full support and verified 724 projected
  directions. See the [projection report](data/I_REPORT.md).
* **General obstruction tests.** The [structure tests](data/structure_REPORT.md)
  checked all 13,263 nonempty faces of J, the 125-graph pool, 1,105 nonempty
  perfect atlas graphs and 100 random extensions. The [second check](audit/second/circuits.log)
  found 446 primitive bad directions up to sign across 137 entries, counting
  duplicates. Each passed the shape, basis exchange and parity tests.
  The [minimality tests](data/intrinsic_REPORT.md) compared all vertex
  subsets on the atlas, the first pool and 100 random extensions, as well
  as the sixteen completions and the single contraction.
* **Recognition.** The [incidence and host checks](data/recognition_REPORT.md)
  used a brute-force stable-set oracle and compared 313 hosts with 2,768,759
  nonempty faces, then tested 150 additional random hosts. Both reductions
  were compared with truth tables on 1,770 formula multisets and 100 random
  formulas. The [four-triangle checks](data/k4_hard_REPORT.md) tested both
  SAT encodings on 87 minimal obstructions and 4,717 box-perfect graphs.
  The [support check](audit/second/chains.log) agreed on nine formulas,
  including repeated literals and contradictory clauses. The largest graph
  had 18 vertices. The clause with literals x, ¬x, x gave 918 bad faces
  with just three minimal supports.
