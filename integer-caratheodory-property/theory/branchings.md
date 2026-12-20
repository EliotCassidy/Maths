# An integer left inverse for a packing of rooted branchings

## Statement

Let $D=(V,A)$ be a finite directed multigraph without loops. Fix a finite list of nonempty subsets $R_i\subseteq V$. Labels $i$ remain distinct even if two root sets agree. An $R_i$-branching is a spanning directed forest with indegree zero on $R_i$, indegree one elsewhere, and every vertex reachable from $R_i$. Use the columns
$$
 c(i,B)=(\mathbf e_i,\chi^B)\in\mathbb Z^{I}\times\mathbb Z^A .
$$
Here $\mathbf e_i$ is the corresponding unit vector. For $R_1=\{r\}$ and only one label, these are exactly the homogenized incidence vectors of spanning out-arborescences rooted at $r$.

**Claim.** Every real vector $(q,w)$ in the cone of these columns has a nonnegative representation whose positive columns form a matrix $C$ with an **integer left inverse**, i.e. $LC=\mathrm{Id}$ for some integer matrix $L$.

Consequently, if $(q,w)$ is integral then all the coefficients in this representation are integers. The selected columns are linearly independent. Taking $q=(k)$ and $w\in kP_r\cap\mathbb Z^A$ proves affine ICP for the rooted arborescence polytope. The support size is at most $\dim P_r+1$. This proof needs no facial dimension formula or assumption of full dimension.

The growth step is in the tradition of constructive branching-packing proofs. For comparison see [Lee and Leston-Rey, Discrete Applied Mathematics 194 (2015)](https://doi.org/10.1016/j.dam.2015.05.016) and [Leston-Rey and Lee, Mathematical Programming 159 (2016)](https://doi.org/10.1007/s10107-015-0948-4) for small-support packing bounds. The key issue addressed here is how to recover each split label by an integral linear functional of the restored columns. A uniform sharp support bound does imply the existence of independent supports by a [separate argument](short_proof.md). Here the integer left inverse gives more. No priority claim is intended.

## 1. Invariants and a growable arc

For nonempty $X\subseteq V$ let $\delta^-(X)$ denote all arcs entering $X$ from its complement. Write
$$
 h_i(X)=\mathbf1[R_i\cap X=\varnothing],\qquad
 d(X)=\sum_i q_i h_i(X),\qquad
 s(X)=w(\delta^-(X))-d(X).
$$
We prove the claim under the following necessary conditions alone.
$$
 q,w\ge0,\qquad s(X)\ge0\quad (\varnothing\ne X\subseteq V),\qquad
 s(\{v\})=0\quad(v\in V).
 \tag{1}
$$
Necessity follows because an $R_i$-branching enters every nonempty set disjoint from $R_i$ at least once, with equality in the corresponding lower bound for singletons. Discard labels of zero mass, whose coordinates may be ignored in a left inverse. Call a nonempty set tight when $s(X)=0$.

For intersecting nonempty sets $X,Y$, the entering capacity is submodular. Its submodular difference is the total capacity of arcs between $X\setminus Y$ and $Y\setminus X$ in either direction. Each $h_j$ is supermodular, with strict inequality exactly when both sets meet $R_j$ and their intersection misses it. This follows by checking which sets meet $R_j$. Thus if $X,Y$ are tight and intersect, then
$$
 0=s(X)+s(Y)\ge s(X\cap Y)+s(X\cup Y)\ge0.
$$
Both the union and the intersection are tight. Moreover every root set of positive mass meeting both sets meets their intersection, since all the submodular differences contributing to the first inequality are nonnegative.

Choose any label $i$ with $R_i\ne V$. Since $V$ is tight, there is an inclusion-minimal tight $X$ meeting $R_i$ and containing a vertex outside $R_i$. Put $Z=X\setminus R_i$. Then
$$
 w(\delta^-(Z))\ge d(Z)\ge d(X)+q_i=w(\delta^-(X))+q_i .
$$
The arcs entering $Z$ from outside $X$ contribute at most $w(\delta^-(X))$. Hence some arc $a=uv$ of positive weight goes from $X\cap R_i$ to $Z$. No tight $Y$ meeting $R_i$ can be entered by $a$. Otherwise the tight intersection $X\cap Y$ meets $R_i$, contains $v$, and omits $u$, contradicting minimality of $X$.

## 2. Split one label

For any arc $a=uv$ with $u\in R_i, v\notin R_i$, put
$$
 p=\min\big(\{q_i,w_a\}\cup
       \{s(Y): a\in\delta^-(Y),\ R_i\cap Y\ne\varnothing\}\big).
 \tag{2}
$$
The preceding choice guarantees $p>0$. For any such positive choice, subtract $p$ from $w_a$ and from $q_i$. Introduce a fresh label $*$ of mass $p$ and root set $R_*=R_i\cup\{v\}$. Keep the old label $i$ only if its remaining mass is positive.

The new demand drops by $p$ on precisely the sets containing $v$ and missing $R_i$, all of which are entered by $a$. Hence slack drops by $p$ exactly on the sets in the last part of (2) and is unchanged elsewhere. No singleton occurs there. This proves (1) for the residual instance. All old tight sets remain tight, and all old zero arc weights stay zero.

The process terminates even for real input. Whenever $p<q_i$, at least one new zero arc or new tight set appears. There are finitely many of both. Between these events, each step replaces a whole label by a label with one additional root, decreasing the nonnegative integer $\sum_j |V\setminus R_j|$. If every root set is $V$, the singleton equalities force $w=0$. The required representation then uses only labelled empty branchings, with a left inverse obtained by reading the label coordinates.

## 3. Restoring a split without losing independence

Suppose the residual instance has been represented by positive columns $c'(j,B')$ with integer left inverse $L'$. For each column with label $*$, replace that label by $i$ and adjoin $a$ to $B'$. This joins the component rooted at $v$ to the component rooted at $u$, which are distinct by the definition of a branching. It gives an $R_i$-branching. Leave all other columns alone. These restored columns with the same weights sum to the original $(q,w)$.

Write a restored column as $(z,x)$. We need an integer linear function $f(z,x)$ which equals one exactly for the columns that came from $*$, and zero for the rest. Use any attained minimum in (2).

1. If $p=q_i$, take $f=z_i$. There is no surviving old label $i$.
2. If $p=w_a$, take $f=x_a$. No positive residual column uses $a$.
3. If $p=s(Y)$ for a set in (2), take
   $$
       f(z,x)=x(\delta^-(Y))-\sum_j h_j(Y)z_j ,
   $$
   where the sum uses the **old** root sets. The residual set $Y$ is tight. Each positive residual column must attain its own lower bound on this cut because the weighted sum of its nonnegative slacks is zero. For the new and old split labels, both lower bounds are zero since $Y$ meets $R_i$. All other labels have unchanged lower bounds. Restoring $a$ adds exactly one cut entry on exactly the new-label columns. This proves the formula.

An integer linear map $M$ now recovers the residual column. Replace its arc vector by $x-f\mathbf e_a$, give the new label coordinate $f$, subtract $f$ from coordinate $i$, and drop that old coordinate if the label was removed. Thus $MC=C'$ in corresponding column order and
$$
          (L'M)C=L'C'=\mathrm{Id}.
$$
In particular no two restored positive columns coincide. Induction back to the original instance proves the claim. The map only needs to recover the specific columns selected by the recursion. There is no requirement that it work for every possible decomposition.

## 4. Consequences and edge cases

* The construction for integral input uses only minima, additions and subtractions of integers. The left inverse additionally proves saturation of each selected column lattice in its real span. In fact if $y=C\lambda$ is integral, $\lambda=Ly$ is integral without any sign restriction.
* For a single root, normalizing the first coordinate to one gives a cover by unimodular simplices in the relative lattice. To obtain a cover by full-dimensional such simplices, the finitely many lower-dimensional simplices may be discarded, since the finite union of the full-dimensional ones is closed and contains a dense subset. The stronger compatibility assertion is treated separately in [triangulation.md](triangulation.md).
* An empty feasible polytope has no positive-degree input to test. If $V=\{r\}$, the empty arborescence is the only column after homogenization. For $|V|\ge2$, the $|V|-1$ indegree equations have disjoint, nonempty supports on a feasible digraph, so the support is at most $|A|-|V|+2$. Deleting loops or zero arcs before the construction does not affect the argument.
