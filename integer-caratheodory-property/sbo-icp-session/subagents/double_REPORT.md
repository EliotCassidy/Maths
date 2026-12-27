# Four critical lines in three summands

## Summary

- **Theorem T4 (COMPUTER-ASSISTED).** Consider a minimal failure with three rank-three SBO port summands on one side of an arbitrary matching graph, as in [T3](trinet_REPORT.md). If there are exactly four critical lines, two lie in one summand. The two **single-line** demands must sum to **strictly less than two**. Equivalently their two scaled slacks sum to more than two. No H1 rank bounds are assumed.
- **PROVED.** A refinement of the weighted inequality when one other critical line crosses a distinguished line. Also, for any number of summands, if a critical line is missed but never hit once by eligible matchings, every other critical line in that summand has a fixed positive count on eligible matchings.
- **OPEN.** The smaller-sum case, more than four critical lines and general SBO pairs. The proof gives a minimum-bit removal in the stated regime. A single such step does not ensure the next point is in the same regime.

## 1. Setting

Use [TN §§1–3](twonet_REPORT.md) and [T3 §1](trinet_REPORT.md). In a minimal failure with three summands, T3 shows all three are active and at least one has multiple critical lines. Suppose there are four in total. The following removal step also allows other inactive summands. Use indices 0,1 for the critical pair on one summand and 2,3 for the single critical lines. Write h_i for their matching counts, g_i = 2−h_i and s_i for their slacks at the scaled point (k,w), k ≥ 3. Put D_i = 2−s_i. All D_i are in (0,2), and D_0+D_1 ≤ 1. A matching with the chosen minimum bit f equal to one is eligible. We assume
```
D_2 + D_3 ≥ 2
```
and prove a removal of one unit of eligible mass with the determinant condition of TN §1. This will give T4 by induction on a smaller face.

## 2. Conditions on eligible rows (PROVED)

Let R be the set of eligible count rows. No row starts with (0,0) by the two outside points calculation of TN §2. Use also its path flip for rows starting (0,2),(2,0), in either order. The mixed row has one in the first position and at least one in the second, retaining the opposite count bounds there.

**A line never reaching two.** Suppose some row misses i and no row hits i twice. Fractional feasibility gives a hit. Then g_i−f is nonnegative on the polytope, with minimum zero, and scaled value 1−D_i < 1. Its representation from TN §3 can only use critical slacks of cost less than one, hence among indices 2,3. At the missing row the value is one. By integral multiplicities some such j has count one there, and 2−D_j ≤ 1−D_i.

**Weights.** For nonnegative integer c let M be the maximum score c·r on R, δ = 2Σ c_i−M, and
```
F = Σ c_i g_i − δ f,     G = M − c·D.
```
F is nonnegative on the polytope. Its scaled value is G. Write it modulo equations as a sum of bits and long-line slacks by TN §3. Every term vanishes on all maximizing eligible matchings. In particular G ≥ 0. If G < 2 and G is strictly smaller than s_i for each i with count two on every maximizing row, only bits occur. A bit costs at least one and takes value at most one. Thus M−c·r ≤ G for **every** eligible row r in this case.

### A crossing line with smaller slack

Now take at most one positive c_i in the first pair and put
```
m = max { Σ_{i with r_i=0} c_i : r in R, c·r = M }.
```
If m = 0 we need only G ≥ 0. Otherwise T3 §1 gives G ≥ 2m unless a cheaper crossing copy can occur in the representation. The only possible such copy is the other critical line K in the first pair when one line H there has positive weight. Moreover K must have count two on every maximizing row. In this exceptional case let s = s_K, so 1 < s < 2.

We always have G ≥ ms. Indeed take a maximizing row attaining m. In the proof of T3 §1 there are at least m empty levels. In the deletion procedure a split copy pays at least s for a deleted level. Each surviving level still requires at least k−1 ≥ 2 in aggregate. More precisely, if
```
G < 2 + (m−1)s,                                                     (1)
```
then all empty levels were deleted using copies of K and **no other split copy occurs anywhere**. A surviving level or a deletion using another crossing line would pay at least two in place of s. An unused copy of another crossing line costs at least two in addition to the payments. These alternatives contradict (1). In particular there is at least one K copy.

Here is an extra test under (1). Let p = H ∩ K. There must exist a subset P of the positive-weight indices among 2,3 such that the intervals
```
[ Σ_{i in P} r_i + 1{r_H=2},   Σ_{i in P} r_i + 1{r_H>0} ]
```
have a common point over all maximizing rows.

To see this, use the level potentials from T3 §1. The chain representation has at most one distinct long line per summand on the right, since two comparable rank-two sets have the same closure. Put the positive H jump immediately next to the summand of potential α and the negative jumps of the q copies of K farther out on the port arcs. At level α+q the contribution is −1 on K−p, zero at p because the H jump shifts its q negative steps down by c_H, and zero on H−p. Other unsplit right-hand terms and f agree on every maximizing matching. The single-line positive jumps present on that level give a subset P as claimed. Thus Σ_{i in P} h_i − h_{K−p} is constant on these matchings. Since h_K = 2, this says that Σ_{i in P} h_i plus the bit at p is constant. That bit must be one if h_H = 2, since two double hits in a triple must overlap. It is zero if h_H = 0. This proves the interval test.

## 3. Finite step (COMPUTER-ASSISTED)

[four.py](../code/double/four.py) uses 72 Booleans for possible eligible rows, with D_0 ≥ D_1 and D_2 ≥ D_3 by symmetry. It asserts the bounds in §1, nonemptiness, the path implications and the never-reaching-two condition in §2. It excludes single, two-row and three-row removals exactly as in [T3 §2](trinet_REPORT.md), now with four domination inequalities. It uses primitive c with entries from zero through three for §2, selecting clauses by exact rational models.

For clarity, these are the conditions under which a separated clause must apply in **any subsequent model**.

- To certify a proposed score upper bound M use absence of higher rows. This already implies c·D ≤ M.
- For the bits-only test retain the upper bound, a row of score at most the proposed minimum, and maximizing witnesses below two for each index excluded from the list of potentially tight lines. Require G < 2 and G < s_i on the retained list before using the bit bound. The witnesses below two certify attainment of M. If the list includes all four indices, a maximizing row is (2,2,2,2), already excluded as a single solution.
- For the lower bound on G retain the upper bound and a maximizing row missing weight at least m. To require 2m when K exists but is not always tight, retain also a maximizing witness missing the double hit on K. The weaker bound ms needs no such witness.
- For a failed interval test retain the upper bound and **all** the maximizing rows used to fail it. More maximizing rows cannot restore a common point. If an additional maximizing row prevents the use of K then G ≥ 2m already.

**Verification.** Z3 reached UNSAT after 370 intermediate models. cvc5 also returned UNSAT on the final declarations and assertions including all separated clauses. Two solvers share an encoding. See the [reproduction instructions](../code/double/README.md). Thus no failure of the stated removal can supply such a table. By the determinant and residual-face argument of TN §1 this proves T4. ∎

## 4. A separate restriction on a missing intermediate count (PROVED)

This argument holds for any number of active rank-three summands and is independent of the solver. Suppose H is missed but never hit once among eligible matchings. By fractional feasibility it is also hit twice. Use [T3 §4](trinet_REPORT.md), which uses only this property and local geometry. In particular the matroid N after freeing the chosen summand and imposing f has at least two loops, with loop set T, and has two nonloops a,b on H. Its nonloops comprise the classes I,J of a,b and a coloop z. Every eligible triple is either {a,b,z} or {i,j,z} with i in I−a and j in J−b. In the original matroid j lies on the line a,z and i on the line b,z.

In fact w(T) ≤ k−1. Every eligible matching avoids T. From any ineligible matching compare to an eligible one and join the alternating paths by strong orderings at the other summands. Flip the component containing the change in f. For an omitted port use the component of that endpoint. This gives a witness for N, since other summands remain bases and at the chosen summand at most one port is replaced. Thus the original matching used at most one loop of N. Averaging proves the bound.

Any other critical line K meets H at a point p of weight greater than k−2 by [R §2](multi_REPORT.md). So p cannot be an N-loop since there would be another loop of weight at least one. Say p = a. If z is in K, then K is the line a,z, and both kinds of triple hit K twice. If z is outside K, then every j in J−b avoids K because it is on the different line a,z. An eligible triple missing H cannot miss K, so it hits K exactly once, as does {a,b,z}. This proves the fixed positive count claim.

## 5. Excluding a surviving table

**EXACT diagnostic.** Earlier runs without the interval test left abstract tables. Replacing the sum condition in four.py by D_2 + D_3 < 2 produced a candidate after 87 intermediate models. Its demands were (1/2,1/2,17/16,1/16) and its rows 0222, 1202, 2200, 2220. For example equal mass on 0222 and 2220 dominates these demands. No single row works, and the gap in the last count prevents using it for a unit change. The tests in the script alone leave this table. It cannot be realized, by the following stronger argument.

**PROVED.** In the four-line setting, project to one of the paired lines H, then a single line S, then the other single line T. Suppose the sum of these three demands exceeds one, and their maximum eligible count sum is four. The three projected rows
```
022,   220,   200
```
cannot all occur. The displayed four-row table has just this pattern on indices 0,2,3.

Take F = g_H + g_S + g_T − 2f. It is valid, zero on the first two witnesses and two on the third. Its scaled cost is less than three. Use the representation and step comparisons of T3 §1. The H and T slacks cannot occur on the right, since each is positive at one zero.

First, the other line K on the H summand cannot occur. More generally no different long line at H or T can occur. Such a line must be tight in both zeros and thus its intersection point with the distinguished line changes by one. At most one of the H and T summands could have such a term, since only K could cost less than two and it costs more than one. The chain gives just one distinct right-hand long line per summand. With q copies of that term, at the top negative level only the part off the intersection contributes, changing by one. The positive counts all change by even numbers. Any unsplit terms are fixed at both zeros. A split term at S cannot intervene here, since it would be another line costing at least two. This contradicts parity.

If g_S itself occurs, subtract one copy. Then g_H + g_T − 2f has a nonnegative representation costing less than two. Only unsplit terms remain. Comparing the zeros shows H and T have the same unit level. One f level therefore has no positive counts, requiring cost k−1 ≥ 2, impossible.

All remaining terms cost at least one, and a long line costs at least two. To attain value two at 200 with total scaled cost below three there are either two bits changing from zero to one or one line dropping from two hits to zero. A line at S different from S would share a point with S at 022 and lose that point as well as one other point by 200. Its two unit changes are on different levels. In detail the comparisons of 022 with 220 first identify the H and T levels, since S and that other line both hit twice and their intersection is selected at both zeros. The changes on H,T thus cancel between 022 and 200 as well. A drop of two on S at a single level cannot be balanced by two separate unit changes. This excludes the split case at S.

Thus only unsplit terms remain. Again H and T have a common level, and the change from 022 to 200 forces all right-hand terms to be on the S level, because the two units changing there must be matched and each right-hand change has the same sign. Pick an f level different from the S level. Comparing w with k times the 022 witness there gives either 0 = 1−k if the common H,T level is absent, or s_H+s_T = 1+k if it is present. Both are impossible since k ≥ 3 and both slacks are below two. ∎

[levels.py](../code/double/levels.py) checks the parity and split-line comparisons and rechecks the final inequalities with both solvers. For the parity test only q = 1,2 are possible by the cost bound. With the distinguished level at zero all other levels outside the finite support of the shifted copies are equivalent. The proof does not exclude every abstract table below the demand threshold.

**Controls.** The graphic control violates the four-line exclusion in the local flip. The ten-vertex IDP control has no corresponding derivation of the matching equations and rank-slack representation. General SBO pairs remain unresolved.
