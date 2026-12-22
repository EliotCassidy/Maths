# Coordinate splits, the Gijswijt–Regts class, and a search for counterexamples

This note records a second line of work, run alongside the [twin-class work](../matroids/twin_classes.md). It tries to refute Question 1 or to find a route other than peeling. It contains three exact facts and some bounded computational evidence. None of it proves or refutes the conjecture. The exact facts are internally checked and have not been reviewed by anyone else.

Throughout, $P=B(M_1)\cap B(M_2)$, $w\in kP$ is integral, and $P_i=P\cap\{x_e=i\}$ for an element $e$. For $r=w_e$ with $0<r<k$ put
$$
Q_e=rP_1\cap\big(w-(k-r)P_0\big)=\big(rP\cap(w-(k-r)P)\big)\cap\{y_e=r\}.
$$
By the [integer vertex lemma](../higher/splitting.md#an-integer-vertex-suffices), an integral vertex of $Q_e$ for some $e$ reduces $w$ to two targets of lower degree on faces, with affine independence preserved. If $w_e\in\{1,k-1\}$ such a vertex exists automatically.

## 1. Strongly base orderable pairs are not in the Gijswijt–Regts class

Gijswijt and Regts prove ICP for polytopes $P$ in which $rP\cap(w-(k-r)P)$ is box-integral for all integers $0\le r\le k$ and all integral $w$ (their Theorem 1). Their theorem for two gammoids (Theorem 11) does not use this directly. It passes through a flow polytope and a projection. One might hope that SBO pairs lie in the class anyway. **They do not, even for two transversal matroids of rank three on six elements.**

Take $E=\{a,\dots,f\}$. The rank-three matroid $M_1$ has non-bases $adf,cef$, with presentation $(abd,bce,abcf)$. The rank-three matroid $M_2$ has non-bases $ace,bcd$, with presentation $(abcd,bdf,aef)$. Both are strongly base orderable. Let $k=8$, $w=(5,3,3,5,5,3)$, $e=d$ and $r=5$. Then
$$
y=\big(\tfrac72,\tfrac32,0,5,\tfrac72,\tfrac32\big)
$$
lies in $Q_d$. The constraints tight at $y$ are $y_d=5$, $y(adf)=10$, $y(abdef)=15$, $(w-y)_c=3$, $(w-y)(ace)=6$, $(w-y)(cef)=6$, $(w-y)(abcef)=9$ and the total. They have rank six, so $y$ is a fractional vertex. Since $\{y_d=r\}$ is a box condition, $rP\cap(w-(k-r)P)$ is not box-integral.

[`verify_nonint.py`](verify_nonint.py) checks membership, the active set and its rank in rational arithmetic, and the orderability of both matroids. [`transv.py`](transv.py) finds the presentations. In random runs ([`split.py`](split.py) with z3 objectives, not saved here) about one split polytope in 200 had a fractional optimal vertex for some random objective. So any proof along Gijswijt–Regts lines needs an extended formulation, as for gammoids. No such formulation is known for nongammoids such as the Vámos matroid.

## 2. Gammoid covers fail at $AG(2,3)$

A second route would cover every target by gammoids. For each $w$, find gammoids $N_i$ with $\mathcal B(N_i)\subseteq\mathcal B(M_i)$ and $w\in kB(N_1)\cap kB(N_2)$, then apply Theorem 11. The [cover note](../cover/README.md#why-reduction-to-gammoids-is-not-enough) excludes transversal $N_i$ for $AG(2,3)$ but did not test other gammoids. This section closes that gap.

**Claim.** Let $N$ be a matroid on the points of $AG(2,3)$ with $\mathcal B(N)\subseteq\mathcal B(AG(2,3))$ and $\tfrac13\mathbf 1\in B(N)$. Then $N=AG(2,3)$. Since $AG(2,3)$ is not a gammoid, the route fails for $w=\mathbf 1$, $k=3$ and any partner $M_2$ with $\tfrac13\mathbf 1\in B(M_2)$, for example $AG(2,3)$ itself.

*Proof.* $N$ has rank three and every line of $AG(2,3)$ is dependent in $N$. The membership $\tfrac13\mathbf 1\in B(N)$ says $|U|\le 3r_N(U)$ for all $U$. So $N$ has no loops and every rank-two set has at most six points.

* *$N$ simple.* Any two points of an $N$-line lie on an affine line, and its third point is in their $N$-closure. Hence any $N$-line with three or more points contains an affine line $l$. If it contained a further point $x$, it would also contain the third point of each affine line $xy$ with $y\in l$. That gives seven points, by fact (i) of [`ag_cover.py`](ag_cover.py), contradicting the bound six. So the nontrivial $N$-lines are exactly the affine lines and $N=AG(2,3)$.
* *$N$ not simple.* Let $p,q$ be parallel and let $s$ be the third point of their affine line. The remaining six points are paired by the lines through $p$ and by the lines through $q$. For a pair $\{x,x'\}$ of either kind, $x'\in\mathrm{cl}_N\{p,x\}=\mathrm{cl}_N\{q,x\}$. By fact (ii) of [`ag_cover.py`](ag_cover.py) the two matchings form a single 6-cycle. So the rank-two flat $\mathrm{cl}_N\{p,x\}$ contains $p$, $q$ and all six other points, eight points in all. Contradiction.

Gammoids are representable over every infinite field, as contractions of transversal matroids. $AG(2,3)$ is not real-representable, by the Sylvester–Gallai theorem. $\square$

Rank three is already covered by the [rank-three draft](../matroids/rank_three.md), so this only rules out a method. It does not give a counterexample.

## 3. The weakest splitting statement, tested

The splitting lemma asks for only **one** element $e$ such that $Q_e$ has an integral vertex. The following statement would therefore imply a positive answer to Question 1, by induction on degree and face dimension, since faces of SBO pairs are SBO pairs.

> **(S)** For every SBO pair, every $k$ and every integral $w\in kP$ with a fractional coordinate, some $Q_e$ has an integral vertex.

Earlier notes refuted special choices of $e$. The [eleven-element example](../matroids/split_obstruction.md) has a uniquely lightest coordinate that fails. The new example in `data/single_failure_k12.txt` is a seven-element rank-three pair with $k=12$ and $w=(5,6,7,3,5,7,3)$. Its only failing coordinate has weight $6=k/2$. So the most balanced coordinate can also fail. In every example found, all other coordinates succeed.

| Instance | Failing coordinates | Integral vertices at the other coordinates |
|---|---|---|
| [seven elements](../matroids/split_obstruction.md#the-seven-element-example), $k=22$ and $k=66$ | $e$ only | 3 each |
| [eleven elements](../matroids/split_obstruction.md#making-the-chosen-coordinate-uniquely-lightest), $k=22$ | $e$ only | 108, 312 or 256 |
| `single_failure_k12.txt`, $k=12$ | $b$ only (weight 6) | 3 each |

These counts come from [`obstr.py`](obstr.py), [`inst.cpp`](inst.cpp) with [`make_blow.py`](make_blow.py), and [`check_target.py`](check_target.py). The enumeration of integral points is complete in each case.

### Bounded searches

All runs use exact integer arithmetic. A reported integral vertex is certified: a full rank modulo $10^9+7$ implies full rank over $\mathbb Q$. Every reported failure was rechecked in rational arithmetic with `check_target.py`. Targets are sums of $k$ common bases, so every $Q_e$ is nonempty. "Settled by a repeated base" means $r\cdot B\in Q_e$ or $(k-r)B\in w-Q_e$ for one common base $B$. This gives an integral vertex at once.

| Pairs (relabelled at random) | Program | Scope | Result |
|---|---|---|---|
| SBO, rank 3 and 4, 8 elements | `split.cpp` | 74,020 nontrivial targets, 436,674 coordinates, $4\le k\le12$ | no coordinate without an integral vertex |
| SBO, rank 3 and 4, 8 elements | `hunt.cpp` | about $7.7\times10^6$ nontrivial targets, $12\le k\le24$ | all settled; at most 9 per run needed the full test |
| 165 SBO extensions of Vámos, 9 elements | `split.cpp`, `hunt.cpp`, `hunt2.cpp` | 6,773 targets at $k\le10$; about $2.9\times10^6$ at $12\le k\le24$ | every target settled by a repeated base |
| the same | `unif.cpp` | uniform target $w=\tfrac{4k}9\mathbf 1$, $k=18,27,36$, about 660,000 pairs | every target settled by a repeated base |
| SBO, 7 to 9 elements | `climb4.cpp` | hill climbs maximizing the number of failing coordinates, about 33,000 climbs | at most **one** failing coordinate |
| loopless, non-SBO allowed, 8 elements | `climb3.cpp` and `climb4.cpp` controls | about 17,000 climbs | up to **six of seven** coordinates failing (one rank-three climb, saved as `data/control_icp_failure.txt`) |

The Vámos matroid is SBO and not a gammoid. Its extensions are nongammoids, so the pairs in rows three and four are not covered by Theorem 11. [`extend.cpp`](extend.cpp) regenerates the list `data/vamos9.txt` from `data/vamos.txt`. It enumerates modular cuts, keeps SBO extensions and removes isomorphic copies with a canonical form.

**Control.** The non-SBO target in `data/control_icp_failure.txt` has rank three on eight elements, $k=11$ and $w=(6,5,6,2,0,7,2,5)$. $M_1$ is SBO. $M_2$ is $M(K_4)$ with one point replaced by a parallel class of three elements. The integer vertex test fails at six of the seven varying coordinates. [`icp.py`](icp.py) shows that $w$ has exactly one decomposition into common bases, and that its six bases are affinely dependent. So **ICP fails exactly** at this target. This is not new in substance, because [`idp.py`](idp.py) shows that the polytope already fails IDP at $k=2$ (the familiar $M(K_4)$ obstruction). It does show that the test can detect failures, and that orderability of both matroids matters.

**Stronger statements that fail.** Some natural strengthenings of (S) are false even for SBO pairs, by the same bounded runs.

* An integer point of $Q_e$ need not have an integral vertex in its own minimal face of $Q_e$ (about 2,200 such points, at 1,200 of 264,000 coordinates tested). A proof cannot always move inside the face of a given integer split.
* Neither the lexicographic maximum of $Q_e$ nor the integral maximizer of a generic objective is always integral or a vertex. Both failed in a few cases per thousand.

### Assessment

No SBO counterexample to (S) was found. In adversarial searches no SBO target had two failing coordinates, while non-SBO controls fail almost everywhere. Direct sums give two failures, as shown below. This is bounded evidence on at most nine elements and $k\le36$. It is not a proof. By the [current reductions](../README.md), a first counterexample needs at least nine elements, rank and corank at least four, $k\ge12$ and a face of dimension at least six. The nine-element runs reach these sizes only for Vámos extensions.

**Two failing coordinates do occur, in direct sums.** Let $P=P'\times P''$ be the polytope of a direct sum of two SBO pairs, with target $(w',w'')$. For $e$ in the first factor,
$$
Q_e=Q'_e\times\big(rP''\cap(w''-(k-r)P'')\big),
$$
and the vertices of a product are the products of vertices. Take two copies of the [seven-element example](../matroids/split_obstruction.md#the-seven-element-example) with $k=22$. Both copies of $e$ fail. Every other coordinate succeeds: [`prod.py`](prod.py) finds 8, 28 and 18 integral vertices of $rP\cap(w-(k-r)P)$ for $r=7,8,11$. So the searches above, which found at most one failing coordinate, only sampled pairs that are not direct sums.

This suggests a question: **can two coordinates fail when the minimal face containing $w/k$ is not a product along a partition of the coordinates?** A coordinate strictly between $0$ and $k$ forces a second one, since $w(E)=k\rho$. So a negative answer would give (S) except at targets on product faces. It is not checked here whether such product faces can be reduced to their factors within the class of SBO pairs.

## Files and reproduction

`run.sh` compiles the C++ programs (C++17, `clang++`) and runs every exact check above. It then runs shortened versions of the random runs, about a minute each and in parallel. The Python scripts need only the standard library, except `split.py`, which is used only as a library. The [recorded output](results.txt) is from one run. Random counts vary with timing.

* `split.py`: exact rank functions, membership and vertex test (shared by the Python checks).
* `split.cpp`, `hunt.cpp`, `hunt2.cpp`, `unif.cpp`, `climb3.cpp`, `climb4.cpp`: random and adversarial searches, described in the comments at the top of each `main`. `climb3` minimizes the number of successful coordinates and `climb4` maximizes the number of failing ones. Large failures in the non-SBO controls are rare. The shortened control run in `run.sh` usually finds none, so the saved control target is checked exactly instead.
* `inst.cpp`: exhaustive count of integral points and vertices of every $Q_e$ for one instance file.
* `extend.cpp`: SBO single-element extensions up to isomorphism.
* `data/`: lists of matroids by base indicator over the $\binom n\rho$ subsets in increasing bitmask order, and the instances cited above.
