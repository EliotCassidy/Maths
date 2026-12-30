# Regular unimodular triangulations by completing a prescribed distribution

**PROVED, research draft.** [Standalone manuscript](../../theory/completion.tex) • [Exact replay](../code/growth/README.md) • [Literature](../../LITERATURE.md). Numbers below refer to the manuscript. This work extends the [fixed-order proof for rooted forests](../../theory/triangulation.md).

- **Theorems 1, 2 and 8.** Matroid-restricted $b$-branchings have a regular unimodular triangulation in the full relative lattice. This holds both with unrestricted indegrees and for the Cayley polytope of any list of prescribed indegree profiles. There are exact criteria for prescribing total incidence or imposing upper capacities, including disjoint packing. Integral data admit integral minimum-cost packings with linearly independent labelled support for costs on aggregate use.
- **Lemma 5 and Theorem 6.** A completion theorem preserves an entire distribution of witnesses. It transfers fixed linear objectives on capacitated witnesses to a regular unimodular triangulation of the completed family.
- **Theorem 9.** Let $M=\bigoplus_v M_v$ have rank $k$, and let $H$ have rank at most $k$ and rank at most one on each summand's ground set. The common bases of $M$ and the rank-$k$ elongation of $H$ admit such a triangulation whenever nonempty. The factors may be arbitrary matroids. This includes SBO pairs of unbounded rank with non-gammoid partners on both sides.
- **EXACT.** All 128 maximal lower cells from four small liftings are simplices of normalized volume one. The two packing criteria agree with direct enumeration for all pairs of profiles on a nine-arc instance. A two-element requirement within a single block already breaks arbitrary distribution preservation in a uniform matroid.
- **OPEN.** General SBO pairs, including the unrestricted single-node problem. The special form of $H$ and the direct sum in Theorem 9 are substantive. The branching theorem by itself does not put general SBO pairs in that form. No claim of priority or external review.

## The common proof

Use a finite list of labelled columns $(\mathbf e_i,\chi^F)$, or columns $(1,\chi^F)$ for an unlabelled family. The cone uses nonnegative real weights. A regular unimodular triangulation implies a weak unimodular cover and affine ICP in every degree. Indeed, divide a lattice target by its degree and choose a containing simplex. The homogenized simplex columns are independent and form a lattice basis in their span. The coefficients of the original target are therefore integers. Only vertices on the minimal face of the normalized point can occur positively.

### Fixed objectives (Lemmas 3 and 4)

Suppose a fixed list of linear objectives, maximized lexicographically on the representation weights, selects a unique solution at each feasible real total, integral at every integral total. The fibers are compact because mass is fixed. For each realized support take one representative optimum. This is a vertex by successive face restriction. Weight the objectives by successive powers of a positive $\epsilon$. For all sufficiently small $\epsilon$ the optimum beats every other vertex in each of the finitely many representative fibers. If it failed to win uniquely elsewhere, the direction from the lexicographic optimum there to a competitor doing at least as well is in the kernel and nonnegative outside the support. A small positive multiple is feasible at the representative, a contradiction.

Use the negative weighted objective as heights. On a lower face all nonnegative combinations are optimal for their own totals. Uniqueness implies independence by perturbing a strictly positive combination. Any integral vector in the span becomes a vector in the cone after adding a sufficiently large integer multiple of the sum of those columns. Its coefficients are integral by optimality and remain so after subtraction. Thus all lower cells are unimodular simplices in the relative lattice. If multiple decorations have the same underlying column, keep a best decoration per column. Replacing a worse one improves the objective, and ties can be resolved once and for all. This retains the unique integral selection.

For arbitrary matroids $N_j$ on the same ground set, with prescribed masses $m_j$, use bases in each layer. The sum of their incidence vectors with multiplicity may be prescribed or just bounded above. First maximize lexicographically every layer total coordinate $x_{je}$. Their feasible region consists of $x_j\in m_j B(N_j)$ and the aggregate constraints. Here $B$ denotes the base polytope. The usual rank inequalities with nonnegativity and total equality describe each layer, since a greedy base attains every sorted prefix bound for any linear objective.

The selected vertex is integral for integral data. Tight sets in a layer are closed under union and intersection by submodularity. A maximal chain spans all tight rows, since a tight set splitting a chain difference yields an intermediate tight set by intersection and union. Difference consecutive chain rows, giving disjoint rows within each layer, and negate the aggregate rows. Apart from coordinate rows for zeros there is at most one $+1$ and one $-1$ per column. Every square minor is $0,\pm1$ by expanding along unit rows or columns of at most one nonzero entry, or using zero column sums. The transformed tight system has full column rank and integral right side.

With layer totals fixed it suffices to treat a single matroid with prescribed incidence. Induct on ground size, starting from the unique empty base. Split bases by membership of one element, fixing both masses by total mass and that coordinate. The layers on the remaining elements are deletion and contraction, using only existing layers. Use the preceding layer-total selection with equality, then induction on each layer. All objectives are fixed rows pulled back to the original columns.

### Completion (Lemma 5 and Theorem 6)

Partition $E$ into blocks $E_v$. At label $i$, take local bases of $L_{iv}$, a quotient of $M_v$, so that closure in $L_{iv}$ contains closure in $M_v$. Require the union to contain a designated witness $T$ from a given family for that label. Each $T$ uses at most one element per block and only uses blocks with $L_{iv}=M_v$. Remove witnesses using local loops.

At label masses $q_i$ and total incidence $w$, both nonnegative, assume

$$
w(S)\le \sum_i q_i r_{L_{iv}}(S)\quad(S\subseteq E_v),
\qquad \text{equality on } E_v.
$$

Take **any** witness distribution of masses $m_{iT}$ summing to $q_i$ per label, with $f=\sum m_{iT}\chi^T\le w$. In layer $(i,T)$ use as residual matroid the direct sum $N_{iT}$ of the local matroids, contracting a designated element where present and restoring it as a loop. Write $N_{iTv}$ for a summand. For $S\subseteq E_v$ put $C=\operatorname{cl}_{M_v}(S)$. The local quotient gives the same rank on $S,C$. The contraction rank formula gives

$$
r_{N_{iTv}}(S)=r_{L_{iv}}(S)-|T\cap C|.
$$

Consequently $y=w-f\ge0$ satisfies

$$
y(S)\le y(C)\le\sum_i q_i r_{L_{iv}}(S)-f(C)
=\sum_{i,T}m_{iT}r_{N_{iTv}}(S).
$$

Equality holds on whole blocks. Summation gives all rank bounds for the Minkowski sum $\sum_{i,T}m_{iT}B(N_{iT})$, including total equality. These suffice since greedy bases in all layers simultaneously attain the summed prefix bounds of every objective. This proves completion. The previous section gives integral completion for integral $m,w$.

If the capacitated witness distributions admit fixed objectives selecting a unique optimum, integral on integral data, optimize these first. Every such distribution is completable. Then use the layer objectives on the residual bases with masses $m$ and target $y$. Pull all rows back to columns decorated by $T$. Forget the decorations by the fixed-objective argument. This proves the transfer.

## Branchings

Let $E_v$ be the incoming arcs of a finite loopless directed multigraph. Give $v$ a positive integer bound $b_v$ and a matroid $M_v$ of rank at most $b_v$ on $E_v$. Require independence at each head and $|F\cap E[X]|\le b(X)-1$ for every nonempty vertex set $X$, where $E[X]$ denotes internal arcs. For prescribed indegree profile $d_i\le b$, write $R_i=\{v:d_i(v)<b_v\}$. The inequality is automatic if $X$ meets $R_i$. Otherwise it requires an entering arc. Hence $F$ must contain a spanning forest rooted at $R_i$ by first arrivals, and conversely this suffices together with the local requirements.

### Capacitated forests (Lemma 7)

For nonnegative $q,w$ a distribution of these forests at masses $q$ using at most $w$ exists precisely if

$$
w(\delta^-(X))\ge p(X)=\sum_{i:R_i\cap X=\varnothing}q_i
\quad(\varnothing\ne X\subseteq V).
$$

Necessity follows by entering each root-free set and excludes any positive mass with empty roots. Start classes with masses $q_i$, reached sets $R_i$ and residual capacities $y=w$. Recalculate $p$ with the current reached sets and masses. Keep slacks $s(X)=y(\delta^-(X))-p(X)$ nonnegative.

For a class of mass $m>0$ with reached set $U$, test an arc $a$ from $U$ to a vertex $v$ outside it. Send to yes the minimum of $m$, $y_a$, and all slacks of sets meeting $U$ entered by $a$. Enlarge $U$ by $v$ on yes, subtract that mass from $y_a$, and send the remainder unchanged to no. Only the listed slacks decrease, by the yes mass. For entered sets missing $U$ the demand decreases too. Zero capacities and tight sets persist.

Entering capacity is submodular. Each indicator of missing a reached set is supermodular on intersecting sets, strictly if both meet the reached set but the intersection misses it. Thus intersecting tight sets have tight intersection and every positive class meeting both meets their intersection. For $U\ne V$, choose an inclusion-minimal tight $X$ meeting $U$ with $Z=X\setminus U$ nonempty, possible since $V$ is tight. Then

$$
y(\delta^-(Z))\ge p(Z)\ge p(X)+m=y(\delta^-(X))+m.
$$

Some positive arc from $X\cap U$ enters $Z$. Any tight set entered by it and meeting $U$ contradicts minimality by intersection with $X$. This test has positive yes mass.

Build a fixed decision tree per label, testing the first previously untested arc from the reached set to its complement in a fixed order. Process nodes parent first. Every actual forest follows membership tests to a successful leaf, since removing a yes arc leaves a forest rooted at the enlarged set. Prior yes arcs are ineligible later. After a positive no decision the arc has zero capacity or enters a tight set meeting the reached set. Hence no descendant could use it positively as a forest arc. The positive test just proved must be untested. Thus no positive class gets stuck. The terminal yes arcs reconstruct the forest and respect all decisions.

Maximize the yes masses in node order. Competitors tying earlier rows have the same current masses and residual capacities after removing the earlier yes arcs. Each yes vote uses one unit of the tested arc and one unit beyond demand in every listed cut, per unit mass. Thus the chosen minimum is an upper bound and the execution attains it. The rows fix the leaf masses, hence the witness distribution, and all operations preserve integrality. These decisions concern only the designated forest.

### Prescribed and free indegrees (Theorems 1 and 2)

Take $L_{iv}$ to be $M_v$ truncated to $d_i(v)$. The local inequalities in the completion lemma are the summed ranks $\sum_i q_i\min(r_v(S),d_i(v))$ with totals $\sum_i q_i d_i(v)$ at each head. Together they force zero mass at impossible profiles exceeding local ranks. Forests enter only full-rank blocks. Thus the local bounds and forest cuts characterize the cone and transfer gives the claimed triangulation.

For free indegrees add a common root and $b_v$ dummy arcs to each $v$. Add these as free elements locally, then truncate to $b_v$. Require full indegrees and reachability from the new root, which has rank and indegree zero. This projects exactly to the desired sets since the deficient vertices receive the dummies. At degree $k$ and original total $w$, feasible dummy totals at each head fill the box $[0,k]^{b_v}$ with sum $kb_v-w(E_v)$, provided the fiber is nonempty. Indeed entering capacity on $X$ excluding the new root is $kb(X)-w(E[X])$ and local rank bounds follow from the original ranks, dummy boxes and whole head totals. First maximize the dummy coordinates in order, giving unique integral totals for integral data. Then optimize upstairs. Each original column can retain its best decoration as before.

### Free aggregate under capacities (Theorem 8)

For upper capacities $u$ let $a_v$ be the summed ranks just given, $t_v=\sum_i q_i d_i(v)$ and

$$
c_v(S)=\min_{J\subseteq S}(a_v(J)+u(S\setminus J)),\qquad
c(A)=\sum_v c_v(A\cap E_v).
$$

The criterion is $c_v(E_v)=t_v$ at all heads and $c(\delta^-(X))\ge p(X)$ on all nonempty sets. The function $c$ is a polymatroid rank. Restriction proves monotonicity and using union and intersection of minimizers proves submodularity. Its bounds encode the local and box bounds, giving necessity.

Under the criterion $g(X)=t(X)-p(X)$ is intersecting submodular and nonnegative, since $p(X)\le p(\{v\})\le t_v$ for each $v\in X$. Let $l(A)$ be the minimum cost of covering $A$ by internal arc sets $E[X]$ at prices $g(X)$. It is a polymatroid rank. Uncross two minimizing covers together by replacing intersecting incomparable vertex sets by union and intersection. Cost does not increase and arc multiplicities do not decrease. The sum of squared sizes strictly increases until the multiset is laminar. One copy of each maximal set covers the union and the remaining sets cover the intersection since the maximal sets are disjoint. This proves submodularity. The same procedure gives a disjoint optimal cover for any single set. Its rank inequalities are exactly the internal bounds $w(E[X])\le g(X)$ together with nonnegativity.

The maximum total in the intersection of the two polymatroids is $\min_A c(E\setminus A)+l(A)$. Indeed dualizing equality of two copies gives the minimum of the sum of the two support functions at complementary prices $1-z,z$. Clip $z$ to the unit cube by downward closure. Greedy prefix optimization expresses each support function as the integral over unit thresholds of the rank of the superlevel set, since successive rank increments are feasible by diminishing returns. Complementary thresholds give complementary sets almost everywhere. Binary prices attain the bound. For integral ranks all vertices are integral by the two tight chains argument of Lemma 4, using one chain per polymatroid ending at its largest tight set and negating the second chain's differences.

Use a disjoint optimal cover of $A$. At heads outside its sets all local capacity rank remains in $E\setminus A$. Within each member $X$ the entering arcs remain, contributing at least $p(X)$, and its cost adds $g(X)$. Thus the minimum is $t(V)$. On this maximum face every head total is prescribed, making internal bounds equivalent to the required cuts. This proves sufficiency and integrality of the aggregate polytope. At an integral optimal aggregate Theorem 2 gives the independent integral packing. Optimizing aggregate coordinates first also lets these families serve as witnesses in further applications of Theorem 6.

## Common bases (Theorem 9)

Write $P=(\operatorname{Tr}_{|E|-k}H^*)^*$ with the hypotheses of the summary. Its bases are precisely the spanning $k$-sets of $H$ by duality. Take the bases of $H$ as witnesses. They meet each block at most once and admit fixed capacitated objectives by Lemma 4. Local loops are unusable and can be deleted from the witness matroid, discarding a label if rank drops. Take full local matroids for every label. The transfer applies even to a list of different $H_i$ for fixed $M$. For a single label, any point of $B(P)$ dominates a point of $B(H)$ by choosing a contained basis at each vertex and averaging. At a point also in $B(M)$ this gives precisely the witness feasibility needed for completion. This proves equality with the intersection.

SBO is preserved by direct sums by joining strong bijections, and by duality by reversing the matching of differences and fixing common elements. For truncation extend two equal-sized independent sets $A,B$ to bases $X,Y$. Take a strong bijection $X\to Y$. Keep all pairs from $A$ to $B$ and arbitrarily match the equally many remaining elements of $A,B$. For each new pair use both of its original matching edges when making a simultaneous exchange in $X,Y$. These edge groups are disjoint. The desired exchanged sets in $A,B$ are contained in the exchanged bases and have the correct size, proving SBO. Parallel copies of an element shared at the underlying level are paired directly, and all other pairs lift from a strong bijection.

Take eight Vámos summands and mark three elements outside a fixed base in each. Let $H$ be Vámos on the block indices with each element replaced by the three parallel marks and all other elements loops. Vámos is SBO and not a gammoid by [Bonin and Savitsky, p. 2](https://arxiv.org/pdf/1507.05521#page=2). Contracting 28 original loops in the rank-32 elongation leaves bases exactly the bases of $H$ on the complement, so deleting surplus elements yields a Vámos minor. The other partner contains one as a summand. Choosing marked or unmarked bases allows every pattern of active blocks before imposing the spanning condition. Larger examples follow by adding further Vámos summands with all their elements loops in $H$ and increasing the number of contracted loops by four per summand.

## Boundary and controls

In $U_{3,5}$ the total $(2,2,1,1,0)$ dominates the use by witnesses $12,34$ of unit mass each. The two residual elements must both go to the second layer, impossible. With witnesses $13,24$ the bases $123,124$ work. This prevents a direct extension of arbitrary distribution preservation to two elements per block.

If the connected graphic matroid of $K_4$ is the direct sum side there is only one nonempty block, so $H$ has rank at most one. A rank-zero $H$ admits every triple, while for rank one every triple containing a nonloop spans. Neither gives the opposite-pair matroid, since each element belongs to a forbidden triple. In the reverse orientation each opposite pair lies in one block. For rank three, $H$ itself would have to be the simple graphic matroid, contradicting the rank bound on that pair. For rank two, every triangle would have rank at most one in $H$ since it must fail to span. Each two edges are adjacent in some triangle or are opposite, contradicting rank two. Ranks zero and one fail as before since each edge lies in a triangle. The C10P control also fails a necessary conclusion, affine ICP. The arguments use specific local matroid ranks and a capacitated selection of witnesses. Binary IDP alone supplies neither hypothesis.
