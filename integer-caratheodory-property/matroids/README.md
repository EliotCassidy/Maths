# Two matroids • exact search and a restricted theorem

[Gijswijt–Regts, JCTB 102 (2012), pp. 69–70](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=8) ask in Question 1 about the intersection of **base** polytopes of two **strongly base orderable** (SBO) matroids. Their Theorem 11 settles two gammoids. The distinction matters in both directions below.

The [seven-element proof](seven_elements.md) combines the sparse paving certificates below with the [dimension-five argument](../higher/dimension_five.md) to cover **all strongly base orderable pairs on at most seven elements** in every degree.

## All rank-three pairs

The [general rank-three proof draft](rank_three.md) covers every pair of SBO matroids of rank at most three, in all degrees and with unrelated parallel classes. By duality it covers corank at most three. It builds on the simple case below, and part of it is an [exact finite check](rank_three_finite.txt).

## Eight elements and rank four

The [eight-element theorem](eight_elements.md) covers every SBO pair on at most eight elements in all degrees, by an [exact finite check](eight/results.txt). The [rank-four note](rank_four.md) classifies pairs of critical flats. It does not prove ICP in rank four. The [note on two-element classes](twin_classes.md) proves it when each matroid is a rank-three matroid plus a two-element class, for every ground set. For [disjoint classes of any size](large_classes.md), a smallest failure has at most twelve elements outside the classes.

## Simple rank-three pairs

The [line argument](simple_rank_three.md) covers two simple rank-three SBO matroids on any number of elements, and the same result holds for identical parallel classes. With different parallel classes there are [necessary conditions](simple_rank_three.md#parallel-elements-and-a-restriction-on-a-remaining-failure) for a minimal failure. The [paired-port argument](paired_ports.md) gives a separate bound in the network model. Run `python3 paired_ports.py` to reproduce [the recorded checks](paired_ports.txt).

## Matching networks and the rank-three case

The [matching proof](rank_three_network.md) gives all degrees for one gammoid and one SBO matroid of rank or corank at most three on arbitrarily many elements. The [two-sided reduction](two_networks.md) extends this to some pairs of unbounded rank and corank. The [split example](split_obstruction.md) shows that the lightest original coordinate can fail the integer vertex test even for a pair satisfying ICP. Run `python3 rank_three_check.py` here to reproduce [the local checks](rank_three_check.txt).

## Negative answer without the SBO hypothesis

Let the first matroid be graphic on the six edges of the complete graph on four vertices. The second is a partition matroid with capacity one on each of the three opposite edge pairs. This is the familiar rainbow spanning tree obstruction, also recorded in [Bérczi, Uniform Covering by Common Bases, p. 3](https://users.renyi.hu/~emlektab/emlektab24.pdf#page=5).

Write $P$ for either intersection (base polytopes or independence polytopes). The four stars are common bases, and their average is $\mathbf1/2$. Thus $\mathbf1\in 2P$. An integer decomposition would partition the six edges into two common independent triples, hence two spanning trees. A path on four vertices contains opposite edges, so a common tree must be a star. Its complement is a triangle. This proves impossibility and rules out even IDP. Equivalently, $(2,\mathbf1)$ is indecomposable in the cone over $P$ intersected with the **ambient** integer lattice. This statement does not require the base columns to generate the full lattice as a group.

For a direct failure of SBO, take the complementary paths $A=\{01,12,23\}$ and $B=\{02,03,13\}$. To swap edge 01 for an edge from $B$ while keeping both trees, the partner must cross the cut of $A-01$ and lie on the path from 0 to 1 in $B$. Only 03 qualifies. The same holds for 23. A bijection is impossible.

The degree-two search in [verify.py](verify.py) checks all 15 pairings. It enumerates weights in $\{0,1,2\}^6$ satisfying the scaled inequalities for each pairing and compares with all sums of two feasible degree-one points. For the graphic matroid the only additional constraints beyond the box are triangle sums and total size, by the forest inequalities on vertex subsets. There were 3,072 feasible (pairing, weight) instances for independence, 309 for bases, exactly one hole in each test, as above.

## Positive result for sparse paving pairs

The [all-degree proof for all ranks](extension.md) uses the small cases below.

**Proposition (computer-assisted).** The intersection of the base polytopes of any two rank-four sparse paving matroids on the same eight elements has ICP, for every dilation. No orderability is required for this proposition. It applies in particular to two arbitrarily relabelled copies of the Vámos matroid, which is SBO and is not a gammoid [Bonin–Savitsky, introduction](https://arxiv.org/pdf/1507.05521#page=2). The proof below is a research result of this investigation. No claim of literature priority is intended.

### Setup and reductions

For rank $r$ on $n$ elements write $\mathcal F_i$ for matroid $i$'s family of forbidden $r$-sets, and $\mathcal F$ for the union. In each family two distinct forbidden sets meet in at most $r-2$ elements. This is the sparse paving description. Conversely such a family specifies bases by allowing every other $r$-set, since among two or more candidate one-element exchanges at most one is forbidden. When there is only one possible exchange it gives the target base itself.

The intersection is described by
$$
 0\le x\le 1,\qquad x(E)=r,\qquad x(F)\le r-1\quad(F\in\mathcal F).
$$
Indeed, in each matroid smaller sets are independent and every larger set contains a base, so these are the matroid base inequalities. Edmonds' matroid intersection theorem gives the convex hull of common bases. Dualizing both by $x\mapsto\mathbf1-x$ replaces forbidden sets by complements and preserves ICP. On a face fixing one coordinate to zero retain just forbidden sets avoiding that element. On fixing to one, retain the forbidden sets containing it and remove it from them. Other inequalities follow from the box and total. Both operations preserve the within-family intersection bound in the respective residual rank.

Three observations will be used.

1. **Peeling.** Suppose $w\in kP$ is integral, $v$ is a vertex, and for some integer $0<m<k$ the vector $w-mv$ belongs to $(k-m)H$ where $H$ is a face excluding $v$. An ICP decomposition there extends by $m$ copies of $v$ since $v$ is outside the supporting hyperplane. In particular, if some vertex has slack zero or one in every defining inequality with integer coefficients, take the minimum scaled slack at $w$ among inequalities of slack one at that vertex. For a point strictly satisfying the inequalities this is positive. If the minimum is less than $k$, peeling that amount works. Otherwise the coordinate inequalities force $w=kv$. Points already on a face are handled there directly. The same argument applies recursively if all vertices have the slack property, by restricting the inequalities to faces and ignoring equalities.
2. **Forbidden-set faces.** On $x(F)=r-1$ each vertex omits one element of $F$ and takes one outside. Complementing the $F$ coordinates identifies the face with the edge polytope of a bipartite graph on $F$ and $E\setminus F$, using just the allowed exchanges. Its integer dilates specify integral left and right degrees with a feasible fractional edge weighting. Take such weights and alternately add and subtract along any cycle of positive edges until an edge vanishes. The resulting forest weights are integral by leaf elimination, and the used edge columns are linearly independent by the same argument. The affine map and its inverse preserve the lattice, with the appropriate translation scaled by the dilation.
3. **Small coordinate faces.** In residual rank at most two, all inequalities have slack zero or one on every vertex, so observation 1 applies. The same follows for corank at most two by duality. In rank three on six elements, each family contains at most four forbidden triples, since at each point it contains at most two triples through that point. Among the 20 triples choose one which is neither forbidden nor the complement of a forbidden triple. It meets every forbidden triple in one or two points, giving the slack property. All proper defining faces are covered by the preceding arguments.

### Rank three on seven elements

A triple meeting every forbidden triple and not itself forbidden is again enough by observations 1–3. The exact enumeration below handles all exceptions. Duality then covers rank four on seven elements as well.

[verify.py](verify.py) recursively lists every family of triples with pairwise intersection at most one, in increasing order of indices in the triples list. It generates 5,596 labelled families, with 14 orbits under the full permutation group. The first family may be replaced by an orbit representative since the second still ranges over every labelling. Of the 78,344 resulting pairs, 7,280 have no such triple. Their unions fall into 36 isomorphism classes. For each of these the verifier checks a unimodular triangulation. Here are the certificate details.

* Each line in [heights.txt](heights.txt) lists the allowed triples as bit masks with lifting heights. Bit $i$ represents element $i$ for $0\le i<7$. All omitted triples form the forbidden union. The verifier checks the exceptional unions against full orbits of these lists.
* Drop the seventh coordinate, recovered by the total, and prepend a one. Let $A$ be these homogenized columns. For a candidate simplex with column basis $B$, the code maintains $R=B^{-1}A$. The starting seven columns reduce to identity by integer row operations with unit pivots. Every subsequent pivot is also a unit. Thus every visited simplex is unimodular in this lattice.
* For heights $h$, the verifier checks that $d=h-h_B R$ is zero on the simplex and strictly positive elsewhere. This is a lower supporting plane certificate. To cross the ridge opposite basis position $i$, look at columns with $R_{ij}<0$. If none exist this ridge is on the outside boundary. Otherwise the unique minimizer of $d_j/(-R_{ij})$ supplies the neighboring simplex, as adding that minimum times row $i$ of $R$ to $d$ makes the new column tight and the removed one positive. The verifier checks strictness, the unit pivot and all reached simplices. Full-dimensional cells of a regular subdivision are connected across interior ridges, by a generic segment between interior points. Hence traversal covers the entire polytope.
* The 36 triangulations contain 7,449 full-dimensional simplices altogether. For any integer $(k,w)$ in a cone over one such simplex, the inverse basis gives nonnegative integer coefficients summing to $k$. The support is affinely independent. This certifies all dilations.

The heights were found by trying candidate unimodular simplices at height zero with random positive integer heights elsewhere, discarding a trial on a nonunit pivot or a tie. Verification is deterministic and independent of random generation.

### Rank four on eight elements

Assume no defining inequality is tight at $w/k$, or use the reductions above. Set
$$
 m=\min_{i\in E}\{w_i,k-w_i\}>0,\qquad s_F=3k-w(F).
$$
After dualizing if needed there is an $e$ with $w_e=m$. We will peel $m$ copies of a common base $V$ containing $e$, reaching a coordinate face. The box and total automatically hold for $w-m\chi_V$ at dilation $k-m$. Exactly the following checks remain:
$$
 s_F\ \ge\ m(3-|F\cap V|)\qquad(F\in\mathcal F).
$$

Call $F$ critical if $s_F<2m$. If $k=2m$ none is critical. Otherwise $z=(w-m\mathbf1)/(k-2m)$ lies in the box with total four and $z_e=0$. Criticality is equivalent to $z(F)>3$. Hence a critical set avoids $e$, and two distinct critical sets must meet in three elements because $z(F)+z(G)\le4+|F\cap G|$. There are at most two, one from each family.

* **None.** Choose $V$ among the 35 four-sets through $e$, excluding forbidden sets and their complements. Each family has at most $\binom83/4=14$ members by counting triples, and every forbidden set rules out just one choice through $e$. Thus a choice exists and every forbidden set meets it.
* **One, or two with both slacks at least $m$.** For one critical set $F$, try the four choices consisting of $e$ and a triple of $F$. Among them at most one is forbidden, because none belongs to the family containing $F$, and any two choices meet in three elements. At most two are complements of forbidden sets by the same intersection bound applied to the complements. A remaining choice meets $F$ in three, and any second critical set in at least two. Every noncritical set meets the choice.
* **Two with $s_F<m$ for one of them.** Denote the other by $G$. Set $V=\{e\}\cup(F\cap G)$. It meets both critical sets in three and so cannot be forbidden by either family. Only $H=E\setminus V$ could fail to meet $V$. If forbidden, it satisfies
$$
 w(H)\le (k-m)+(4k-w(F)-m)=2k+s_F-2m,
 \qquad s_H\ge k+2m-s_F>3m
$$
since $H$ uses one point of $F$ and excludes $e$ outside $F$.

These cases give the required inequalities. The residual point has coordinate $e$ zero and $V$ lies outside that face, so peeling completes the proof.

### Reproduce

From the repository root run `python3 integer-caratheodory-property/matroids/verify.py` with assertions enabled (Python 3.10+ and no dependencies). Compare [results.txt](results.txt). The proof for eight elements uses the seven-element certificate, not an extrapolation from small dilations. See the [extension to arbitrary ground-set size](extension.md) for the induction covering all ranks and coranks.
