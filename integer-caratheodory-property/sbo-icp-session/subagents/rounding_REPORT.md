# Rounding on two laminar families

This concerns points with no heavy common base. The method uses no base at all.

**Status.** Theorem 1 is PROVED and short. It reduces [Question 1](../README.md) to Conjecture 2, a statement about one point at a time. Conjecture 2 is open. It survived all searches described below. Question 1 remains open.

Let $M_1,M_2$ be matroids of rank $r$ on $E$, and $Q=B(M_1)\cap B(M_2)$. Let $x\in Q$ and let $\mathcal L_1,\mathcal L_2$ be laminar families on $E$. A **joint rounding** of $x$ is an $r$-set $B$ with
$$\lfloor x(S)\rfloor\le|B\cap S|\le\lceil x(S)\rceil$$
for all $S\in\mathcal L_1\cup\mathcal L_2$ and all single elements $S$. Call $x$ **jointly roundable** if there are two laminar families for which every joint rounding is a common base.

**Theorem 1 (PROVED).** Every jointly roundable point lies in a simplex of common bases whose homogeneous vectors span a saturated lattice. So if every point of $Q$ is jointly roundable, then $Q$ has a weak unimodular cover (WUC) and the integer Carathéodory property (ICP) in every degree.

*Proof.* Let $P$ be the polytope of all $y$ with $y(E)=r$ and $\lfloor x(S)\rfloor\le y(S)\le\lceil x(S)\rceil$ for these $S$. It contains $x$. Two laminar families give a totally unimodular matrix, also after adding unit rows and $E$. So the vertices of $P$ are integral. They are the joint roundings, hence common bases.

At a vertex each constraint $f\ge0$ has value 0 or 1. Take a vertex $v$ of the smallest face containing $x$, and subtract the largest multiple of $v$ that keeps the rest in the cone over $P$. If the rest is not zero, some constraint $f$ now vanishes, with $f(v)=1$. Continue in the face $f=0$. If an integer vector $w$ lies in the span of the vertices found, then $w-f(w)v$ is an integer vector in the span of the later ones. By induction the vertices are independent and span a saturated lattice. $\square$

**Conjecture 2.** For two strongly base orderable (SBO) matroids, every point of $Q$ is jointly roundable.

By Theorem 1 this would answer Question 1 for all SBO pairs.

## Relation to gammoid covers

[Theorem GC](vconj_REPORT.md) is the case where each family works for its own matroid. By [Theorem SP](gcnine_REPORT.md) such a family is a series-parallel matroid with $x$ in its base polytope. That condition fails for $AG(2,3)$ and $P_7$, so it cannot settle Question 1. Joint rounding is weaker. Each family may allow sets that are not bases of its matroid, if the other family excludes them. The samples below include pairs with $AG(2,3)$, where the separate condition fails at some points.

## Evidence

* **EXACT.** At 496 points in SBO pairs on 6 to 9 elements, two families are recorded and every joint rounding is checked. At 56 of these points no single common base can be removed to the boundary at distance one, as at the earlier [KF-P point](nine_REPORT.md). An explicit saturated simplex is checked at every point.
* **SAMPLING.** All of 1,593,708 random points in SBO pairs were jointly roundable: ranks 3 and 4, on 7 to 9 elements, including $AG(2,3)$ against its relabellings.
* **SAMPLING, adversarial.** The search changed the matroids, the labelling and the point together, to reduce the number of working pairs of families. In 2,621 runs with 11.4 million evaluations that number never reached zero. This kind of search had refuted [Conjecture V](vconj_REPORT.md).

The matroids come from random paving matroids and twelve rigid types of rank four on nine elements. So the samples do not represent all SBO matroids. Few adversarial runs were made on eight elements, and none on nine.

## SBO is needed

* **EXACT.** For $M(K_4)$ with opposite pairs the centre is not jointly roundable. All pairs of the 105 trees fail. It is enough to test these, since any laminar family refines to one from an unrooted binary tree, and this only removes roundings.
* **EXACT.** In eight pairs on seven elements, every lattice point of $2Q$ is a sum of two common bases, but the matroids are not SBO. Each pair has a point where all pairs of the 945 trees fail. So splitting in degree two does not imply joint rounding. These points do not refute a cover, only the method.
* **SAMPLING.** In pairs of matroids that are not SBO, 1,524 of 417,380 random points fail, and the adversarial search reaches a failure in 785 of 788 runs.

This separates the two hypotheses. The [earlier results](level_REPORT.md) use only splitting. Conjecture 2 has to use SBO.

## First unmet condition

Show that an SBO pair has such families at every $x$. At $x=\tfrac12(B+B')$ SBO gives one: the pairs of a bijection between $B\setminus B'$ and $B'\setminus B$. Whether a pair of families exists depends only on the integers $\lfloor x(S)\rfloor$ and $\lceil x(S)\rceil$, so for each matroid pair there are finitely many cases. A natural next step is to decide all of them for SBO pairs on six elements, and then to see how the families change across a wall $x(S)\in\mathbb Z$.
