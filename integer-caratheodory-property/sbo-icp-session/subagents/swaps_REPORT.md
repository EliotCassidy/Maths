# Lowering the index by swapping vertices

**Status.** Lemma 1 is PROVED by hand, for every lattice polytope that decomposes in degree two. A conjecture on three swaps would cover the whole [self-dual class](selfdual_REPORT.md). It held at all tested points and is not proved. Question 1 remains open.

**CORRECTION.** The determinants used in Lemma 1 were already in [Section 3 of the level report](level_REPORT.md#3-what-the-insertion-does-to-the-lattice), and a conjecture on three exchanges for a related potential is in its Section 4. What Lemma 1 adds is that one of the two ends is always unimodular. **UPDATE.** The [next report](cellface_REPORT.md) treats large coordinates.

## 1. Why not compare coordinates

The [previous report](selfdual_REPORT.md) asks for a coordinate with a saturated split into **faces**. Suppose $p$ is in a unimodular simplex $\sigma$. For any coordinate $e$ the vertices of $\sigma$ with $x_e=0$ and those with $x_e=1$ span two simplices, and $\sigma$ is their saturated join. So at a covered point every coordinate works for **simplices**. A coordinate fails only because the two simplices need not fill the faces that contain them. This suggests working with simplices directly.

## 2. The two-swap lemma

Let $T$ be a full-dimensional simplex of index two with vertices $v_0,\dots,v_d$, in homogeneous coordinates. Lattice points have coordinates in $\frac12\mathbb Z$ with respect to $T$. There is a set $I$ such that each lattice point has either all coordinates integral, or half-integral ones exactly on $I$. So $q=\frac12\sum_{i\in I}v_i$ is a lattice point of degree $|I|/2$.

**Lemma 1 (PROVED).** Let $|I|=4$ and $q=b+b'$ with vertices $b,b'$ of $P$. One of them, say $b$, has half-integral coordinates $c_i$ on $I$. Suppose $|c_i|\le1$ for all $i$. Then every generic point of $T$ is in a unimodular simplex that arises from $T$ by replacing at most two vertices.

*Proof.* Exactly one of $b,b'$ is half-integral on $I$, since $q$ is. So $c_i=\pm\frac12$ on $I$ and $c_i\in\{0,\pm1\}$ elsewhere. The coordinates of $b'$ are $\frac12-c_i$ on $I$ and $-c_i$ elsewhere. Let $p=\sum\lambda_iv_i$ and let $\lambda_0$ be the least $\lambda_i$ with $i\in I$. Then
$$p=2\lambda_0b+2\lambda_0b'+\sum_{i\in I}(\lambda_i-\lambda_0)v_i+\sum_{i\notin I}\lambda_iv_i .$$
So $p$ is a positive combination of the $d+2$ points $b$, $b'$ and $v_i$ with $i\ne0$. They have one linear relation, up to scaling, which has both signs since the degrees add to zero. Moving along it in the two directions, a different point drops out at each end. Each end is a simplex that contains $p$. Its index is twice a minor of size two:

- $|c_0-c_i|$ if $v_i$ with $i\in I$ drops out,
- $|c_i|$ if $v_i$ with $i\notin I$ drops out,
- $2|c_0|=1$ if $b'$ drops out,
- $2|\frac12-c_0|$ if $b$ drops out.

The index is not zero. In the first two cases it is at most one, so it is one. At most one end drops $b$. The other end is unimodular. $\square$

**Where it applies.** By [Lemma 2 of the previous report](selfdual_REPORT.md#2-where-the-factor-two-comes-from) every unsaturated split has such a half-sum of four common bases. M(K4) with opposite pairs has the half-sum and no $b,b'$.

**SAMPLING.** The hypothesis was tested for random simplices of index two in delta-matroid polytopes that decompose in degree two.

| Elements | Simplices with $|I|=4$ | Hypothesis holds | Simplices with $|I|=6$ |
|---|---|---|---|
| 4, all types | 2,157,150 | all | none |
| 5, all types | 11,786,833 | 11,781,683 | 925,737 |
| 6, 150 types | 2,902,553 | 2,896,204 | 668,211 |
| 7, 60 types | 1,113,475 | 1,112,059 | 522,696 |

So large coordinates are the exception, but they occur. For $|I|=6$ a decomposition into three bases existed each time. On seven elements 19,706 simplices had $|I|=8$, which was not examined.

## 3. How many swaps are needed

**CONJECTURE.** Let $P$ be a delta-matroid polytope with IDP and $T$ a simplex of index above one. Every generic point of $T$ is in a simplex of smaller index that arises by replacing at most three vertices.

This would give WUC for the self-dual class: repeat until the index is one, and take limits for points that are not generic.

**SAMPLING, annealed against the statement.** All simplices were allowed, with index up to 18.

| Elements | Points | One swap fails | Two swaps fail | Three swaps fail |
|---|---|---|---|---|
| 4, all types | 1,746,146 | 6,438 | 0 | 0 |
| 5, all types | 4,755,738 | 17,282 | 0 | 0 |
| 6, 150 types | 3,619,526 | 34,340 | 192 | 0 |
| 7, 60 types | 2,749,682 | 9,288 | 24 | 0 |

An earlier run on 4 and 5 elements, for indices that are powers of two, had 14,135,720 more points and no failure of two swaps.

**REFUTED (EXACT).** Two swaps do not suffice on six elements. [`swaps.py`](../code/selfdual/swaps.py) has a simplex of index two and a point for which three swaps are needed and give index one. For general SBO pairs the failure of two swaps was [known](allpairs_REPORT.md).

**REFUTED (EXACT).** The flip rule at a [gap wall](gapwall_REPORT.md), with one base on each side, fails in this class too, for a delta-matroid on five elements. It held at 666,018 points on all types with four elements. On five elements it failed in 22 of 1,684 types. All 343,600 gap walls found had gap two.

**EXACT.** The proof of Lemma 1 was followed for 3,881 random simplices. One end was unimodular each time, and so was every end that does not drop $b$.

## 4. First unmet condition

Two things are missing.

- **Large coordinates.** Choose the simplex or the decomposition so that the coordinates of $b$ are at most one, or handle larger ones.
- **Half-sums of six or more bases, and index above two.** The same substitution works, but leaves a polytope of dimension two or more in place of a segment, and I have no proof that one of its vertices has smaller index.

See [`code/selfdual`](../code/selfdual/README.md).
