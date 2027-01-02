# Points far from small faces

**Status.** Theorem 1 is PROVED, for every 0/1 polytope. It uses neither SBO nor IDP. Theorem 4 makes its bound strict for two matroids with IDP, and is PROVED. Together they do not settle Question 1, which remains open. The sweeps in §3 and §5 are SAMPLING.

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

**EXACT.** At 163 blocked points, recomputed with rational coordinates, no single base and some pair of bases can be removed. See §5 for the sum at these points. At 516 of 600 random points $T<1$.

## 4. The bound is strict for IDP pairs

Two improvements of Theorem 1. The first holds for every 0/1 polytope.

**Proposition 3 (PROVED).** Let $v^*$ be the rounding of $p$ to the nearest integers. If $p$ is a convex combination of vertices other than $v^*$, Theorem 1 holds with $M$ replaced by $\frac12$, using only the rows that block those vertices. So at least three critical rows are needed at such a point.

*Proof.* If $m(v)>\frac12$, every fractional coordinate has a literal above $\frac12$ that is 1 at $v$. So $v=v^*$. Use a convex combination without $v^*$ in the proof of Theorem 1. All its vertices have $m(v)\le\frac12$. Blocking gives $|\mathcal C|\cdot\frac12>1$. $\square$

For the second, let $M_1,M_2$ be matroids and $\Phi$ the minimal face of $p$ in $Q$. Take a maximal chain $\mathcal T_i$ of sets that are tight on $\Phi$ in $M_i$. Call $S$ **nested** if it lies between two consecutive members of $\mathcal T_i$. Let $\mathcal R$ consist of the coordinates and the slacks of nested sets.

*These rows define $\Phi$ in its affine hull.* For any $S$ let $S_j=(S\cap T_j)\cup T_{j-1}$. Submodularity gives $\rho(S)-x(S)\ge\sum_j(\rho(S_j)-x(S_j))$ on the affine hull. So Theorem 1 applies with $\mathcal R$.

**Theorem 4 (PROVED).** Let $Q$ have IDP, in particular let the pair be SBO. If no base can be removed at $p$ as in Theorem 1, then $T(p)>1$ for every set $\mathcal C\subseteq\mathcal R$ of rows that blocks every base of $\Phi$.

*Proof.* Write $n_g=\max(2,\lfloor g(p)/M\rfloor+1)$ and $L=\sum_{g\in\mathcal C}g/n_g$. Every vertex $v$ of $\Phi$ is blocked, so $L(v)\ge1$. Suppose $T(p)=L(p)=1$. As $p$ is in the relative interior, it is a convex combination with positive weight on every vertex of $\Phi$. So $L=1$ at all of them. At each vertex one $g\in\mathcal C$ has $g(v)=n_g$ and the others vanish. Hence every $g\in\mathcal C$ takes only the values $0$ and $n_g$ on vertices. By IDP every integral point of a multiple of $\Phi$ is a sum of vertices. So $g$ is a multiple of $n_g\ge2$ there.

Now take $g=\rho(S)-x(S)$ in $\mathcal C$, with $S$ nested in $\mathcal T_1$, say. It is not constant on $\Phi$, since $g(p)<m(v)g(v)<g(v)$ for some $v$. The affine hull of $\Phi$ is given by fixed coordinates and the equations of $\mathcal T_1$ and $\mathcal T_2$. Here $\mathcal T_1\cup\{S\}$ and $\mathcal T_2$ are chains, so with unit rows the matrix is totally unimodular. The row of $S$ is not in the span of the others. So there is an integral $d$ on which all the others vanish and $d(S)=1$. Let $K$ be a large integer with $Kp_0$ integral, for a rational $p_0$ in the relative interior of $\Phi$. Then $Kp_0$ and $Kp_0+d$ are integral points of $K\Phi$, and $g$ differs by one between them. This is a contradiction. $\square$

The same argument shows that for each $g\in\mathcal C$ some vertex has $n_g\nmid g(v)$, so $L(v)\ge1+1/n_g$ there.

**What is used.** IDP and the matroid rows. $M(K_4)$ with opposite pairs has $T=1$ and is not IDP, so it is exactly the case that is excluded. SBO is used only through IDP.

**Corollary 5 (PROVED).** In Corollary 2 the bound becomes $T(p)>1$, with nested rows.

The theorem gives no fixed gap above 1. So it does not show that a base can always be removed, and it should not: there are SBO points where none can.

## 5. How small can the sum be?

**SAMPLING, floating point.** Annealing now reduced the sum at blocked points. It visited 2,721,473 blocked points among 122,620,364 points, on gluings of $P_7$, $P_7^*$ and $U_{2,4}$ and on random choices from the 1,267 [hard pairs](peel_REPORT.md).

**EXACT.** At 191 blocked points the sum over a blocking set is recomputed: 163 from §3, the 20 best from this search, and 8 [earlier points](convt_REPORT.md) on 14 elements. The smallest value is $\frac{491369}{200000}\approx2.457$. This corrects the value 2.5 suggested in an earlier version. On the $P_7$ pair with the value $\frac52$, $L=\frac52$ at every base.

A MILP solver in floating point proposed each blocking set. That it blocks is checked exactly, but not that its sum is the least possible. The solver also found that at least seven rows are needed at each of these points, against four for $M(K_4)$.

**CONJECTURE 6.** For SBO pairs, $T(p)\ge2$ at every point where no base can be removed, for every blocking set of nested rows.

A natural proof would show $L\ge2$ at every base. That is false. At one of the points on 14 elements the least value of $L$ is $\frac32$ for the chosen set.

## 6. First unmet condition

A fixed gap above 1 for SBO pairs, and then a use for it. Conjecture 6 alone would not prove the cover. It would say that blocking needs at least five high rank facets, by Theorem 1 with $M=\frac12$. The step that removes two bases at such points is still [Conjecture Peel 2*](peel_REPORT.md).

## 7. Checks

[`code/deep`](../code/deep/README.md) has the programs and the recorded output.
