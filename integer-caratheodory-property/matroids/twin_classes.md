# Rank-three matroids plus a two-element class

**Theorem (computer-assisted draft).** Let $M_i=N_i\oplus U_{1,A_i}$ for $i=1,2$ on the same ground set of size $n$, where $N_i$ is a strongly base orderable (SBO) matroid of rank three and $|A_i|=2$. Then $B(M_1)\cap B(M_2)$ has affine ICP in every degree, for every $n$.

For $n=9$ this settles the pairs built from two seven-element matroids of rank three, the first place in [rank four](rank_four.md#which-targets-need-more-than-one-base) where removing one base is not enough. It does not settle rank four on nine elements. Ground sets of up to ten elements are settled by an exact enumeration. Larger ones are settled by a relaxation that `z3` shows to be infeasible. The proof uses the [rank-three draft](rank_three.md) and the [eight-element draft](eight_elements.md), and like them has been checked internally only.

## Classes that meet

**Equal classes.** If $A_1=A_2$, the polytope is $P\times Q$ with $P=B(N_1)\cap B(N_2)$ and $Q$ a segment. ICP passes to products. Decompose the two parts of a target as $\sum\lambda_ip_i$ and $\sum\mu_jq_j$ with affinely independent $p_i$ and affinely independent $q_j$, where both sets of coefficients sum to $k$. The northwest-corner rule gives integers $\nu_{ij}\ge0$ with these margins whose support is a forest in the bipartite graph of indices. An affine dependence $\sum c_{ij}(p_i,q_j)=0$, $\sum c_{ij}=0$ on the support has all margins zero, by independence of the $p_i$ and of the $q_j$. Hence it vanishes on a forest.

**One common element.** Let $A_1=\{a,b\}$ and $A_2=\{a,c\}$. A common base contains exactly one of $a,b$ and exactly one of $a,c$. So it contains either $a$ alone or both $b$ and $c$, and $x_b=x_c=1-x_a$. Identify $b$ in $N_2$ with $c$ in $N_1$. Dropping $x_a$ and $x_b$ is then an affine isomorphism, preserving the lattice, onto $B(N_1)\cap B(N_2)$.

Both cases follow from the rank-three theorem, with no bound on $n$.

## Disjoint classes

Let $A_1=\{a,b\}$, $A_2=\{c,d\}$ and let $R$ be the set of the other $q=n-4$ elements. Then $N_1$ is a matroid on $R\cup\{c,d\}$ and $N_2$ one on $R\cup\{a,b\}$. A common base consists of one of $a,b$, one of $c,d$ and two elements of $R$.

**Lemma.** The common bases depend only on the four contractions $N_1/c$, $N_1/d$, $N_2/a$, $N_2/b$ restricted to $R$. The set $\{r,s,y,z\}$ with $r,s\in R$, $y\in A_1$, $z\in A_2$ is a common base exactly when $r,s$ are independent in $N_1/z$ and in $N_2/y$.

So each side only records, for each element of $R$, its line through one special element and its line through the other. The elements sit in a grid. An element may also be parallel to a special element, or lie on the line spanned by both. An element parallel to both, or a loop, is in no common base and can be deleted.

If two lines through $c$ and two lines through $d$ meet in four points of $R$, these points with $c$ and $d$ form $M(K_4)$, which is not SBO. The check admits every grid without this pattern. This is a necessary condition for SBO, so it may include further pairs, which does no harm.

**Inequalities.** Suppose $w(R)=2k$ and $w(A_1)=w(A_2)=k$. For $z\in\{c,d\}$ let $P_z$ be the set of elements of $R$ parallel to $z$. After the deletions above, the rank inequalities of $M_1$ follow from $w\ge0$ and these.

* $w(K)\le k$ for each set $K$ of elements in the same grid position, and for the set of all elements of $R$ on the line $cd$.
* $w(P_z)+w_z\le k$.
* $w(L)+w_z\le2k$ for each line $L\cup\{z\}$ through $z$ other than $cd$, where $L\supseteq P_z$.

To see this, take a flat of $N_1$ of rank one or two. A line avoiding $c$ and $d$ has weight at most $w(R)=2k$. For the line $cd$ the inequality is the second half of the first item. The remaining flats are listed. If $c$ and $d$ are parallel, a line through them has weight $w(K)+k\le2k$ for a set $K$ in one grid position. The same holds for $M_2$.

**Reduction.** Suppose some pair fails. Take one with $n$ minimal and then with $P$ of least dimension.

* If an element is in no common base, delete it. If it is one of $a,b,c,d$, its partner is in every common base.
* If an element is in every common base, contract it. This leaves a pair of rank three.
* A face of $P$ given by a flat $F$ of $N_1$ replaces $N_1$ by $N_1|F\oplus N_1/F$ and stays in the family. By minimality the target is therefore strictly inside every inequality that is not an equality on all common bases.

As in the [eight-element proof](eight_elements.md#reduction), it is enough that every such rational point admits a removal ending on a smaller face, of one base or of two bases with a unimodular slack matrix. [`grid.cpp`](twin_classes/grid.cpp) proves this by exact branching for every pair of grids, up to permuting $R$, exchanging $c$ with $d$ and exchanging $a$ with $b$.

| $n$ | Pairs of grids | With an unused or forced element | Covered | Needing two bases | Not covered |
|---:|---:|---:|---:|---:|---:|
| 8 | 32,208 | 19,226 | 12,982 | 0 | 0 |
| 9 | 896,400 | 283,122 | 613,278 | 5 | 0 |
| 10 | 33,319,720 | 4,923,041 | 28,396,679 | 0 | 0 |

Smaller $n$ is covered by the eight-element theorem.

## Eleven or more elements

Let $n\ge11$, so $q\ge7$, and take a target $w$ as in the reduction. Let $e_0,e_1$ be the two lightest elements of $R$, with $w(e_0)\le w(e_1)$. It is enough to show that some common base through $e_0$ or $e_1$ can be removed.

**When a base can be removed.** Let $B=\{e,s,y,z\}$ with $e\in\{e_0,e_1\}$, $s\in R$, $y\in A_1$ and $z\in A_2$, and let $z'$ be the other element of $A_2$. At $B$ every inequality of $M_1$ listed above has deficiency at most one, with one exception. The inequality $w(L)+w_{z'}\le2k$ of a line $L\cup\{z'\}$ missing $e$ and $s$ has deficiency two. The amount removed is at most $w(e)$ and at most $w_z$. So $B$ can be removed if, on both sides, each such line has slack at least $2\min(w(e),w_z)$. Call a line with smaller slack **critical**. It blocks $B$.

**At most five further critical lines.** A critical line through $z'$ has slack below $2w(e_1)$. Suppose $m$ such lines avoid $e_0$ and $e_1$. Write $G=w_{z'}$ and $p=w(P_{z'})$. Their sets $L\setminus P_{z'}$ are disjoint subsets of $R\setminus P_{z'}$, and each weighs more than $2k-G-p-2w(e_1)$. Hence $m(2k-G-p-2w(e_1))<2k-p$. With $p\le k-G$ this gives $m(k-2w(e_1))<k+G<2k$. All elements of $R$ other than $e_0$ weigh at least $w(e_1)$, so $2k>(q-1)w(e_1)\ge6w(e_1)$. Hence $k-2w(e_1)>k/3$ and $m\le5$.

**Relaxation.** Keep $e_0$ and $e_1$, and replace the other elements of $R$ by the total weight of each region. On each side a region is a pair of lines, one through each special element. Each line is labelled in one of six ways:

* the line through $e_0$;
* the line through $e_1$;
* one of at most five further critical lines;
* all other lines, lumped together;
* parallel to the special element;
* the line through both special elements.

The unknowns are the weights of $e_0$ and $e_1$, of the special elements and of the regions, together with the positions of $e_0$ and $e_1$. [`general.py`](twin_classes/general.py) requires the following.

* $k=1$ and $w(R)=2$. A region of positive weight weighs at least $w(e_1)$, and the regions weigh at least $(q-2)\,w(e_1)$ together.
* The inequalities listed above, for the classes and for the labelled lines, and the slack bound that makes a line critical.
* No $M(K_4)$ pattern among labelled lines.
* Failure. For each further element $s$ of $R$ and each $e\in\{e_0,e_1\}$, some side blocks the base through $e$ and $s$. Some side also blocks the base through $e_0$ and $e_1$.

On each side the region of $s$ decides for which of $e_0,e_1$ that side blocks. For subsets $u,v$ of $\{e_0,e_1\}$, let $y_{u,v}\ge0$ be the weight of the elements blocked for $u$ on the first side and for $v$ on the second. The failure condition requires that $y$ has the region weights as margins and lives on pairs with $u\cup v=\{e_0,e_1\}$.

Every condition holds at a failing target, so a failure with $n\ge11$ gives a solution with $q=7$. [`general_cases.py`](twin_classes/general_cases.py) splits the relaxation into 190 cases by the positions of $e_0$ and $e_1$ on both sides, up to exchanging the sides. `z3` reports every case unsatisfiable in exact rational arithmetic. $\square$

The relaxation is not trivially inconsistent. It becomes satisfiable for $q=6$, and for $q=12$ without the $M(K_4)$ condition.

## Where two bases are needed

All five exceptions have nine elements and appear in the [output](twin_classes/results.txt). They have the same grid on one side. With rows for the lines through $c$ and columns for the lines through $d$, its five points are

$$(1,1),\ (1,2),\ (2,1),\ (2,3),\ (3,2).$$

On **ten or more** elements one base always suffices: on ten by the exact check, and on eleven or more by the argument above. So in this family two bases are needed only on nine elements.

## Checks

* **Control.** Admitting the $M(K_4)$ pattern leaves 17 pairs on eight elements unresolved, as it must.
* **Audit.** [`audit.py`](twin_classes/audit.py) uses `z3` and none of the code above. On random pairs of actual nine-element matroids it confirms the lemma, and on a tenth of them the list of inequalities. On random pairs of grids on nine to eleven elements it decides whether one base can always be removed. Every pair where this fails must be one of the five exceptions up to symmetry, and this held in every run. It also confirms that each of the five exceptions has a target with no removable single base.
* **Bound on critical lines.** [`general_bound.py`](twin_classes/general_bound.py) confirms within the relaxation that a sixth further critical line is impossible.
* **Exact decisions.** [`general_decide.py`](twin_classes/general_decide.py) takes random concrete pairs of grids with 5 to 9 elements in $R$. For each it decides exactly whether some target admits no removable base through $e_0$ or $e_1$. For 7 to 9 elements the argument requires that none does, and none did. The counts are in the [results](twin_classes/results.txt).
* **Concrete data.** [`general_embed.py`](twin_classes/general_embed.py) builds random targets on pairs with 7 to 13 elements in $R$ and finds a removable base through $e_0$ or $e_1$ each time. For a sample of them it also checks that the concrete weights satisfy the relaxation. This tests the encoding. Few of these targets had further critical lines, so that part of the encoding is tested less.
* **Corrected error.** An earlier version skipped pairs for which some inequality is an equality on all common bases. This was found while following up the audit. These pairs are now included.

[`run.sh`](twin_classes/run.sh) reproduces [the results](twin_classes/results.txt).
