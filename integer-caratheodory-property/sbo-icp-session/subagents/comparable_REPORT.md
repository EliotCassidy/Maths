# Comparable pairs, and the homology between the primes

**Status.** Theorem 1 is PROVED by hand. A smallest counterexample to covering for SBO pairs, in the form of one SBO matroid against pairs, has no comparable pair. The primes are not combined in general. The homology that would do it vanishes in almost all small cases, but **not always**. Question 1 remains open.

**Checked first.** The [projection criterion](../../higher/projections.md#what-an-obstruction-would-require) already has the geometric mechanism for ICP: nested end faces, in particular one boundary that is the graph of a single affine function. Theorem 1 is the matroid form of that case, for WUC. The [report on gluing](ngam_REPORT.md) excludes elements that are clones in both matroids. I have now read the full text of [Oertel and Wengiel](https://arxiv.org/abs/2612.29222). They project along an edge, cover the projection by induction and take a lift with the smallest gap. They use no homology and nothing modulo a prime. That proof suggested the one below.

## 1. Comparable pairs

Let $M$ be a matroid on pairs $\{i,i'\}$, and let $Q$ be the hull of the bases that contain one element of each pair. By [Theorem 15](nodecube_REPORT.md) it suffices for WUC of all SBO pairs to treat such $Q$ with $M$ SBO. Call the pair **comparable** if both $i$ and $i'$ occur in common bases and $B-i'+i$ is a base for each common base $B\ni i'$, or the same with $i,i'$ exchanged. This holds for example if $B-i'+i$ is a base of $M$ for every base $B$ of $M$ with $i'\in B\not\ni i$.

**Theorem 1 (PROVED).** Suppose $Q$ has IDP and every facet of $Q$ has WUC. If some pair is comparable, then $Q$ has WUC.

*Proof.* Use the coordinates $x_j$, $j\in$ pairs, where $x_j=1$ means that $j$ is in the base and $0$ that $j'$ is. Let the pair $i$ be comparable as defined. Some common base contains $i'$, so $e_i$ is a difference of two common bases. Let $L$ be the lattice spanned by $Q$ in homogeneous coordinates, and let $\pi$ forget $x_i$. The kernel of $\pi$ on $L$ is $\mathbb Ze_i$.

Let $x\in Q$ and let $y=x-te_i$ be the lowest point of $Q$ on the line through $x$ in direction $e_i$. Some facet $\Phi$ of $Q$ contains $y$ and excludes $y-\varepsilon e_i$. It is given by $x(S)\le r(S)$ for a set $S$ of elements of $M$, or by a coordinate. With $x_{j'}=1-x_j$ its normal has entries in $\{0,\pm1\}$, and the entry at $i$ is not 0. So for each $z\in\pi(L)$ there is exactly one integral lift in the span of $\Phi$, and $\pi$ is an isomorphism from $L\cap\operatorname{lin}\Phi$ to $\pi(L)$.

By hypothesis $y=\sum\alpha_jw_j$ in a unimodular simplex of common bases $w_j\in\Phi$. The $\pi(w_j)$ form a basis of $\pi(L)$. Go through the $w_j$ with $i'\in w_j$ one by one and replace them by $w_j+e_i$. These are common bases. At the end the coordinate $x_i$ of the combination is $1$, so at least that of $x$. The combination moves up by $\alpha_j$ at each step. At the step where it passes $x$,
$$x=\sum_{k\ne j}\alpha_kw_k+(\alpha_j-s)w_j+s(w_j+e_i),\qquad0\le s\le\alpha_j,$$
with the current $w_k$. Their projections are a basis of $\pi(L)$, and $e_i$ generates the kernel. So the $w_k$ and $w_j+e_i$ form a basis of $L$. $\square$

**Corollary 2 (PROVED).** Let $Q$ come from an SBO matroid against pairs, without WUC and of least dimension. Then for every pair on which $Q$ is not constant there are a common base $B\ni i'$ such that $B-i'+i$ is not a base and a common base $B'\ni i$ such that $B'-i+i'$ is not a base.

*Proof.* $Q$ has IDP. A facet of $Q$ comes from the SBO matroid $M|S\oplus M/S$ or from fixing a coordinate, so it is of the same kind and has WUC by minimality. Apply Theorem 1. $\square$

**Pointwise form (PROVED).** Without a comparable pair the proof still covers $x$ if the $w_j$ with $i'\in w_j$ for which $w_j+e_i$ is not a common base have total weight at most $1-x_i$. So an uncovered point fails this test for every pair, from below and from above.

**EXACT.** [`lift.py`](../code/prime/lift.py) follows the proof. Of the 54 types of delta-matroids on four elements 29 have a comparable pair, and so have 144 of 150 random transversal matroids of rank five against pairs. The construction gave a unimodular simplex at all 692 points tried. Of the 1,684 types on five elements 343 have a comparable pair. So the theorem does not settle the self-dual class. $D_4$ has no comparable pair.

## 2. Homology of saturated sets

Let $K_0(Q)$ be the complex of all sets of common bases that span a saturated lattice, as in the [report on primes](prime_REPORT.md#3-the-gap-between-the-primes). If $\tilde H_{\dim F-1}(K_0(F);\mathbb F_2)=0$ for all faces $F$ of positive dimension, WUC follows. For the partial bases of $\mathbb Z^n$ the corresponding complex is Cohen–Macaulay, by Maazen and van der Kallen (see [this paper](https://arxiv.org/abs/2405.09998)).

**COMPUTER-ASSISTED.** Reduced homology over $\mathbb F_2$ in all degrees below the top one:

| Polytopes | Number | With homology below the top degree |
|---|---|---|
| Delta-matroids on 4 elements, all types | 54 | 0 |
| The same, links of all vertices | 585 | 0 |
| Delta-matroids on 5 elements, the smaller types | 71 | 1 |
| Random transversal matroids of rank 5 against pairs | 150 | 0 |
| The same, links of all vertices | 2,149 | 0 |
| Random transversal matroids of rank 6 against pairs | 60 | 0 |
| **CONTROL** $M(K_4)$ with opposite pairs | 1 | 1 |
| **CONTROL** C10P | 1 | 1 |

In both controls there is exactly one class, in the degree that matters. So this homology sees the obstruction.

**REFUTED (COMPUTER-ASSISTED, two programs).** IDP does not make the homology vanish for delta-matroid polytopes. The type with the twelve sets 1, 4, 5, 7, 11, 13, 14, 16, 21, 22, 25, 26 (as bit masks) has IDP, checked exactly in degrees 2 to 4, which suffices in dimension five. Its complex has one class in degree four. It still has a [unimodular binary cover](prime_REPORT.md#4-unimodular-binary-covers), so the class is not the one of the boundary. **UPDATE.** It [comes from an SBO matroid](binary_REPORT.md). All transversal matroids tested had no such class, and they are SBO.

**REFUTED.** I conjectured that for an SBO matroid against pairs the complex $K_0(Q)$ has no reduced homology below the top degree. This is [false](binary_REPORT.md). The delta-matroid type above comes from an SBO matroid. The corrected conjecture asks for a unimodular binary cover only.

## 3. Directions

**SAMPLING, floating point, points annealed against one direction.** Is $x$ in a unimodular simplex with two vertices $X$ and $X+i$? For a given $i$ this failed at 351 of 3,975 points, in 71 of 192 types on five elements in the larger run. At each of these points another $i$ worked. So the direction matters, as the coordinate did for [splits](selfdual_REPORT.md).

## 4. First unmet condition

Two bases $B,B'$ as in Corollary 2 exist for every pair. SBO gives a bijection between $B$ and $B'$ with many common exchanges. I have not found a way to use it to connect the simplex below $x$ to the one above $x$ through unimodular simplices of the projection. The [next report](binary_REPORT.md) shows that the homology does not always vanish.

See [`code/prime`](../code/prime/README.md).
