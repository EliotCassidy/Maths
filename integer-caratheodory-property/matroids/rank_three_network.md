# A gammoid and a strongly base orderable matroid of rank three

**Theorem (proof draft).** Let $G$ be a gammoid and $N$ a strongly base orderable (SBO) matroid of rank at most three on the same ground set. Then $B(G)\cap B(N)$ has affine ICP for every dilation. The same holds for corank at most three by duality. There is no bound on the number of elements. The proof below does not need the finite ICP computations.

The [Gijswijt–Regts theorem for two gammoids](https://arxiv.org/abs/1004.4552) uses a network lift. We keep the network variables throughout the induction. In particular we need to respect *prescribed edge multiplicities* in this network. Knowing ICP just for its projection would leave this step unjustified.

## A stronger statement with prescribed matching edges

Use a finite bipartite multigraph with left side $L$ and right side $D\sqcup E$. All left vertices and all vertices in $D$ are required. The optional right vertices $E$ are called ports. Write $p_i(x)$ for the sum of the edges at port $i$, and $p(x)$ for the vector of these sums. Suppose $|L|-|D|=r=r(N)$, where $N$ is on $E$. Define $Q$ by nonnegativity, degree one at each required vertex, and
$$
 p(x)\in B(N).
$$
We prove ICP for $Q$ when $N$ is SBO and $r\le3$. Its vertices are the matchings covering the required vertices whose covered ports form a base of $N$. Indeed this is matroid intersection on the edges. On one side take one edge at each left vertex. On the other side take the direct sum of one rank-one block at each required right vertex and the parallel extension of $N$ replacing each port by its incident edges. Ports with no edges can be deleted if the system is feasible. The port rank inequalities give precisely the parallel-extension bounds by nonnegativity. The ranks agree, so the common-base theorem applies.

Two observations about the lift will be useful.

1. For a fixed integer vector of port degrees in $kQ$, the edge fiber is integral. Positive edges at a vertex form a forest, since an even cycle permits alternating perturbations. Leaf removal gives integrality from the prescribed margins.
2. For any polytope and linear projection, a vertex of a fiber belongs to a minimal face on whose affine hull projection is injective. Otherwise there is a nonzero kernel direction allowing small moves of both signs. An independent decomposition of the lifted target uses only that face, so projects to an independent decomposition. Here and below the same argument applies after dividing by the degree.

To realize $B(G)$ by matchings, take a directed linkage presentation with ground set $E$ and exactly $r$ sinks. One may append $r$ new terminal vertices reachable from every old terminal, since the rank is $r$. Use one required left vertex for each digraph vertex, and a required right copy of each nonsink. Its neighbors are its own left copy and the left copies of its out-neighbors. Each port is adjacent to its own left copy. A linkage from a base to the sinks gives a matching by using the paths and matching unused vertices to themselves. Conversely, after ignoring loops and extraneous cycles, the matching gives disjoint paths from the covered ports to the sinks. This realizes all and only the bases. Empty intersections and unequal ranks are vacuous.

Thus the port projection of $Q$ is the common-base polytope. The two observations give the stated theorem from the stronger one. For the dual assertion complement all coordinates and use closure of gammoids and SBO matroids under duality.

## Reductions on the port matroid

Assume a failure of the stronger statement, first minimizing the number of ports and then the degree $k$. The graph is arbitrary. A system with just one matching is immediate, including the empty matching. Write $w\in kQ$ for the integral edge target and $b=p(w)$. We have $k>1$.

* In ranks at most two, the only port inequalities needed apart from nonnegativity, loop equalities and the total are parallel class bounds. These and edge nonnegativity have slack zero or one at every matching. For a vertex in the minimal face of the normalized target, remove the minimum scaled slack among inequalities of vertex slack one. The amount is positive and integral and at most $k$ by a used edge. Equality finishes the decomposition. Otherwise the residual is on a face excluding the vertex, so lower-degree ICP extends independently.
* A port of weight zero can be deleted with its incident edges. A port of weight $k$ can be made required, contracting it in $N$. In each case we work on the corresponding face and the rank adjusts as required. Deletion preserving rank and contraction of a nonloop preserve SBO by restricting the exchange bijections to bases avoiding or containing the element. In the contraction case a common element must match itself.
* Parallel ports can be identified, keeping all edges separately labelled. The resulting matchings in edge coordinates are exactly the same, since at most one port of a parallel class is used. Keep a single representative in $N$.

We may therefore suppose that $N$ is simple of rank three and $0<b_i<k$ for every port. Write **line** for a rank-two flat and **long line** for one of size at least three. Apart from the box and total, the only needed port inequalities are $p(x)(H)\le2$ on the long lines.

### Removing a point on at most one long line

Suppose $i$ is such a point. It is not a coloop by $b_i<k$. Put $N'=N\setminus i$. Let $S$ be the other points on its long line if there is one, and all other points otherwise. A pair $J$ together with $i$ is a base if and only if $J$ can be completed in $N'$ by some $j\in S$. In the line case this follows because the closure of $J$ contains all of $S$ exactly when it is that line. In the other case use simplicity and rank three of $N'$.

Make **all** old ports required. Add one new left vertex per old port, adjacent to that old port. Create fresh ports indexed by $E-\{i\}$. The new left vertex of each $j\ne i$ can also use its fresh port. The one of $i$ can also use any fresh port in $S$. Use $N'$ on the fresh ports. A new left vertex must go to a fresh port precisely when the old matching covered its old port. By the pair-completion rule, projection onto old edges recovers exactly $Q$.

The fiber at the prescribed old edges has an integral vertex. The new edges to old ports are fixed at $k-b_j$, and the new private edges to fresh ports at $b_j$ for $j\ne i$. Only the allocations from the left copy of $i$ remain. In fresh port degrees this is $kB(N')$ with integer lower bounds $b_j$ and equality outside $S$. This box slice is integral. For clarity, at any vertex take a maximal chain of tight rank sets including the empty and full sets. Every tight set is a union of consecutive-difference blocks, by closure under union and intersection and maximality of the chain. On each block at most one coordinate can be off its active box bounds, since two such coordinates admit a small transfer of either sign. Integer block totals give integrality. The allocations are recovered by subtraction.

Apply induction with fewer ports to the lifted target at a fiber vertex and project by observation 2. Hence every point of our minimal failure lies on at least two long lines.

### A forbidden incidence pattern

Four lines with six distinct pairwise intersections are impossible. On these six points the four line triples are exactly the incident-edge triples of $K_4$ when the lines are the graph vertices. Any further collinear triple would need three pairwise disjoint graph edges, which do not exist. This restriction is not SBO. For instance the complementary paths $12,23,34$ and $13,14,24$ are bases, and both $12$ and $34$ have only $14$ as a symmetric exchange partner. This contradicts the required bijection.

In particular $n=|E|\ge7$. If a long line has $h$ points, each must be on another long line using at least two points outside it. Distinct points require distinct outside pairs. Thus $h\le\binom{n-h}{2}$. For $n\le6$ this forces $n=6$ and all long lines to be triples. Each point then occurs exactly twice, since triples through it use disjoint pairs of other points. The resulting four triples have the forbidden incidence pattern.

## Splitting at the smallest varying bit

Consider the bits given by individual edges and port degrees, and also their complements. At the scaled target let $m$ be the smallest strictly positive count of a nonconstant bit (one with count strictly between zero and $k$), including both orientations. Fix a bit $f$ of count $m$. Let $T$ be the matchings in $Q$ respecting every bit fixed at the normalized target and satisfying $f=1$. They exist by taking a convex representation of $w/k$.

We have $k\ge3m$. Otherwise, in the graph of edges with counts strictly between zero and $k$, each participating required vertex has degree two. Each port has degree one since its unused count is at least $m$. The path components pair up the ports. Such a path has even length, since ports are all on one side, and its successive edge counts alternate between a value and its complement in $k$. Each pair of ports therefore has total $k$. This gives $n=6$ by the port total $3k$, a contradiction.

For a long line $H$ put $s_H=2k-b(H)$ and call it critical when $s_H<2m$. Removing $m$ matchings of $T$, with repetitions, always respects the residual edge and port boxes at degree $k-m$ by minimality of $m$ and the fixed bits. Required degrees and the port total hold automatically. The only remaining conditions are to use at least
$$
 d_H=2m-s_H
$$
port incidences on each critical line, counted across the removed matchings.

The mass on $T$ in a scaled convex representation of $w$ is $m$, and the complementary mass already satisfies the residual constraints. Hence these demands are fractionally feasible on $T$. With at most one critical line, take $m$ copies of a matching maximizing its count there (any matching if there is none). The residual has $f=0$, so induction in degree and the bit $f$ give affine independence.

## Several critical lines

Consider any two distinct critical lines $A,B$. Write $O=E\setminus(A\cup B)$. Then
$$
 s_A+s_B=k+b(O)-b(A\cap B)<4m.
$$
If the lines are disjoint, $k\ge3m$ implies $O$ is empty. But then no third long line is possible, since it meets each of them at most once. This contradicts the reduction on points.

So $A\cap B=\{p\}$, and $b_p\le k-m$ gives $|O|\le2$. Each point $x\in O$ is on at most one line containing a point from each of $A-p$ and $B-p$. Indeed two such lines through $x$ would give six distinct intersections together with $A,B$. If $|O|\le1$, there is at most one further long line and it cannot cover every point of $A-p$. This too contradicts the reduction. Consequently
$$
 |O|=2,\qquad s_A+s_B\ge3m,\qquad
 0<d_A,d_B<m,\qquad d_A+d_B\le m .
$$
These conclusions hold for every pair of critical lines. A base of three ports can therefore miss at most one critical line.

If any member of $T$ meets every critical line, take $m$ copies of it and finish as before. Otherwise label each matching by the unique critical line it misses. At least two labels occur, since the positive demands are fractionally feasible.

**Claim.** There are matchings $U,V$ of different labels $A,B$ such that $V$ meets $A$ exactly once, after possibly interchanging their roles.

Take any pair of different labels and identify each matching with its covered port set when discussing incidences. If neither cross count is one, they are both two. Thus
$$
 U=\{b_1,b_2,x\},\qquad V=\{a_1,a_2,y\},
 \qquad b_i\in B-p,\quad a_i\in A-p,\quad x,y\in O.
$$
The symmetric difference of the two matchings consists of alternating cycles and alternating paths between ports in their differences. All such paths have even length. They pair $U-V$ with $V-U$, and flipping a path in $U$ retains a matching of the required graph with the prescribed bit values. Indeed fixed edge bits cannot change and no common port changes status. We must still check independence in $N$.

If $x$ is paired with an $a_i$, flip that path. The result uses both $b$'s and a point off their line, hence is a base. Otherwise $b_1,b_2$ are paired with $a_1,a_2$ in some order, including when $x=y$. The two individual flips give triples containing $x$, one $b$ and one $a$. They cannot both be collinear. Their lines would either be distinct, contradicting the preceding bound at $x$, or coincide, putting $x$ on $B$. A valid flip therefore gives a member of $T$ meeting $A$ exactly once. It has a different label from $U$, proving the claim.

Use $d_A$ copies of $V$ and $m-d_A$ copies of $U$. The demand on $A$ holds with equality. The demand on $B$ holds since $m-d_A\ge d_B$, and each other critical line is met by both. Subtract these matchings. The residual is integral, of degree $k-m$, has $f=0$ and is tight on $A$. Apply induction. In an affine dependence, evaluation at $f$ shows the coefficients of $U,V$ sum to zero. Evaluation of the slack on $A$ then kills them both, since they have slacks two and one while all residual summands have slack zero. This proves the theorem.

## Scope and checks

The proof uses the matching paths on one side and the special geometry of lines in rank three on the other. The path argument does not assert a simultaneous strong exchange bijection for two arbitrary matroids. In higher ranks a matching can miss several critical flats, so the single-label argument needs a replacement.

See also the [two-sided reduction](two_networks.md) for a consequence with unbounded rank and corank.

The companion [exact checks](rank_three_check.py) verify the incidence and exchange steps on their small local configurations, and a [split obstruction](split_obstruction.md) explains why simply choosing an arbitrary light original coordinate is insufficient. Run `python3 rank_three_check.py` from this directory and compare [the output](rank_three_check.txt). The proof above is independent of these checks.
