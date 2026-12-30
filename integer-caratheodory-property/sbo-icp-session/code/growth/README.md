# Exact checks for the completion theorem

[Proof report](../../subagents/growth_REPORT.md) · [Manuscript](../../../theory/completion.tex) · [Expected output](results.txt)

Run from this directory with Python 3.10+ and assertions enabled. Both programs use only the standard library and integer arithmetic.

```sh
timeout 90 python3 -B replay.py > /tmp/growth-results.txt
timeout 30 python3 -B packing.py >> /tmp/growth-results.txt
timeout 5 diff -u results.txt /tmp/growth-results.txt
```

Recheck the standard controls and compare with the stored transcript separately.

```sh
cd ../line
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o /tmp/growth-control
timeout 90 python3 -B replay.py /tmp/growth-control > /tmp/growth-log
timeout 5 diff -u results.txt /tmp/growth-log
```

Build the draft from this directory with a populated Tectonic cache or network access for TeX dependencies.

```sh
timeout 5 mkdir -p /tmp/growth-draft
timeout 90 tectonic --outdir /tmp/growth-draft ../../../theory/completion.tex
```

## What is verified

**EXACT, finite instances.** The checks do not assume the growth algorithm succeeds.

- `replay.py` generates every labelled matroid on four elements by basis exchange. For every quotient pair, it groups ordered pairs of bases by total and tests every dominated prescription with at most one element forced per full-rank layer. It also checks the failure with two forced elements in a five-element uniform matroid.
- For each example it builds the original incidence columns directly. At one column, the best dummy decoration uses the earliest slots. The best forest decoration accepts each encountered arc of the column, since every frontier arc preserves reachability from the enlarged set. The spanning example takes the first two available marks. For later choices the program uses layer totals and recursive deletion and contraction.
- All score rows are binary. For homogenized rank $d$, every determinant testing one additional lifted point has coefficients bounded by $(d+1)!$ by Leibniz expansion. A radix of $2(d+1)!+1$ makes its sign equal to that of the first nonzero coefficient. The lift uses **negative** scores. Every size-$d$ subset is tested by fraction-free elimination with exact divisions. Singular subsets and bases failing a supporting inequality are counted separately. Every supporting basis must have exactly $d$ tight columns and absolute determinant one. In the fixed-degree cases each dropped coordinate is recovered from the label masses by subtracting the other coordinates at its head or block. Hence these are full relative lattice coordinates.
- `packing.py` constructs individual branchings from local independence and internal sparsity alone. The three heads have rank two, with matroid-parallel pairs at two heads. It sums all pairs of columns, separately for all 378 unordered pairs of profiles, including repetitions and impossible profiles. It compares sets of feasible totals with those given by the rank and cut tests on the ternary cube, and all feasible binary capacities with those given by Theorem 8. The comparisons use set equality, discarding impossible totals by whole-head conditions before checking cuts.

| Lifting | Columns | Subsets | Unit lower simplices |
|---|---:|---:|---:|
| Two indegree profiles | 14 | 3,003 | 19 |
| Free indegrees with dummy projection | 22 | 74,613 | 56 |
| Graphic local matroid on six incoming arcs | 16 | 8,008 | 42 |
| Spanning two of three marks | 12 | 924 | 11 |

The graphic example uses the cycle matroid of the complete graph on four vertices **as a local matroid**. The separate opposite-pair intersection still fails IDP. The general theorems have mathematical proofs independent of all numerical examples.
