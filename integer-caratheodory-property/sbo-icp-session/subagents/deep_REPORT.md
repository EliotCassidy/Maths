# Points far from small faces

**Status.** Theorem 1 is PROVED, for every 0/1 polytope. It uses neither SBO nor IDP. It does not settle Question 1, which remains open. The sweep in §3 is SAMPLING.

## 1. A base that can be removed

Let $P$ be a polytope with 0/1 vertices, defined by a finite set $\mathcal R$ of inequalities $f\ge0$. Each $f$ is an integral linear form on the cone over $P$, and $\mathcal R$ contains all $x_e$ and $1-x_e$. For two matroids take these and the rank slacks $\rho_i(S)-x(S)$. The **height** of $f$ at a vertex $v$ is the integer $f(v)\ge0$.

Let $p\in P$ not be a vertex. For a vertex $v$ of its minimal face put
$$m(v)=\min\{f(p): f\in\mathcal R,\ f(v)=1,\ f(p)>0\},\qquad M=\max_v m(v).$$
A fractional coordinate $e$ gives $m(v)\le\max(p_e,1-p_e)$. So $M\le h:=\min_e\max(p_e,1-p_e)<1$, over the fractional coordinates.

Call $g\in\mathcal R$ **critical** if $m(v)\,g(v)>g(p)$ for some such $v$. Then $g(v)\ge2$, by the definition of $m(v)$. Let $\mathcal C$ be the set of critical rows, and
$$T(p)=\sum_{g\in\mathcal C}\frac{g(p)}{\max(2,\lfloor g(p)/M\rfloor+1)}.$$

**Theorem 1 (PROVED).** Suppose $T(p)<1$ or $|\mathcal C|\,M\le1$. Then some vertex $v$ and $f\in\mathcal R$ satisfy $f(v)=1$ and $p=m\,v+(1-m)\,p'$ with $0<m<1$, $p'\in P$ and $f(p')=0$. If $p'$ lies in a saturated simplex of vertices, so does $p$.

*Proof.* If $m(v)g(v)\le g(p)$ for all $g\in\mathcal R$, take $m=m(v)$ and the row $f$ where the minimum is attained. The remainder is in $P$, and $f$ vanishes on it. It also vanishes on the simplex in the minimal face of $p'$, while $f(v)=1$. So adding $v$ keeps the lattice saturated.

Otherwise every $v$ in the minimal face has a row $g\in\mathcal C$ with $m(v)g(v)>g(p)$. Here $g(p)>0$, and $g(v)\ge\max(2,\lfloor g(p)/M\rfloor+1)$ as $m(v)\le M$. Write $p=\sum\mu_v v$ as a convex combination in the minimal face. Then
$$1\le\sum_v\mu_v\sum_{g\in\mathcal C}\frac{g(v)}{\max(2,\lfloor g(p)/M\rfloor+1)}=T(p).$$
In the same way $1<\sum_v\mu_v\sum_{g}M\,g(v)/g(p)=|\mathcal C|\,M$. $\square$

In both bounds $\mathcal C$ may be replaced by any subset that blocks every $v$.

**Sharpness.** For $M(K_4)$ with opposite pairs at the centre, $M=\frac12$, and the four lines have slack $\frac12$. So $T=4\cdot\frac14=1$ exactly, and no vertex can be removed.

## 2. What it says about a smallest failure

**Corollary 2 (PROVED).** Take an SBO pair where a weak unimodular cover fails, with $\dim Q$ smallest. Every uncovered point $p$ has $T(p)\ge1$ and $|\mathcal C|>1/h$. So it has at least two critical rank inequalities of height at least two, and at least three if some $p_e=\frac12$.

*Proof.* The proper faces of $Q$ come from smaller SBO pairs, so they are covered. Apply Theorem 1. $\square$

So a point is covered when it is far from all but one of the rank facets of height two or more. Here far means $g(p)\ge M\max_v g(v)$. Together with the [near-face theorem](nearface_REPORT.md), an uncovered point has no covered small face in its immediate neighbourhood, and is fairly close to several high rank facets at once.

**Relation to earlier results.** [Theorem N](peel2_REPORT.md) has the same averaging idea. It removes a base with a given weight, but need not reach a proper face. Theorem 1 always reaches one. [Theorem C1](peel_REPORT.md) already settles one critical flat. In rank three, [three competing lines](../../matroids/simple_rank_three.md) were known to be necessary.

## 3. Attack on Conjecture Peel 2*

[Conjecture Peel 2*](peel_REPORT.md) says that for SBO pairs one or two bases can always be removed in this way. It would imply WUC. It was tested here on gluings of nodes that had not been used for it.

**SAMPLING, floating point.** Annealing reduced first the number of removable single bases, then the number of removable pairs.

| Nodes | Pairs | Points | No single base |
|---|---|---|---|
| A rigid nine-element type and the dual of another | 277 | 5,299,947 | 0 |
| $X_8$, $AG(2,3)$ and their duals, $Y_8$; up to four nodes | 1,923 | 31,544,977 | 0 |
| $P_7$ and its dual, two or four nodes | 1,152 | 30,517,282 | 58,732 |
| The 12 earlier nine-element types | 428 | 8,500,964 | 0 |
| Transversal matroids on 10, 12 or 14 elements | 7,391 | 143,047,271 | 0 |

Two bases were enough at every blocked point. So no failure was found in 218,910,441 points. The same program finds failures for $M(K_4)$. The transversal gluings have dimension at most seven, so they are weak tests. The nine-element types were a third of the list.

**Observation.** Only the nodes $P_7$ gave points with no removable single base. This is not a rule: [earlier examples](peel_REPORT.md) have such points with other matroids.

**EXACT.** At 163 blocked points, recomputed with rational coordinates, no single base and some pair of bases can be removed. There $T\ge2.5$ and at least seven critical rows are needed to block. At 516 of 600 random points $T<1$.

## 4. First unmet condition

Points with $T(p)\ge1$. The bound cannot be improved for all 0/1 polytopes, because of $M(K_4)$. So a proof must use SBO when several high rank facets are close. The gap between $1$ and $2.5$ at the blocked points suggests a stronger bound for SBO pairs. This is HEURISTIC and not proved.

## 5. Checks

[`code/deep`](../code/deep/README.md) has the programs and the recorded output.
