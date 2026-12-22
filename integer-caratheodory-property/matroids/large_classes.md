# Rank-three matroids plus a class of any size

**Theorem (computer-assisted draft).** Let $M_i=N_i\oplus U_{1,A_i}$ for $i=1,2$ on the same ground set, where $N_i$ is a strongly base orderable (SBO) matroid of rank three and $A_1,A_2$ are disjoint, of any sizes. Let $R$ be the set of the other elements. Suppose that $B(M_1)\cap B(M_2)$ fails affine ICP in some degree, and take a failure with the fewest elements and then with $P$ of least dimension. Then $|R|\le12$.

So for this family, affine ICP in all degrees reduces to pairs with at most twelve elements outside the two classes. The classes stay unbounded, so this is **not** a finite reduction, and the family is not settled. It extends the [two-element case](twin_classes.md), where both classes had two elements and small ground sets could be enumerated. The proof uses a relaxation that `z3` shows to be infeasible. It has been checked internally only.

## Setting

Write $q=|R|$. Here $N_1$ is a matroid on $R\cup A_2$ and $N_2$ one on $R\cup A_1$. Call the elements of $A_2$ the **special** elements of $N_1$, and those of $A_1$ the special elements of $N_2$. A common base consists of two elements $r,s\in R$, one $y\in A_1$ and one $z\in A_2$, such that $\{r,s,z\}$ is a base of $N_1$ and $\{r,s,y\}$ a base of $N_2$.

**Reduction.** Take a failure as in the theorem.

* No element has zero weight, and none is in no common base, or it could be deleted.
* No element is in every common base. Otherwise it would be the only element of its class, or an element of $R$ in every common base. Contracting it leaves a pair of SBO matroids of rank three, covered by the [rank-three draft](rank_three.md).
* No two elements are parallel in both matroids, by [gluing](simple_rank_three.md#parallel-elements-and-a-restriction-on-a-remaining-failure). In particular two special elements of $N_1$ are never parallel in $N_1$, since they are parallel in $M_2$.
* A face of $P$ given by a flat $F$ of $N_1$ replaces $N_1$ by $N_1|F\oplus N_1/F$ and stays in the family. By minimality the target is strictly inside every inequality that is not an equality on all common bases.
* **Normalization.** If a flat $F$ of $N_1$ is an equality on all common bases, then $N_1|F\oplus N_1/F$ has the same common bases. It is again SBO of rank three. Replacing $N_1$ by it changes neither $P$ nor the target, and raises the number of connected components, so after finitely many steps every flat attaining its bound is a direct summand. For a class $C$ with $w(C)=k$ this means that everything outside $C$ is a line, of weight $2k$. For a line $L$ with $w(L)=2k$ it means that everything outside $L$ is one class, of weight $k$. The same holds for $N_2$.

As in the [eight-element proof](eight_elements.md#reduction), it then suffices to find one common base that can be removed with the residual on a smaller face.

Scale so that $k=1$. Then $w(R)=2$ and $w(A_1)=w(A_2)=1$. Let $e_0,e_1$ be the two lightest elements of $R$, with $a_0=w(e_0)\le a_1=w(e_1)$. Every other element of $R$ weighs at least $a_1$, so $2>(q-1)a_1$. Suppose $q\ge13$, so that $a_1<1/6$. The argument below derives a contradiction.

## When a base can be removed

Let $B=\{e,s,y,z\}$ with $e\in\{e_0,e_1\}$. On the side of $N_1$, every rank inequality has deficiency at most one at $B$, except $w(L)\le2$ for a line $L$ missing $e$, $s$ and $z$, which has deficiency two. The amount removed is at most $w(e)$. So $B$ can be removed if, on both sides, $\{e,s,z\}$ (resp. $\{e,s,y\}$) is a base and every line missing all three has slack at least $2w(e)$.

Call a line **critical** if it weighs more than $2-2a_1$. Only lines heavier than $2-2a(e)\ge2-2a_1$ can block a base through $e$, so only critical lines block.

**Lemma.** On each side, when $6a_1\le1$:

1. two critical lines meet in a class of weight more than $1-4a_1$;
2. no three critical lines meet in one class;
3. there are at most three critical lines.

*Proof.* For two critical lines $L,L'$, $w(L\cup L')\le3$, so $w(L\cap L')>1-4a_1>0$. A nonempty intersection of two lines is a class. If three critical lines met in a class $X$, their union would weigh more than $3(2-2a_1)-2w(X)\ge4-6a_1\ge3$, since $w(X)\le1$. If there were four, then by (2) each element would lie on at most two of them. Each of the six pairwise intersections lies on exactly two, so the union would weigh at least $\sum w(L_i)-\sum_{i<j}w(L_i\cap L_j)\ge\frac12\sum w(L_i)>4-4a_1>3$. $\square$

**Which bases are blocked.** Fix a side, $e\in\{e_0,e_1\}$ and $s\in R$ not parallel to $e$. Let $J$ be the set of lines heavier than $2-2a(e)$ that miss $e$ and $s$. Let $Z_J$ be the set of special elements on every line of $J$ and not parallel to $e$. The base through $e$, $s$ and a special element $z$ is not blocked on this side exactly when $z\in Z_J$ and $z$ is off the line $es$. For the pair $(e_0,e_1)$ use $e=e_0$ and $s=e_1$: the amount removed is at most $a_0$.

## Sides with at most two critical lines

For each subset $J$ of the critical lines missing $e$, at most one line through $e$ contains $Z_J$. It is the line through $e$ and $Z_J$, when $Z_J$ is collinear with $e$. Call these lines **labelled**: there are at most $2^c$ of them, where $c$ is the number of critical lines missing $e$. Order them by the weight of the special elements on them. Every other line through $e$ is unlabelled.

Each element other than $e_0,e_1$ then has a **region**: the set of critical lines through it, its label through $e_0$ and its label through $e_1$. A label is a labelled line, "unlabelled", or "parallel to $e$". [`relax.py`](large_classes/relax.py) replaces the elements of $R$ and the special elements by the total weight of each region. It requires the following on each side.

* $w(R)=2$, and the special elements weigh $1$. A positive region of $R$ weighs at least $a_1$, and the regions of $R$ weigh at least $(q-2)a_1$ together.
* Each critical line weighs more than $2-2a_1$ and at most $2$. Two of them meet in one class of weight at most $1$. Elements parallel to $e$ lie on the same critical lines as $e$. A critical line through $e$ is a single line through $e$.
* The class of $e$ weighs at most $1$. A labelled line through $e$ weighs at most $2$, and if it is heavier than $2-2a_1$ it is a critical line through $e$. It holds a special element. It meets each critical line missing $e$ in one class. It meets each labelled line through the other named element in one class, unless the two lines coincide.
* If $e_0,e_1$ are not parallel and share no critical line, the elements known to lie on the line $e_0e_1$, together with $e_0$ and $e_1$, weigh at most $2-2a_1$.
* Elements parallel to $e$, or on the labelled line through $e$ and the other named element, are placed consistently with that line.
* No $M(K_4)$ (which is not SBO). Two labelled lines through $e$ and two critical lines missing $e$ do not cut out the six points of $M(K_4)$. Neither do two labelled lines through $e_0$ and two through $e_1$.
* Blocking. $(e,s)$ passes when some region of special elements lies on every line of $J$ and either has a label different from that of $s$ or is unlabelled. The second option is sound because an unlabelled special element of $Z_J$ shows that $Z_J$ is not collinear with $e$, so $Z_J$ has an element off the line $es$.

## Sides with three critical lines

Here the regions above are too many for the solver, so [`relax.py`](large_classes/relax.py) uses a coarser model, `tri_side`. It blocks at least as much as the true side.

By the lemma, the three critical lines $L_0,L_1,L_2$ form a triangle. Let $V_i$ be the vertex off $L_i$, a class on the two other lines. The elements are grouped by position: at $V_i$, on $L_i$ alone, off all three lines, or parallel to $e_0$ or $e_1$, separately for $R$ and for the special elements. The model has the weight of each group and requires the bounds above, with these additions.

* Normalization: $V_i$ weighs $1$ exactly when $L_i$ weighs $2$, and the class of $e$ weighs less than $1$ if $e$ is not at a vertex.
* A base through $e$ and $s$ counts as passing only if some group of special elements is certified for it. Such a group lies on every line of $J$, and it is certainly neither parallel to $e$ or $s$ nor on the line $es$. "Certainly off the line $es$" uses only the following:
  1. the group and $e$ share a critical line that misses $s$, since the line $es$ meets it only in the class of $e$;
  2. the group and $s$ share a critical line that misses $e$;
  3. $e$ and $s$ share a critical line that misses the group;
  4. the group is at $V_m$, $s$ is at $V_i$, and $e$ is off the line $V_iV_m$;
  5. $e$ is on $L_i$ alone, $s$ on $L_j$ alone with $i\ne j$, and the group is on the third line alone. An element at the point where the line $es$ meets the third line would form $M(K_4)$ with the three vertices, $e$ and $s$;
  6. two vertex groups are both available and the line $es$ is not a critical line. Such a line holds at most one vertex.
* Every other base, including every base through an element whose position is not tracked, counts as blocked. The pair $(e_0,e_1)$ is treated the same way.

## Failure and the cases

For each $s$ and each $e\in\{e_0,e_1\}$, some side must block $(e,s)$. As in the [two-element case](twin_classes.md#eleven-or-more-elements), the patterns of the two sides are coupled by a transport with the blocked weights as margins. Some side must also block the pair $(e_0,e_1)$.

Each condition holds at a failing target with $q\ge13$. On the two models, "passes" implies that the base can really be removed. So a failure gives a solution of one of the cases. A case fixes, on each side, the number $c\le3$ of critical lines, which of them pass through $e_0$ and which through $e_1$ (at most two each), and whether $e_0$ and $e_1$ are parallel. That gives 37 side cases. [`cases.py`](large_classes/cases.py) runs all 703 pairs, up to exchanging the sides, and `z3` reports every one unsatisfiable in exact rational arithmetic. $\square$

| Most critical lines on a side | Pairs of side cases | Unsatisfiable | Slowest |
|---:|---:|---:|---:|
| 0 | 3 | 3 | under 1 s |
| 1 | 33 | 33 | 2 s |
| 2 | 195 | 195 | 5 min |
| 3 | 472 | 472 | 49 s |

The model takes $q=13$. It uses $q$ only through $a_1\le1/6$ and the bound $(q-2)a_1$ on the weight of the regions, and both are weaker than for any larger $q$.

## Checks

* **Rerun.** After the last change to the model, [`run.sh`](large_classes/run.sh) ran all 703 cases again from scratch. The table records that run.
* **Controls.** Without the failure condition, the relaxation is satisfiable in every case with at most one critical line per side. Without the conditions that exclude $M(K_4)$, it admits a failure with three critical lines on one side at $q=13$. So the SBO hypothesis is used.
* **Concrete data.** [`embed.py`](large_classes/embed.py) builds random pairs of rank-three matroids with 13 to 16 elements in $R$, classes of 2 to 5 elements and no $M(K_4)$, and random targets on them. One mode concentrates targets on a triangle to produce three critical lines. Each pair is normalized first. If a flat attaining its bound is not an equality on all common bases, the target lies outside the reduction and is tested with the normalization conditions switched off. For each target, the program checks the lemma and computes regions, labels and blocked bases directly from the matroids. It then checks that the relaxation accepts them. On sides with three critical lines it also checks, element by element, that every base blocked in the matroid is blocked in the model. In the recorded run 4,470 targets were tested. 144 pairs needed normalization, and 1,175 targets had a flat attaining its bound that is not forced. 118 sides with three critical lines were checked element by element. None was rejected.
* **Errors found while testing.**
  * An early version wrongly excluded elements parallel to $e$ whose line through the other named element is unlabelled. It was corrected before the runs recorded here.
  * The bound on the line $e_0e_1$ was missing at first, and the solver found solutions that are not matroids.
  * The coarse model went through several versions. Each spurious solution was traced to a missing certificate, to the missing $M(K_4)$ rule 5, or to a missing normalization condition. Every one of them was a valid sufficient condition that had been left out, not a wrong one.

[`run.sh`](large_classes/run.sh) reproduces [the results](large_classes/results.txt).

## What remains

* **Twelve or fewer elements in $R$.** Then $a_1$ may exceed $1/6$, three critical lines can be concurrent and more than three can exist, so the lemma and the case split must be redone. The classes stay unbounded, so a direct enumeration does not apply.
* **Classes that meet.** If $A_1$ and $A_2$ share elements and have more than two elements, the reductions of the [two-element case](twin_classes.md#classes-that-meet) do not apply directly.
