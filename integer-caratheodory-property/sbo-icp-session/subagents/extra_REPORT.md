# One extra base, and bounds on the number of bases

**Status.** Theorems 2 and 5 are PROVED by hand for lattice polytopes with IDP. The bounds for all SBO pairs also use [Theorem D6](alln_REPORT.md), which is COMPUTER-ASSISTED. They bound the number of distinct bases. They do not give independence, and Question 1 remains open.

**Checked first.** The repository had no bound on the number of bases that holds for all SBO pairs. The general bounds for a cone of dimension $N$ are $2N-2$ for all integral points ([Sebő](https://www.math.uwaterloo.ca/~bico/bellairs/seboipco.pdf)) and $\lfloor3N/2\rfloor$ for almost all of them ([Aliev, Henk, Hogan, Kuhlmann and Oertel](https://arxiv.org/abs/2211.03150), Theorem 1). For this I read the proofs of Theorems 1 and 2 of the second paper, and §§2–3 of [Gijswijt and Regts](https://arxiv.org/abs/1004.4552). A web search found no better bound for two matroids.

Let $Q$ be a lattice polytope with IDP and $N=\dim Q+1$. Let $L$ be the lattice of integral points in the span of the vectors $(1,q)$, $q\in Q$. Common base polytopes have only common bases as integral points. For an SBO pair on $n$ elements $N\le n$. ICP says that $N$ bases suffice.

## 1. Almost a unimodular cover

**Lemma 1 (PROVED).** Let $g\ge0$ be the primitive form on $L$ of a facet of $Q$. Then some integral point $u$ of $Q$ has $g(u)=1$.

*Proof.* Take $z\in L$ with $g(z)=1$, and add a large multiple of the sum of all integral points in the facet. The result is in the cone over $Q$. By IDP it is a sum of integral points of $Q$, and exactly one of them has $g=1$. $\square$

**Theorem 2 (PROVED).** Suppose that all faces of $Q$ whose cone has dimension at most $m$ have WUC, where $m\le N$. Then each $x\in Q$ lies in a simplex $\sigma$ of integral points of $Q$ such that $\sigma$ and at most $N-m$ further integral points generate $L$.

*Proof.* If $m=N$, this is WUC. Otherwise let $v$ be any vertex of $Q$, and let $\lambda\ge0$ be the largest number with $y=x-\lambda v$ in the cone over $Q$. Then $y$ lies in the cone over a facet $\Phi$ that does not contain $v$. Let $u$ be a point of height one over $\Phi$ as in Lemma 1. By induction $y$ lies in the cone over a simplex $\tau$ of $\Phi$, and $\tau$ with at most $N-1-m$ points generates $L\cap\operatorname{span}\Phi$. Here $\Phi$ has IDP as a face of $Q$. Adding $u$ generates $L$. So $\sigma=\tau\cup\{v\}$ works. $\square$

If $v$ itself has height one over $\Phi$, no further point is needed at that step.

**Corollary 3 (PROVED).** If all facets of $Q$ have WUC, every point of $Q$ lies in the hull of at most $N+1$ integral points that generate $L$. This applies to a counterexample to WUC of least dimension.

This is **best possible** for polytopes with IDP. C10P, the example of [Bruns, Gubeladze, Henk, Martin and Weismantel](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/brunsetal.pdf#page=6), has IDP, $N=6$ and facets with WUC. It has points in no unimodular simplex. Six points that generate $L$ form such a simplex, so these points need seven.

## 2. Almost all demands

**Corollary 4 (PROVED, using the computer-assisted Theorem D6).** Let $Q$ come from an SBO pair, or from any two matroids with IDP, with $N\ge7$. Consider the integral demands $w\in kQ$ with $k\le K$. The share of them that are sums of at most
$$N+\min\bigl(N-7,\lfloor N/2\rfloor\bigr)$$
distinct common bases, with multiplicities, tends to 1 as $K\to\infty$.

*Proof.* The bound with $\lfloor N/2\rfloor$ is the theorem cited above. It applies because IDP says that the common bases are the Hilbert basis. For the other bound take $m=7$ in Theorem 2. This is allowed since faces of dimension at most six have WUC. There are finitely many choices of $\sigma$ and of the further bases $u_i$. Let $w$ be in the cone over $\sigma$. Add bases to $\sigma$ until it has $N$ elements, if necessary. Since $\sigma$ and the $u_i$ generate $L$, there are $n_i\ge0$, smaller than the index of $\sigma$, such that $w-\sum n_iu_i$ is an integral combination of $\sigma$. Its coefficients are nonnegative if those of $w$ are at least a constant that depends only on $Q$. The other demands lie at bounded distance from finitely many cones of dimension below $N$. So their number is $O(K^{N-1})$, against a multiple of $K^N$ in all. $\square$

| $N$ | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| ICP would give | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| Almost all demands, here | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| Almost all demands, any cone | 10 | 12 | 13 | 15 | 16 | 18 | 19 |
| All demands, any cone | 12 | 14 | 16 | 18 | 20 | 22 | 24 |

So the first open dimension, $N=8$, misses ICP by at most one base for almost all demands. From $N=13$ on there is no gain over the general bound.

## 3. All demands

**Theorem 5 (PROVED).** Let $w$ be an integral point in the cone over $Q$, and $v$ a vertex. Let $\Phi$ be a facet with form $g$ that is reached first when multiples of $v$ are subtracted from $w$, and $h=g(v)$. Then $w$ is a sum of at most $h+s$ distinct integral points of $Q$ with multiplicities, where $s$ is the largest number needed for an integral point in the cone over $\Phi$.

*Proof.* Let $\lambda$ be as before, and $R=w-\lfloor\lambda\rfloor v$. This is integral and in the cone, and $g(R)<h$. By IDP $R$ is a sum of integral points of $Q$. At most $h-1$ of them are not in $\Phi$. The others add up to an integral point in the cone over $\Phi$. Count $v$, these, and $s$. $\square$

**Corollary 6 (PROVED, using D6).** Suppose that all facet forms of $Q$ take values at most $H$ on the common bases, $N\ge7$ and $Q$ has IDP. Then every integral demand is a sum of at most $7+H(N-7)$ distinct common bases. For $H=1$ this is $N$, and for $H=2$ it is $2N-7$.

*Proof.* The form of a facet of a face is a restriction of a form of $Q$, divided by an integer. So $H$ is a bound for faces too. Use Theorem 5 until the dimension is 7. $\square$

For $H=1$ independence follows too, since each step removes a base in full and ends on a facet without it. This case is standard: compressed polytopes have unimodular triangulations.

## 4. What an uncovered point looks like

**Corollary 7 (PROVED).** Suppose that all facets of $Q$ have WUC and that $x$ is in no unimodular simplex. Take **any** vertex $v$, and $\lambda,\Phi,h$ as above. Take **any** saturated simplex $\tau$ in $\Phi$ with $x=\lambda v+\sum_{t\in\tau}\mu_tt$, and **any** $u$ of height one over $\Phi$. Write
$$v=hu+\sum_{t\in\tau}c_tt,\qquad c_t\in\mathbb Z.$$
Then $h\ge2$, and if $t$ maximises $|c_t|/\mu_t$ among the $t$ with $c_t<0$, then $|c_t|\ge2$ and $|c_t|\lambda>\mu_t$.

*Proof.* The index of $\tau\cup\{v\}$ is $h$, so $h\ge2$. Let $u$ enter this simplex. Since $u=\frac1h(v-\sum c_tt)$, the point that leaves is $v$ or some $t$ with $c_t<0$. If $v$ leaves, $x$ is in the hull of $\tau\cup\{u\}$, which is unimodular. If $t$ leaves, the new index is $h\cdot|c_t|/h=|c_t|$. The point $t$ leaves before $v$ exactly if $|c_t|/\mu_t>1/\lambda$. $\square$

So a proof of WUC needs only one good choice of $v$, $\tau$ and $u$ with $|c_t|=1$, or with $\lambda$ small. The [gap walls](gapwall_REPORT.md) describe the other side: simplices that do contain nearby points.

**EXACT.** [`extra.py`](../code/extra/extra.py) follows the proofs for every $v$ and every $u$, and the first $\tau$ found.

| Points | Chains | Heights $h$ | Index after the exchange | Covered directly |
|---|---|---|---|---|
| C10P, uncovered point (**CONTROL**) | 10 | 3 in all | 2 in all 20 | no |
| C10P, 8 random points | 80 | 1, 2, 3 | 1 or 2 | 8 |
| 51 SBO matroids of rank 5 against pairs, 102 points | 1,118 | 1 in 1,023 | 1 in 259 of 384 | 102 |

For C10P, 75 demands near 1,000 times the uncovered point were written with 6 bases (63 times) or 7 (12 times), as the proof does it. Seven may not be the least number there.

The rank five matroids have $N=6$, where WUC is known. So they test the construction and not the conjecture.

## 5. First unmet condition

SBO is used only through IDP, and by C10P that is not enough for more. What has to be shown for SBO pairs is that some $v,\tau,u$ has $|c_t|=1$ at the leaving base. Strong orderings between $v$ and the bases in $\tau$ give bases of height between $0$ and $h$, which are candidates for $u$. I have no argument that one of them works.

See [`code/extra`](../code/extra/README.md).
