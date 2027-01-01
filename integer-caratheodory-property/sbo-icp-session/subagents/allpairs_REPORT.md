# Testing one point against all pairs of matroids

[Code and replay](../code/allpairs/README.md) · [Earlier evidence for the IDP conjecture](../README.md) · [Reports by topic](README.md)

**Question 1 remains open.** No counterexample and no general proof was found. This report leaves the four-exception case and works on the full question. It gives a stronger test and rules out two possible general mechanisms.

## Results

* **EXACT, example 1.** Excluding $M(K_4)$ minors does not give integer decomposition (IDP). A matroid of rank four on eight elements has no $M(K_4)$ minor, and its intersection with the partition matroid of four pairs fails IDP in degree two.
* **EXACT, example 3.** Local improvement by exchanging at most two vertices fails for strongly base orderable (SBO) pairs. There is an SBO pair, a simplex of index two and a generic point $x$ in it such that no simplex containing $x$ and sharing at least six of the eight vertices has index one. Three exchanges suffice there. Failure for one vertex was [known](../README.md).
* **SAMPLING over points, COMPUTER-ASSISTED for each point.** At 414 points with $n=9$, $r=4$, *every* SBO pair having the nine given sets as common bases covers the point by a unimodular simplex. The pairs are not sampled.
* **SAMPLING, same method.** At 538 points, 450 with $n=8$ and 88 with $n=9$, the same conclusion holds for *all* matroid pairs in which certain lattice points of $2Q$ split into two common bases. SBO is not used. The search left 36 further points with $n=9$ undecided. **UPDATE.** All 36 are now [covered](level_REPORT.md), with [certificates](../code/allpairs/certificates36.jsonl) accepted by the same checker.

**CONJECTURE (sharper form of an [earlier one](../README.md)).** If $Q=B(M_1)\cap B(M_2)$ and every lattice point of $2Q$ is a sum of two common bases, then $Q$ has a weak unimodular cover. This would answer Question 1, since SBO pairs have IDP. In the runs the condition in higher degree was never needed.

## 1. The test

Let $Q=B(M_1)\cap B(M_2)$ with both matroids of rank $r$ on $n$ elements. Choose $n$ linearly independent $r$-sets $v_1,\dots,v_n$ and a point $x=\sum x_iv_i$ with $x_i>0$. Their index is $|\det|/r$, the index in the lattice $\{w\in\mathbb Z^n: r\mid w(E)\}$. Take it larger than one.

Both matroids are unknown. There is a variable for each $r$-set in each matroid, and clauses for basis exchange. All $v_i$ are common bases. A solver proposes a pair. If a unimodular simplex of common bases contains $x$, add the clause that its vertices are not all common bases. This clause is a valid demand on a counterexample. If a hypothesis fails, add a clause that follows from it:

* for SBO, a pair $A,B$ and a family $Z$ of sets such that every bijection $A\setminus B\to B\setminus A$ produces a member of $Z$. If $A,B$ are bases then some member of $Z$ is a base;
* for splitting, a point $h\in 2Q$ and common bases whose cone contains it. If these are common bases then two common bases have sum $h$.

If the clauses become unsatisfiable, every pair of matroids with the hypothesis and with $v_1,\dots,v_n$ as common bases covers $x$. If no unimodular simplex exists for a proposed pair, the point is uncovered.

**Choice of points.** Uniformly random points are a weak test. With no $M(K_4)$ minor as the only hypothesis they gave no uncovered point among 1,473 at $n=8$, although example 1 shows that there are some. The points used here are near an integral point $\sum f_iv_i$ with $0\le f_i<1$, where a failure of splitting is visible. With them the same control finds uncovered points at 60 of 348 targets. This calibrates the test. It does not measure the chance of missing a failure for SBO pairs.

**Scope of the certificates.** Every clause at the 952 points above was checked in rational arithmetic by a program that shares no code with the search. It writes its own matroid axioms and calls a different solver, which returned unsatisfiable each time. The final unsatisfiability answer relies on that solver. No proof trace was checked. Repeated runs explored more points with the same outcome but only the 952 were checked.

## 2. Excluding $M(K_4)$ is not enough

For sparse paving partners in the [rainbow case](general_REPORT.md), IDP is equivalent to excluding suitable $M(K_4)$ minors. This does not extend. On $\{0,\dots,7\}$ take the matroid of rank four whose nonbases are

0125, 0126, 0156, 0235, 0245, 0247, 0256, 0257, 0346, 0457, 1236, 1246, 1247, 1256, 1267, 1357, 1467, 2347, 2457, 2467,

and the partition matroid of the pairs 01, 23, 45, 67. Then $(1,\dots,1)$ is half the sum of the common bases 0246, 0347, 1257, 1356, so it lies in $2Q$. The first matroid has 18 pairs of complementary bases. None of them meets every pair in one element. So $(1,\dots,1)$ is not a sum of two common bases.

The matroid is not SBO, as it must be by [Davies and McDiarmid](https://doi.org/10.1112/jlms/s2-14.1.55). For bases that differ in three elements a strong ordering always exists here, since it can fail only on an $M(K_4)$ minor ([finite check](../code/allpairs/three.py), EXACT). **Consequence.** A proof from SBO has to use strong orderings of bases that differ in at least four elements, or use IDP as a whole.

## 3. Bounded exchange is not enough

Suppose $x$ lies in a simplex of index $d>1$. A general proof could try to lower the index by exchanging a bounded number of vertices and then repeat. One exchange was known to fail. In the runs for two exchanges, 20 of 3,556 targets with $n=8$ and 6 of 535 with $n=9$ gave an SBO pair without an improvement. One pair is [certified exactly](../code/allpairs/notwo.json), with 27 common bases and index two.

In the recorded examples the weight of $x$ lies mostly on four vertices $v_1,\dots,v_4$, with $\tfrac12\sum v_i$ integral. IDP writes this point as $a+b$. The vertices $a,b$ need not lie in the span of the four, so further vertices must leave. This is the first case of a relation modulo two that does not disappear at once: with two vertices the midpoint would itself be a common base.

**OPEN.** Whether the number of exchanges is bounded at all. The [transfer report](transfer_REPORT.md) has a related obstruction to bounded dimension.

## 4. What this suggests

**UPDATE.** The [next report](level_REPORT.md) gives such a quantity when the weight is concentrated on the four vertices.

**First unmet condition for a proof.** Given a simplex of index two around $x$ and the split $\tfrac12(v_1+\dots+v_4)=a+b$, find a quantity that decreases when $a$ and $b$ are inserted, without a bound on the number of other vertices replaced. The index alone does not work.

**SBO or IDP.** The evidence here points to splitting in degree two as the relevant hypothesis. Nothing in the runs needed more from SBO.

**Controls.** $M(K_4)$ against opposite pairs is excluded by either hypothesis. It violates the minor condition, and $(1,\dots,1)\in2Q$ does not split. The C10P control has IDP but fails ICP. It is not an intersection of two matroid base polytopes, so it does not contradict the conjecture. It shows that a proof must use the matroid axioms and not only splitting.
