# Larger cells: what has to be a node

**Status.** Question 1 remains open. This report studies covers of base polytopes by smaller cells, after [rounding failed](onefamily_REPORT.md).

- **PROVED, Lemma 1.** In a smallest failure of WUC the bad point lies in no proper SBO cell of either matroid.
- **PROVED, Theorem 2.** No list of nodes of bounded size gives enough cells, already for SBO matroids of rank three.
- **EXACT.** Explicit SBO matroids on 7, 8 and 9 elements that have a point in no proper SBO cell.
- **SAMPLING.** No failure among pairs of the 464 nine-element types at points where both are primitive.

Earlier work: [Theorem GC](vconj_REPORT.md) for gammoid cells, [Theorems CL, SP, T and CC](gcnine_REPORT.md), and [coning](coning_REPORT.md) for recursive classes. That $AG(2,3)$ and $P_7$ have no gammoid cell at their centres was known.

## 1. Primitive matroids

A **cell** of a matroid $M$ is a matroid $M'$ of the same rank with $\mathcal B(M')\subseteq\mathcal B(M)$. It is proper if they differ. Let $M$ be SBO and $x\in B(M)$. Call $M$ **primitive at** $x$ if $x\notin B(M')$ for every proper SBO cell $M'$. Call $M$ primitive if this holds for some $x$.

**Lemma 1 (PROVED).** Let $x$ lie in no saturated simplex of common bases of an SBO pair $(M_1,M_2)$. Then there are SBO cells $M_i'$ of $M_i$, both primitive at $x$, such that $x$ lies in no saturated simplex of common bases of $(M_1',M_2')$. In particular, if WUC fails for some SBO pair, it fails at a point where both matroids are primitive.

*Proof.* Take $M_i'$ with fewest bases among the SBO cells with $x\in B(M_i')$. Common bases of the cells are common bases of $M_1,M_2$. $\square$

This sharpens item 2 of [Theorem 7](onesided_REPORT.md), which excludes only level splits into two SBO halves. The two points must agree: $M_1$ and $M_2$ are primitive at the **same** $x$.

## 2. Small primitive matroids

Every matroid that is not gammoid-covered has a primitive cell that is not a gammoid, by descent at a point in no gammoid cell.

| Elements, rank | Types that are not gammoid-covered | Of these, certified primitive |
|---|---|---|
| 7, 3 | 1 ($P_7$) | 1 |
| 8, 3 | 8 | 3, with 42, 43 and 48 bases |
| 8, 4 | 37 | 9, with 47, 47, 48, 48, 60, 60, 62, 63 and 63 bases |
| 9, 4, rigid | at most 1,772 of 2,714 | 464, with 94 to 116 bases |

**EXACT.** For each certified type there is a rational point in no proper SBO cell. A SAT model of all cells containing the point is unsatisfiable once models that are not SBO are excluded. For at most eight elements a second program, sharing no code, finds the same by listing all labelled cells. **SAMPLING.** The other types had no such point among the points tried, up to 4,000 for each rigid type. So they are probably not primitive, but this is not proved. The lists of types that are not gammoid-covered on eight elements also come from sampling. Their sizes agree with [gcnine](gcnine_REPORT.md).

On nine elements, [KG](gcnine_REPORT.md) covers 1,404 of the rigid types by smaller cells. None of these is among the 464. Of the 1,310 types it leaves open, 464 are primitive, and the other 846 seem to be covered by proper SBO cells. If this is proved, the pairs to study on nine elements reduce to cells that are primitive at a common point.

The type with 48 bases and rank three is $X_8$. $X_7$ did not appear as primitive. It is covered by $X_8$ and a gammoid, [as known](weak_REPORT.md).

## 3. Bounded nodes are not enough

**Theorem 2 (PROVED).** For every $K$ there is a simple SBO matroid $M$ of rank three, with all lines of at most three points, such that the following holds for its centre $c=(3/n,\dots,3/n)$. If $M'$ is any matroid cell of $M$ with $c\in B(M')$, then $M'$ has more than $K$ parallel classes.

*Proof.* Put $\delta=2/K^3$ and $a=\delta^3/2$. On $n$ points choose each triple independently with probability $a/n$. Remove a triple from each pair of chosen triples with two common points, and from each set of four chosen triples forming a complete quadrilateral (six points, four triples, any two of them meeting in one point). There are at most $n^4/4$ pairs and $30\binom n6\le n^6/24$ quadrilaterals. So the expected number of removals is at most
$$\tfrac14a^2n^2+\tfrac1{24}a^4n^2\le\tfrac13a^2n^2 .$$
With probability at least $\frac12$ there are at most $\frac23a^2n^2=\frac13a\delta^3n^2$ removals. Let $P_1,P_2,P_3$ be disjoint sets of at least $\delta n$ points. The expected number of chosen triples with one point in each is at least $a\delta^3n^2$. By Chernoff's bound it is below half of this with probability at most $\exp(-a\delta^3n^2/8)$. There are at most $4^n$ choices of the three sets. So for large $n$, with positive probability, every such triple of sets still contains a chosen triple after the removals.

Any two remaining triples share at most one point. They are the nontrivial lines of a simple matroid $M$ of rank three. It has no $M(K_4)$ minor, since that would be a restriction to a complete quadrilateral. In rank three this implies SBO: bases differing in at most two elements always have a strong ordering by symmetric exchange, and for disjoint bases it can fail only on an $M(K_4)$ minor ([finite check](allpairs_REPORT.md#2-excluding-mk_4-is-not-enough)). Clearly $c\in B(M)$.

Let $M'$ be a cell with $c\in B(M')$ and at most $K$ parallel classes. It has no loops. Write $c$ as a convex combination of bases of $M'$. Each base has its elements in three different classes, and there are at most $K^3/6$ triples of classes. So some triple $P_1,P_2,P_3$ has total weight at least $6/K^3$. Hence $3|P_i|/n\ge6/K^3$, that is $|P_i|\ge\delta n$. One base of $M'$ meets each $P_i$, so every choice of one element from each $P_i$ is a base of $M'$, hence of $M$. But one such choice is a line of $M$. This is a contradiction. $\square$

**Corollary 3 (PROVED).** Let $\mathcal N$ be a class of matroids with at most $k$ elements each. Some SBO matroid of rank three is not covered by cells having a [presentation](coning_REPORT.md#2-presentations) with nodes in $\mathcal N$, gammoids included.

*Proof.* A presentation $(A,C)$ of $M'$ on $E\cup Y$ describes the contraction by $Y$ of the union of $A$ and $C^*$. So [Theorem T](gcnine_REPORT.md#3-forests-theorems-sp-and-t) applies with $K=A\oplus C^*$. The point $c$ lies in a cell that is a direct sum of loops, coloops and trees of 2-sums, with nodes that are circuits, cocircuits or connected minors of members of $\mathcal N$ and their duals. A node that is a rank-one uniform matroid is a parallel class. The rank of a tree of 2-sums is $1+\sum(r_i-1)$ over its nodes. So in rank three there are at most two nodes of rank above one in a component and at most three components. Such a node has at most $\max(k,4)$ elements, since a circuit of rank at most three has at most four. Every parallel class of the cell corresponds to an element of such a node, or is a whole component. So the number of classes is bounded in terms of $k$. Apply Theorem 2. $\square$

**Scope.** This does not refute a cover by an infinite class of cells. Every SBO matroid of rank three is a single [weak node](weak_REPORT.md), so Corollary 3 produces no open pair by itself. It shows that a proof by cells needs nodes of unbounded size, with a uniform argument for them. A finite list of cell types, checked by computer, cannot suffice.

## 4. Pairs of primitive types on nine elements

Here are the 464 certified types of rank four against each other. By Lemma 1 only points where **both** matroids are primitive matter. [Theorem KF](nine_REPORT.md) covers a pair if both have at most 91 bases, or if there are at most 55 common bases. All 464 types have at least 94 bases. No labelled pair drawn here had fewer than 56 common bases.

**COMPUTER-ASSISTED.** For each type a SAT search lists all inclusion-maximal proper SBO cells. There are 34 to 195 per type and 58,419 in total. So primitivity at a point is decided by linear inequalities.

**SAMPLING.** No failure of WUC was found.

- There are 107,880 pairs of types, counting a type with itself. For 100,695 of them a relabelling and a shared primitive point were found and tested. For the other 7,185 none was found in about 400 relabellings. This does not show that none exists.
- Two climbing runs moved towards points with few index-one simplices. They tested 2,229,153 further points on 15,602 labelled pairs.
- At each point a random walk over the simplices containing it met one of index one.

**EXACT.** The 60 hardest recorded points were checked in rational arithmetic. Each is primitive on both sides and lies in an explicit index-one simplex of common bases.

**Control.** A pair with a face that is $M(K_4)$ against its opposite pairs, times a simplex, fails WUC near the centre of that face. The same walk reports failure at all 60 points at each of the distances 0.03, 0.01 and 0.003, and at 27 of 60 at distance 0.1. The control was started near the failure. It shows that the test sees a failure, not that the search would find a small one.

**Observation.** Of the 60 hardest points, 28 are within 0.15 in every coordinate of $(\frac12,\dots,\frac12,1,0,0)$ up to order. These are centres of six-element minors of rank three. The known failure, $M(K_4)$ against its opposite pairs, sits at such a centre, and SBO excludes it. **UPDATE.** The [next report](nearface_REPORT.md) proves that all 28 are covered, by a general argument for points near a face.

**Limits.** One or a few points per pair of types is a thin sample. The number of labelled pairs is far larger. The 846 types without a certificate are not included, nor are matroids on nine elements that are not rigid. So this is evidence and no proof for nine elements.

## 5. Checks and next step

[`code/cells`](../code/cells/README.md) replays the exact certificates, and [`code/primpairs`](../code/primpairs/README.md) the pairs. Theorem 2 is checked by hand only.

By Lemma 1 the first open case is a pair of primitive matroids at one point $x$. **First unmet condition:** use primitivity. If $M$ is primitive at $x$, no dependency can be added to $M$ that keeps SBO and $x$. This should force many rank bounds to be nearly tight at $x$, or many near $M(K_4)$ configurations. A usable form of this statement is not known.
