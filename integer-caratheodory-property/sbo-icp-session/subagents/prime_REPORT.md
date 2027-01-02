# One prime at a time

**Status.** Theorem 1 is PROVED by hand. It holds for every lattice polytope with IDP, so for every SBO pair: **for each prime $p$, every point lies in a simplex of index prime to $p$.** Question 1 asks for one simplex that works for all primes. That step is open, and C10P shows that IDP alone does not give it.

**Checked first.** The repository had the idea of a mod 2 cycle of saturated simplices as an [unfinished route](alln_REPORT.md). The theorem was not there. [Morales](https://arxiv.org/abs/2609.02778) lists unimodular binary covers in a hierarchy of properties and proves that some delta-matroid polytopes are not normal. [Oertel and Wengiel](https://arxiv.org/abs/2612.29222) show that $kP$ has a unimodular cover for $k\ge2d$. **UPDATE.** I have since read the full text. It uses projections and lifts, not homology. I found Theorem 1 in none of the sources. It may still be known.

## 1. The theorem

Let $P$ be a lattice polytope of dimension $d$ in a lattice $L$, and write points in homogeneous form. For a face $F$ let $L_F$ be the lattice of all integral points in the linear span of $F$. The index of a simplex in $F$ is taken in $L_F$.

**Theorem 1 (PROVED).** Let $p$ be a prime. The following are equivalent.

1. For each face $F$, including $P$, the lattice points of $F$ span $L_F/pL_F$.
2. $P$ is the union of simplices of lattice points whose index is prime to $p$.

If $P$ has IDP then both hold for every $p$.

*Proof.* **IDP gives 1.** Every element of $L_F$ is a difference of two lattice points of the cone over $F$. Each is a sum of lattice points of $F$ by IDP.

**1 gives 2.** Let $K(F)$ be the simplicial complex of all sets of lattice points of $F$ that are linearly independent modulo $p$. This is the independence complex of a matroid. By 1 its rank is $\dim F+1$. Independence complexes of matroids are shellable, so $\tilde H_i(K(F);\mathbb F_2)=0$ for $i<\dim F$.

Choose chains $c(F)\in C_{\dim F}(K(F);\mathbb F_2)$ with
$$\partial c(F)=\sum_{G\text{ facet of }F}c(G),$$
by induction on the dimension, starting with $c(v)=v$ for vertices. The right side is a chain in $K(F)$ of degree $\dim F-1$. For $\dim F\ge2$ it is a cycle, since each face of codimension two lies in exactly two facets. For $\dim F=1$ it is the sum of two points, a reduced cycle. So it is a boundary, and $c(F)$ exists.

Map each simplex linearly to $P$. By induction $c(F)$ represents the generator of $H_{\dim F}(F,\partial F;\mathbb F_2)$. Indeed its boundary restricts to the generator on each facet, so it is the fundamental class of $\partial F$. Hence the simplices in $c(P)$ cover the interior of $P$. They are finitely many closed sets, so they cover $P$. Independence modulo $p$ means that the index is prime to $p$.

**2 gives 1.** Let $x$ be a point in the relative interior of $F$ that is in no simplex of lattice points of $F$ of smaller dimension. Take a simplex from 2 that contains $x$. The smallest face of it containing $x$ lies in $F$ and has dimension $\dim F$. Its vertices are independent modulo $p$, so they span $L_F/pL_F$. $\square$

The chain $c(P)$ covers every generic point an odd number of times.

## 2. Consequences

**Corollary 2 (PROVED).** Let $P$ have IDP. If all simplices of lattice points of $P$ have indices that are powers of one prime, then $P$ has WUC.

For edge polytopes of graphs, where all indices are powers of two, this agrees with the known unimodular covers of normal edge polytopes.

**Corollary 3 (PROVED).** Let $P$ have IDP, $w\in kP$ integral and $p$ a prime. Then $w=\sum\lambda_iv_i$ with linearly independent lattice points $v_i$ of $P$ and $\lambda_i\ge0$ whose denominators are prime to $p$.

**Corollary 4 (PROVED).** Let $x$ be a point of an IDP polytope that is in no unimodular simplex. Then the indices of the simplices containing $x$ have greatest common divisor one. In particular two different primes occur.

So a counterexample to the covering conjecture for SBO pairs cannot come from the factor two alone, or from any single prime.

**The self-dual class.** Every point is in a simplex of odd index by Theorem 1, and in a simplex whose index is a power of two by the [earlier theorem](selfdual_REPORT.md#1-only-the-prime-two-matters). This includes the half of the [split cells](cellface_REPORT.md) left open before. It does not finish them, since the two simplices can differ.

## 3. The gap between the primes

Let $K_p(F)$ be the complex above and $K_0(F)=\bigcap_pK_p(F)$. Its members are the sets that span saturated lattices. The same proof gives

**Remark.** If $\tilde H_{\dim F-1}(K_0(F);\mathbb F_2)=0$ for every face $F$ with $\dim F\ge1$, then $P$ has WUC.

The intersection of two matroid complexes need not have this property.

**REFUTED (EXACT): one simplex for two primes.** C10P has IDP. At the point $(6,5,4,4,4)/10$ and at generic points near it, 20 simplices have index 2 and 5 have index 3, and there are no others. So both parts of Theorem 1 are visible and no simplex has index prime to 6.

## 4. Unimodular binary covers

A **unimodular binary cover** is a set of unimodular simplices that covers each generic point an odd number of times. It implies WUC. Its existence is a question of linear algebra over $\mathbb F_2$. Take all full-dimensional simplices as generators, with a relation for each set of $d+2$ points: the sum of its full-dimensional simplices is zero. Ask whether a triangulation of $P$ is in the span of the unimodular simplices.

**COMPUTER-ASSISTED, one program.** All 54 full-dimensional types of delta-matroids on four elements and all 1,684 on five that decompose in degree two have a unimodular binary cover. The program uses integer determinants. The triangulation comes from floating-point heights. Two random triangulations per type had the same volume and gave the same answer.

**CONTROL.** The program finds no such cover for C10P, and finds covers of index prime to 2, to 3 and to 5. For the tetrahedron of $M(K_4)$ with opposite pairs, which has no IDP, it finds no cover of odd index and a cover of index prime to 3. This is what Theorem 1 predicts.

**REFUTED.** Unimodular simplices do not always span **all** simplices. This fails for 4 of the 54 types on four elements, and for 796 of the 1,684 on five.

**CONJECTURE.** Intersections of two matroid base polytopes with IDP have unimodular binary covers. This would answer Question 1.

## 5. Other checks

**EXACT.** [`prime.py`](../code/prime/prime.py) shares no code with the program above. For 60 random 0/1 polytopes of dimension four with decomposition in degrees two and three, and three points in each, there was always a simplex of index prime to 2, one prime to 3 and one prime to 5. It also gives the numbers for C10P.

**REFUTED (SAMPLING).** For split cells I tried to join neighbouring cells of index two and to move away from a base $b$ that is not in the lattice of the cell. The hope was that one always leaves the region with odd index. But the sublattice can change from one cell to the next, and even indices occur ([`region.cpp`](../code/selfdual/hunt/region.cpp)). Some base gave index one at 59,159 of 64,030 points on five elements.

## 6. First unmet condition

Show that the class of $\sum c(G)$ vanishes in $K_0(F)$, for intersections of two matroid base polytopes. By C10P this needs the matroids. In the self-dual class it is enough to treat one prime, if one can stay within simplices whose index is a power of two. This leads to a smaller complex. I do not know if its part independent modulo two has the required homology. **UPDATE.** The [next report](comparable_REPORT.md) computes the homology of $K_0$ in small cases and excludes comparable pairs.

See [`code/prime`](../code/prime/README.md).
