# Exact replay for the completion audit and overlap theorems

[Referee audit](../../subagents/completion_referee.md) · [Proof report](../../subagents/overlap_REPORT.md) · [Companion](../../../theory/overlap.tex) · [Transcript](results.txt)

**EXACT, finite checks.** From this directory use Python 3.10+ without optimization. Only the standard library is needed. The companion results tested in this directory have separate mathematical proofs. The finite proof in Lemma 11.2 uses the [four-element checker](../shared6/README.md).

```sh
timeout 90 python3 -B criterion.py > /tmp/overlap-replay.txt
timeout 30 python3 -B states.py >> /tmp/overlap-replay.txt
timeout 120 python3 -B lift.py >> /tmp/overlap-replay.txt
timeout 90 python3 -B blocks.py >> /tmp/overlap-replay.txt
timeout 120 python3 -B audit.py >> /tmp/overlap-replay.txt
timeout 5 diff -u results.txt /tmp/overlap-replay.txt
```

Also run the [previous replay and both negative controls](../growth/README.md) as written, starting in that directory.

## Checks and dependencies

- `criterion.py` enumerates all nonempty equicardinal basis families on four elements, testing the induced rank on all pairs of subsets for submodularity. For each of the 493 matroid and independent-set choices against every other one, it compares the hyperplane criterion with direct enumeration of two-base sums dominating the prescriptions. Each failed total is also separated by a residual rank inequality, which rules out even real completion.
- `states.py` uses that matroid generator for the small auxiliary ranks. It verifies reduction to an affine function of degrees and mass plus at most one signed unit edge for all nontrivial state sizes on four and five symbols, including the extra size marker of Theorem 6.1. Offsets below zero are constant and those above the tested range have no further effect. It checks every support of each unsigned complete graph by the gcd of maximal minors after including the mass row. All 587 independent supports have index one. Two disjoint triangles at six symbols have index two. An integral perfect matching at the same target prevents a false counterexample claim.
- `lift.py` enumerates all bases satisfying the two independence conditions directly. On singleton private sets with three shared elements it checks all ordered pairs of four-element matroids at sizes two and three, deduplicating identical nonempty families. Four larger examples allow different completions of one state. `blocks.py` additionally checks varying joint sizes across two and four blocks, with four and six shared elements in total.
- Both lifting tests build actual objective rows on the original columns, including the negative squared-count objective. The lower hull calculation uses the [earlier exact elimination code](../growth/replay.py) and never solves the reduced weight system. The first digit may be signed. Subsequent determinant digits are bounded by the factorial of one plus the rank, times the largest objective entry. The chosen radix exceeds twice this bound. Every maximal subset is tested. For each lower basis the program checks strict slack off that basis and a unit minor of the original homogenized matrix. A unit minor suffices regardless of the choice of independent coordinates.
- `audit.py` independently enumerates every pair of directed rooted forests on the complete four-vertex digraph, with ordered nonempty root sets and binary arc capacities. It compares feasibility and the best unit-mass forest pair under the test order with the cut update in the branching paper. It also checks the Vámos strong ordering directly on all basis pairs. It shares no project code with the earlier branching checks.

## Rebuild manuscripts

Run from this directory with Tectonic and a populated cache or package access.

```sh
timeout 5 mkdir -p /tmp/overlap-review
timeout 90 tectonic --outdir /tmp/overlap-review ../../../theory/overlap.tex
timeout 90 tectonic --outdir /tmp/overlap-review ../../../theory/completion.tex
```
