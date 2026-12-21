# Strongly base orderable pairs on at most eight elements

**Theorem (computer-assisted draft).** If two strongly base orderable (SBO) matroids have a common ground set of size at most eight, their common-base polytope has affine ICP in every degree.

A counterexample to the general question therefore has **at least nine elements**. This is the base case for [rank four](rank_four.md), as the [seven-element theorem](seven_elements.md) was for [rank three](rank_three.md). The proof has been checked internally only.

## Reduction

The seven-element theorem covers smaller ground sets. In rank at most two every facet slack at a base is zero or one, so any base can be removed. Duality exchanges rank and corank. Ranks three and four on eight elements remain, and both are treated here. Rank three is also covered by the [general rank-three draft](rank_three.md), which is not used.

Among the pairs of the given rank on eight elements, suppose one fails. Take one whose polytope $P$ has least dimension and, among those, one with the most connected components in $M_1$ and $M_2$ together. A failing target $w\in kP$ lies in the relative interior of $kP$, since each face of $P$ is again the common-base polytope of an SBO pair.

* No element is in all or in no common bases. Otherwise contract or delete it, which leaves seven elements.
* No two elements are parallel in both matroids or in series in both, by [gluing](simple_rank_three.md#parallel-elements-and-a-restriction-on-a-remaining-failure) and duality.
* No facet flat $F$ of a component of $M_i$ is tight at every common base. Otherwise replace $M_i$ by $M_i|F\oplus M_i/F$, which is SBO, has more components and gives the same $P$.

Here a **facet flat** is a proper nonempty flat $F$ of a component $C$ such that $M|F$ and $(M|C)/F$ are connected. The base polytope is described by $x\ge0$, the totals of the components and $x(F)\le r(F)$ for the facet flats. Put $s_F=r(F)k-w(F)$ and $\mathrm{def}_F(B)=r(F)-|B\cap F|$. All $w_e$ and $s_F$ are positive integers.

**Removal.** Let $B$ be a common base and let $a$ be the least of the numbers $w_e$ with $e\in B$ and $s_F$ with $\mathrm{def}_F(B)=1$. If $s_F\ge a\,\mathrm{def}_F(B)$ for every $F$, then $w-aB\in(k-a)P$ lies on a facet not containing $B$. It has an independent decomposition by minimality, and adding $a$ copies of $B$ keeps independence. Only flats with $\mathrm{def}_F(B)\ge2$ can prevent this. The condition is homogeneous in $(w,k)$. So it is enough to show, for each pair, that **every rational point strictly inside all facets has such a base $B$**. No bound on the degree enters.

## Finite check

1. [`enumerate.cpp`](eight/enumerate.cpp) lists loopless matroids up to isomorphism by single-element extensions, and the SBO ones among them. SBO is closed under deletion, so extending only SBO matroids loses nothing. Without the SBO filter it finds 217 loopless matroids in rank three and 832 in rank four, in agreement with the known totals $325-108$ and $940-108$.
2. [`patterns.py`](eight/patterns.py) scales the smallest of all $w_e$ and $s_F$ to one. For each matroid and each choice of the element or facet flat attaining this minimum, it finds all maximal families of flats with $s_F<2$ or $s_F<3$ that are feasible over the rationals. A base containing the attaining element, or with deficiency one on the attaining flat, can be removed unless its deficiency exceeds $s_F$ on some member of the family.
3. [`pairs.cpp`](eight/pairs.cpp) runs through all labelled pairs up to exchanging the matroids and tests whether each combination of families leaves a common base. This treats the two sides independently, so it can only miss removable bases.
4. [`cover.cpp`](eight/cover.cpp) treats each remaining pair with both matroids together. It takes a feasible point, finds a base removable there and branches on the flats that could prevent its removal elsewhere, until every branch is infeasible. All feasibility tests use exact integer pivoting with overflow checks. Floating-point numbers only choose the next base. The program can also remove two bases at once, which was never needed.

| | Rank three | Rank four |
|---|---:|---:|
| SBO matroids without loops or coloops | 169 | 479 |
| Labelled pairs | 36,580,685 | 815,527,357 |
| Reducible as above | 2,165,193 | 6,529,507 |
| Settled by step 3 | 34,046,615 | 791,234,901 |
| Left for step 4, up to symmetry | 67,047 | 5,850,007 |
| Not covered by step 4 | 0 | 0 |

## Checks

* On a [pair failing integer decomposition](eight/control.txt), $M(K_4)$ with its opposite pairs plus $U_{1,2}$ on both sides, step 4 reports no cover, as it must.
* [`audit.py`](eight/audit.py) decides the removal statement by `z3` for random labelled pairs, without steps 2 to 4. All 14,823 irreducible pairs tested agreed.
* The rank-three column confirms the [rank-three draft](rank_three.md) on eight elements by a method that does not use its case analysis.

Run `PY=<python with z3-solver> eight/run.sh` to reproduce the [recorded output](eight/results.txt). The audit is time-limited and separate. Run `python3 audit.py PATTERNS 4 40` on the output of `patterns.py`.

On seven elements the corresponding statement about one base is false. The [43 exceptional pairs](seven_elements.md#rank-three) include counterexamples, so the check could not have been replaced by a general claim about single bases.
