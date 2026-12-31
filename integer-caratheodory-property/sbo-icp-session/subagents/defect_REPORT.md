# Recovering both face lattices from exchanges at a fixed integer demand

**PROVED, Theorem 1.** Take any two strongly base orderable matroids, any degree and any integral common demand. On either side, draw the edges of strong orderings between common bases that occur together in some decomposition of that **same** demand. Their integer differences generate exactly the direction lattice of that partner's minimal face. Every cut across that face can thus be witnessed by a single reversible exchange creating opposite defects in two rows. All remaining rows are common bases. There are no assumptions on rank, overlap, connectivity or representation.

**PROVED, Corollaries 2–3.** Two forests of these exchanges give integral coordinates for the common face. The components after removing several bases give a signed recovery test. In a least-degree counterexample to affine ICP, deleting any feasible number of copies of one base must preserve both component partitions, even at maximum multiplicity.

**PROVED, §4.** In every degree $k\ge2$ there are six-element SBO examples in which no single decomposition witnesses the first lattice, and others in which even the union of attainable common bases spans only a line in a three-dimensional face. These are obstructions to stronger exchange assertions. Both targets have affine ICP.

**EXACT.** [Replay and inputs](../code/defect/README.md) · [Output](../code/defect/results.txt). The proof is independent of computation.

**OPEN.** Gijswijt–Regts Question 1. The two lattices are recovered separately. Converting their intersection into a single nonnegative integral representation with independent support remains open.

## 1. An exchange graph at a specified demand

Write $P_i=B(M_i)$ for two SBO matroids on $E$, $Q=P_1\cap P_2$, $k\ge1$ and $w\in kQ$ integral. Identify bases with their incidence vectors. A strong ordering of bases $A,B$ matches $A\setminus B$ bijectively to $B\setminus A$ so that switching any subset of matched pairs leaves both rows bases. Shared elements stay fixed.

Put $p=w/k$. Write $F_i$ for the minimal face of $P_i$ at $p$ and $\Lambda_i=\operatorname{lin}(F_i-F_i)\cap\mathbb Z^E$. Two common bases are **co-occurring** if some list of $k$ common bases summing to $w$ contains them in different positions. Let $G_i(w,k)$ have vertex set $E$ and all unordered edges $ab$ used in **any** strong ordering in $M_i$ of a co-occurring pair. Keep isolated vertices.

**Theorem 1.** For $i=1,2$,

$$
\Lambda_i
=\sum_{ab\in G_i(w,k)}\mathbb Z(e_a-e_b)
=\{z\in\mathbb Z^E:z(C)=0\text{ for every component }C\text{ of }G_i(w,k)\}.
$$

In fact a subset $U$ is crossed by such an edge if and only if $x(U)$ varies on $F_i$.

The point of imposing co-occurrence is that witnesses for the two rows must have the prescribed integral remainder in degree $k-2$. Merely asking that the two bases belong to the common face would discard this constraint.

### Single-matroid preparation

For a matroid base polytope $P$ and integral $w\in kP$, $k\ge2$, consider
$$
D=P\cap(w-(k-1)P).
$$
It is integral. Here are details. In either system of base inequalities, rank sets tight at a point are closed under union and intersection by submodularity. Use all subset inequalities, including those implying nonnegativity by the total equation. For each system take a maximal chain from the empty set to $E$. Each tight set is a union of blocks obtained by differencing consecutive chain members. Indeed a tight set splitting a block would give an intermediate tight set by intersection with the upper chain member and union with the lower. The active equations are therefore spanned by the two lists of block sums, with integer right sides by subtraction. After negating one list the coefficient matrix is a bipartite incidence matrix, hence totally unimodular. At a vertex the equations have full column rank. This proves integrality. Extracting a vertex and repeating gives a decomposition into $k$ bases.

If $x(U)$ varies on the minimal face at $p$, then it varies on $D$. Take a small displacement $d$ in the face directions with $d(U)\ne0$. Both $p+d$ and $p-d/(k-1)$ are in the face, so $p+d\in D$. Some integral vertex of $D$ has count different from $p(U)$. Decomposing its remainder gives a list of $k$ bases with nonconstant counts on $U$.

### Balancing while retaining a witness

Use the paired formulation of [Theorem 15](nodecube_REPORT.md). On two copies take $N=M_1\oplus M_2^*$ and slots $\{a,a'\}$ for $a\in E$. A row is a basis of $N$, of size $|E|$. A transversal row selects one element per slot and is precisely $(A,E\setminus A)$ for a common base $A$. Take $k$ rows with aggregate $(w,k\mathbf1-w)$ by independent decompositions on the two sides. Strong orderings can be taken separately on the summands, with the second ordering reversed on complementation. This follows directly by switching subsets and then complementing.

Let $d_R(a)$ be the number of tokens of row $R$ in slot $a$ minus one. Its values are $-1,0,1$. Each row sum and each slot sum is zero. Minimize
$$
\Phi=\sum_{R,a}|d_R(a)|.
$$
The following switch will be used twice. If rows $R,S$ have opposite defects at slot $a$, take a strong ordering between them. Direct each matched pair from the slot of its $R$ token to the slot of its $S$ token. Divergence is $d_R-d_S$. Decompose the arcs into directed cycles and unit paths from positive to negative divergence, for instance by pairing incoming and outgoing arcs locally. Switching a path reduces the difference by two at its source and increases it by two at its sink. At an endpoint of absolute difference one this interchanges the counts. At absolute difference two it replaces $+1,-1$ by two zeros. Internal counts stay unchanged. A path ending or starting at the specified slot therefore strictly decreases $\Phi$.

Without any further condition a minimum has $\Phi=0$, since every nonzero slot has both signs. This recovers common decomposition. For the cut assertion assume $x(U)$ varies on $F_i$. The case $k=1$ is vacuous. By the preparation we can start with **nonconstant** row counts on the copy of $U$ in summand $i$, complementing for $i=2$. Minimize $\Phi$ subject to this nonconstancy.

If the minimum is zero, two rows with different counts have a strong ordering crossing the cut in that summand. Otherwise choose opposite defects in rows $R,S$ and the path above. After this switch all counts on the specified copy of $U$ must be equal, by minimality. Thus before switching, every other row was at the mean, and both $R,S$ were off the mean since the total is fixed. Applying the same argument to **any** pair with opposite defects shows that it must be this very pair of exceptional rows. Every defect has an opposite. Consequently all other rows are transversal and $d_S=-d_R$.

In the same strong ordering on $R,S$ there is an edge across the specified cut since their counts differ. We can repair both rows without losing that edge. Every nonzero divergence has magnitude two. The path endpoints form a bipartite multigraph of degree two on the positive and negative slots. Take alternate edges on each even cycle, allowing a double edge. Switch all the corresponding paths. Every defective slot now has count one in both rows. The original matching remains a strong ordering on the repaired pair, with switched edges reversed, because a further subset switch is the symmetric difference of two subsets of the original matching. This proves the required crossing in a common decomposition.

Conversely, an edge across $U$ between co-occurring rows can be switched on side $i$ alone. The resulting list of bases on that side still averages to $p$, so every entry before and after the switch belongs to $F_i$. The corresponding unit difference lies in $\Lambda_i$ and changes the count on $U$. In the paired picture the switch creates one empty and one doubled slot in each of two rows with opposite signs.

Thus every component sum is constant on $F_i$, and each edge difference belongs to $\Lambda_i$. Edge differences along a spanning tree generate every integer vector of sum zero on its component by leaf elimination. This proves Theorem 1. $\square$

## 2. Where the common directions live

**Corollary 2.** Choose any spanning forest of each $G_i(w,k)$. The integer circulation lattice on the union of the two forests, with colors retained and arbitrary edge orientations, maps isomorphically to the direction lattice of the minimal common face $F$ at $p$. Send a circulation to its divergence on the first forest alone.

Indeed the direction space of $F$ is the intersection of the two face direction spaces, by the active inequalities. The two colored divergences sum to zero. Conversely for any $z\in\Lambda_1\cap\Lambda_2$, route $z$ on the first forest and $-z$ on the second. Theorem 1 and leaf elimination give unique integral flows. In particular fundamental cycles yield a lattice basis, even when parallel edges of different colors occur. The dimension is
$$
|E|-c(G_1)-c(G_2)+c(G_1\cup G_2)
$$
where $c$ counts components including isolates.

This differs from switching a cycle made from two orderings on **the same pair** of rows. In that case the union of the two matchings on the symmetric difference consists of alternating cycles. Switching any of these simultaneously on both sides gives actual common bases with the same aggregate. In the forest construction different edges may require different decompositions. A signed circulation records a direction without providing simultaneous switches.

## 3. A test for removing several bases

For distinct common bases $A_1,\ldots,A_s$ and positive integral multiplicities $t_j$ let
$$
m=k-\sum_j t_j>0,\qquad y=w-\sum_j t_j A_j\in mQ.
$$
For each component $C$ of either $G_i(y,m)$ put $b_C=y(C)/m$. These numbers are integers since each residual row has that count by Theorem 1. Form the matrix
$$
H_{Cj}=A_j(C)-b_C .
$$

**Corollary 3.** If $H$ has column rank $s$ and $(m,y)$ has an affinely independent integral decomposition, then so does $(k,w)$. The rank test is equivalent to independence of the removed homogenized columns modulo the span of the entire homogenized residual face.

Indeed $(q,z)\mapsto(z(C)-qb_C)_C$ has kernel precisely that span, by Theorem 1 applied at the residual and intersection of active equations. This can also be seen by subtracting $q(1,y/m)$. Applying the map to a signed dependence kills all residual terms and forces the other coefficients to vanish. The residual independence finishes the proof. The same argument gives integral recovery for signed integral data if the residual support is saturated and $H$ has an integral left inverse, a stronger hypothesis than full rank.

In particular, suppose $(k,w)$ fails affine ICP in least possible degree for this pair. Remove any feasible positive number of copies of one base $A$. Degree zero cannot remain since the original point would then use only $A$. By minimality, $H$ must be zero. Thus $A$ belongs to the affine hull of each residual partner face and hence to each face, as it is feasible. Each residual face contains $p$, and conversely each original face contains the residual mean by convexity and the face property. So both minimal faces are unchanged. By Theorem 1 the component partitions of **both** exchange graphs are unchanged. This holds even when the remaining demand permits no further copy of $A$.

More generally, any proposed simultaneous removal in a least-degree failure must give deficient column rank. A simple sufficient condition for success is a sequence of component rows, each distinguishing just one of the still unaccounted-for bases from the residual count. This gives a triangular minor. The existence of such a sequence is not asserted.

## 4. Two limits of the method

Use $123$ for the triple $\{1,2,3\}$. In each example $M$ has all triples of six elements except three forbidden triples meeting pairwise in exactly one element. These are SBO matroids. To see it, for two allowed triples at distance two (two elements leaving), the two possible matchings cannot both fail. A forbidden intermediate triple for one and a forbidden intermediate triple for the other would share two elements. At distance three the rows are complementary. A forbidden triple or its complement is reached by switching one edge, up to reversing all switches. Each forbidden triple thus bars one edge of the complete three-by-three bipartite graph. A perfect matching remains unless the three barred edges isolate a vertex, by Hall's criterion. In that event two forbidden triples arise by a single switch from the same row at edges sharing an endpoint, again forcing two shared elements. Distance one is immediate. The strong orderings also imply base exchange. The second partner in each example takes one element per pair and has the within-pair ordering.

### No one decomposition need recover the lattice

Forbid $126,135,234$ and use pairs $13,25,46$. The common bases are
$$
A=124,\quad B=356,\quad C=145,\quad D=236,\quad 156,\quad 345.
$$
For each $k\ge2$ take $w=(k-1)A+B$. The only decompositions up to order are
$$
(k-1)A+B,\qquad (k-2)A+C+D.
$$
Indeed $k-1$ rows contain element 2 and hence are $A$ or $D$. The counts at 1 and 4 agree, so the remaining row is $B$ or $C$. The count at 1 determines the rest.

Here is the complete list of possible matching edges in $M$ for the relevant pairs. The barred edges in the complementary cases are obtained by testing the three excluded triples as above.

| Pair | Barred edges on the difference | Edges in strong orderings |
|---|---|---|
| $A,B$ | $46,16,13$ | $15,26,34$ |
| $C,D$ | $13,34,46$ | $16,24,35$ |
| $A,C$ | none | $25$ |
| $A,D$ | $13,46$ | $16,34$ |

The first decomposition gives three disjoint edges. In the second, $16$ stays a separate component even if $A$ occurs. The union of the two complementary matchings is a six-cycle. Theorem 1 gives the full sum-zero lattice for $M$. The partition side has three components, so the common face has dimension three. Both displayed supports are affinely independent since three distinct binary points cannot be collinear.

### Even all attainable common columns may miss directions

Use three slots with two symbols, 0 and 1, in each. Forbid the three triples given by the transversals $000,011,101$. The common bases in slot coordinates are
$$
001,\quad110,\quad010,\quad100,\quad111 .
$$
For $k\ge2$ the target $(k-1)(001)+(110)$ has a unique decomposition. If $111$ occurs, the other rows must be $001$, giving too many ones in the last slot. Without $111$, using $010$ and $100$ instead of $110$ gives too few. Yet
$$
2(110)+(001)=(010)+(100)+(111)
$$
allows a small **real** substitution giving all five vertices positive weight. They affinely span three dimensions, so the target lies in the relative interior. Its attainable common columns span just one affine dimension. Taking direct sums of $h$ copies at the same degree gives face dimension $3h$ and attainable affine dimension $h$, since the exceptional row can be placed independently in every factor. Aligning the exceptional rows gives an independent two-column decomposition.

## 5. Sources and controls

The inspiration for using one empty slot and one doubled slot was the [GitHub preprint on approximate counting, §§1–2](https://github.com/openai/math/blob/main/preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/main.pdf). The paired reduction already appears in [our earlier report](nodecube_REPORT.md). The argument here preserves an exact demand and an inequality of counts while balancing two rows. It uses no mixing or counting estimate. See also the [literature notes](../../LITERATURE.md).

For $M(K_4)$ against opposite pairs the first partner lacks the strong ordering required for the path switch. In degree two the all-ones vector has no common decomposition, so the empty witness graph cannot recover the nontrivial face directions. C10P has IDP but lacks the two matroid systems used here. Its primitive facet with coefficient of absolute value two violates the [matroid chart condition](alln_REPORT.md). The replay checks both controls. Neither an unrecoverable choice of rows nor the absence of a particular direction in attainable common columns disproves ICP.
