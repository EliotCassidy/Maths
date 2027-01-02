# Dimension seven through slabs, and a larger class of matroids

**Status.** Dimension seven is **not** settled. COMPUTER-ASSISTED with two programs that share no code: 265,010 of the 806,915 [slab cases](slab_REPORT.md#2-dimension-seven) are proved, and 8 of the 35 types of slab are closed. Theorem 1, a rule that uses smaller dimensions, is PROVED. Theorem D6 has a second proof by new programs. All results here that only use IDP extend from SBO matroids to **strongly base reorderable** ones (PROVED). Question 1 remains open.

**Checked first.** The repository had the [cases](slab_REPORT.md), not a prover that works for them. The user supplied two papers. I read the introduction and the section on reorderable matroids in [Bérczi and Schwarcz](https://arxiv.org/abs/2302.01445), and the introduction, the list of results and the open problems in [Coherent Colorings of Matroids](https://arxiv.org/abs/2612.26857). The second treats covering numbers and gives nothing on independence. Of Davies and McDiarmid I have only seen the first page.

## 1. The class for which this works

Bérczi and Schwarcz call a matroid **strongly base reorderable** if for any bases $A,B$ there are bases $A',B'$ with $A'\cap B'=A\cap B$ and $A'\cup B'=A\cup B$ that have a strong ordering. They prove that the class is closed under minors, duals, direct sums, truncation and principal extension. They also prove that two such matroids on a set $E$ that is a union of $k$ bases in each have a partition of $E$ into $k$ common bases. The class contains all SBO matroids and is larger. Their example $M_\alpha$ is reorderable and not SBO.

**Theorem 0 (PROVED, from their theorems).** The common base polytope of two strongly base reorderable matroids has IDP.

*Proof.* Let $w\in kQ$ be integral. Replace each $e$ by $w_e$ parallel copies. This is a sequence of principal extensions into the flats spanned by single elements, and deletions. So both matroids stay in the class. The base polytope of one matroid has IDP, so the new ground set is a union of $k$ disjoint bases in each. By their theorem it is a union of $k$ common bases. $\square$

**Corollary.** [Theorem D6](alln_REPORT.md#1-theorem-d6), the theorems on [primes](prime_REPORT.md), the [bounds with one extra base](extra_REPORT.md) and the [slab theorem](slab_REPORT.md) use SBO only through IDP. They hold for all pairs of strongly base reorderable matroids. So a smallest failure need not be searched with the SBO bijection. It also means that these arguments do **not** use the full strength of SBO.

## 2. A rule from smaller dimensions

Let $Q\subset\{0,1\}^D$ be in the [chart](alln_REPORT.md#1-theorem-d6), with IDP, and let all faces of $Q$ of smaller dimension have WUC. Let $g\ge0$ be the form of a facet of $Q$.

**Theorem 1 (PROVED).** Let $S$ be a $D$-simplex of vertices of $Q$, $J$ a set of coordinates and $c\in\{0,1\}^J$. Each of the following implies that every point of $S$ is in a unimodular simplex.

1. $J\ne\emptyset$, exactly $D+1-|J|$ vertices of $S$ have $x_J=c$, and the others have determinant $\pm1$ in the coordinates $x_J-c$.
2. $g$ has an entry $\pm1$ outside $J$, exactly $D-|J|$ vertices of $S$ have $g=0$ and $x_J=c$, and the others have determinant $\pm1$ in the coordinates $(g,x_J-c)$.

*Proof.* Let $T$ be the vertices of $S$ with the stated values. The equations cut a face $G$ out of $Q$. They define an affine space whose dimension is $|T|-1$, and $T$ is affinely independent, so $T$ spans it. Write $x\in S$ as a part in the cone over $T$ and a rest. The first part lies in the cone over $G$, so it is in the cone over a unimodular simplex $\tau$ of $G$. The equations are part of a basis of the dual lattice. So $\tau$ and the remaining vertices of $S$ form a unimodular simplex exactly if the determinant is $\pm1$. $\square$

In dimension seven the first part alone proves 196,577 of the 744,058 classes of simplices with index above one (COMPUTER-ASSISTED, one program). In the slabs both parts together prove 248,354 of the 806,915 cases.

## 3. Results in dimension seven

A slab has a type $(m,b,h)$: all common bases have between $b$ and $b+h$ ones in a set of $m$ coordinates, and both values occur. By the [slab theorem](slab_REPORT.md#1-the-least-ratio) and Theorem D6, an uncovered point in dimension seven leads to a type with $h\ge2$, for the facet of least ratio.

**Theorem 2 (COMPUTER-ASSISTED, two programs without shared code).** Let $Q$ be the common base polytope of two matroids, with IDP and dimension seven, and suppose that $Q$ has no WUC. Then the type at any uncovered point is not one of
$$(6,1,2),\ (6,1,3),\ (6,4,2),\ (7,1,2),\ (7,1,3),\ (7,1,4),\ (7,1,5),\ (7,5,2).$$

| | Cases |
|---|---|
| All | 806,915 |
| Proved by Theorem 1 | 248,354 |
| Proved by trees | 16,656 |
| Open | 541,905 |

The checker lists the cases itself. The number agrees with the [earlier count](../code/extra/cases7.txt) by a third program, and the orbit sizes add up to the number of all pairs of a $D$-set in the facet and a top point. Close to being closed are $(5,1,2)$ with 4 of 1,242 cases open, $(6,1,4)$ with 4 of 16 and $(7,1,6)$ with its only case. An open case is one that the prover did not settle. None is known to be false.

**Second proofs.** In dimension five all 110 cases are proved with slabs alone. In dimension six a new prover for all 3,913 classes takes about 20 seconds, and the new checker accepts its certificate in two. The [earlier programs](../code/alln/README.md) share no code with either.

**CONTROL.** The checker refused all 261 damaged versions of the certificate for dimension five, each with one branch removed. C10P has IDP, and it violates the hyperplane rule: some of its 27 facets have an entry 2. Without that rule 9 of the 110 cases in dimension five stay open, of types $(3,1,2)$ and $(4,1,3)$. So the method does not prove too much.

## 4. Why more time does not help yet

**HEURISTIC.** Proofs for all classes depend on each other. I assumed a random share of the open classes and measured how many of the others were then proved, in samples of 800 and 300 classes.

| Assumed share | Dimension 6 | Dimension 7 |
|---|---|---|
| 0 | 6 % | 1 % |
| 20 % | 22 % | 2 % |
| 40 % | 56 % | 11 % |

In dimension seven each newly proved class unlocks less than one other at the start. So the proof dies out, while in dimension six it spreads. I therefore stopped that run. No small set of classes blocks the rest: 19,500 tries were blocked by 14,100 different classes.

In a slab about half of the cases are proved at once, before any reuse. But the hard types do not close with more time. A second run with other limits and about the same computing time left the same number open for five types. In dimension six the type $(5,1,4)$ had 4 of its 5 cases open after 20 seconds and still after four minutes, although they are true by Theorem D6. So I expect that better rules are needed, and not only more time.

## 5. First unmet condition

The rules treat all points of a simplex at once. The [slab theorem](slab_REPORT.md#1-the-least-ratio) gives more about the one point $x$ in question: $x-\lambda q$ stays in the cone for **every** common base $q$. The prover does not use this. Splitting the simplex by these inequalities is the next thing to try, first on the single case of type $(7,1,6)$: the seven unit vectors and the all-ones vector.

See [`code/slab7`](../code/slab7/README.md).
