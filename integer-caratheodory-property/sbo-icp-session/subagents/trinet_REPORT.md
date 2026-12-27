# Three active rank-three summands, one critical line each

## Summary

- **Theorem T3 (COMPUTER-ASSISTED).** Consider the one-sided matching problem of [TN](twonet_REPORT.md) with three arbitrary rank-three SBO port summands. In a minimal failure after its reductions, **all three summands have critical lines and at least one has two or more**. No H1 rank hypothesis is used. More generally the minimum-bit removal works when exactly three summands are active with one critical line each, regardless of the number of inactive summands.
- **PROVED.** A weighted inequality for counts on one line per summand, a description of a missing intermediate count by two parallel classes, and a contradiction by comparing their weights with the slacks of four lines. The weighted inequality has a version for arbitrary ranks in §1.
- **COMPUTER-ASSISTED.** The finite step involves 27 count vectors. Z3 and cvc5 checked the same final constraints. The geometry and the weight contradiction are proved separately below.
- **OPEN.** With three active summands the cases with several critical lines on a summand still need a removal or a different argument. This is a restriction on a minimal failure. It does not by itself prove WUC for every original target having just three critical lines, since the residual face can change the demands. General SBO pairs remain open.

## 1. A weighted inequality (PROVED)

Use [TN §§1–3](twonet_REPORT.md), including the matching graph on positive edges, simple port summands, degree equations, the minimum bit f, the normalization k ≥ 3 and the scaled point w. All edges and unused port capacities have scaled value at least one. Each summand is a group of right ports. At first allow arbitrary ranks. Use g_H = r(H)−h_H for the slack of a flat, where h_H counts the ports selected in H. Write s_H for its scaled value. A matching is eligible if f = 1.

Choose at most one flat H_i per summand and nonnegative integer weights c_i. Assume each flat K in the same summand **crossing** H_i (they meet and neither contains the other) has s_K ≥ 2. Let U minimize the weighted sum of the g_i = g_{H_i} over eligible matchings, with minimum δ. Then
```
Σ c_i s_i − δ ≥ 2 Σ c_i max(0, g_i(U)−1).                       (1)
```
For a rank-three summand with just one critical line H_i, all other long lines have scaled slack at least two by definition. A short rank-two flat has that bound from its two unused capacities. No rank-one flat crosses H_i. Thus (1) applies to any number of such summands.

**Proof.** On the entire edge polytope F = Σ c_i g_i − δ f is nonnegative, vanishing on U. By the integer representation lemma in TN §3, modulo the equations F is a sum of bits and flat slacks with nonnegative integral multiplicities. Use the chain version of the lemma. Its uncrossing and row signing are rank independent. Replacing a rank set by its closure adds the omitted degrees as individual edge bits, and closures of nested sets stay nested. Keep one copy of each term per unit of multiplicity. Every right-hand term vanishes on U.

We detail the use of potentials to avoid any assumption about integer scaling of w. Take the linear part of this identity, with the right-hand terms moved to the left, **negated**. A count on H_i now has coefficient +c_i, a right-hand flat count coefficient −1 per copy, and f has coefficient +δ on the bit, with the arc sign reversed for an omission. A right-hand bit has coefficient +1 on that bit. As in TN, put these contributions on separate subdivisions of the directed arcs, continuing from ports into their summand. All new vertices have zero balance. This is a potential difference by incidence linear algebra. Potentials can be chosen integral by fixing one zero per component, since all jumps are integral.

Place the right-hand flat copies along port arcs in decreasing inclusion order **from the summand outwards**, using a fixed order for equal sets. Insert H_i after its supersets (including equal sets) and before every other flat. Put individual bits farther out. All count arcs of H_i therefore have the same endpoints in potential values. Likewise each right-hand flat copy has the same potential interval throughout its ports, except that a flat crossing H_i can have two intervals according to membership in H_i. Indeed all earlier right-hand sets contain the whole copy. A subset of H_i lies wholly in the shifted part, and a disjoint set wholly outside it. Each copy's jump has magnitude one.

Replace the potentials by the indicator of being at least an integer level l. The resulting coefficients still pair equally with w and kU because their balances agree. Consider the δ levels in the f jump. Let P_l contain the indices whose positive count jumps cross level l. On that level the comparison gives
```
Σ_{i in P_l} (s_i − k g_i(U)) = 1−k + R_l,
```
where R_l sums the contributions from the right-hand terms. A bit contributes its scaled value on its unique level. A whole flat copy contributes s_K on its unique level. If a copy splits, each part J contributes k h_J(U)−h_J(w) on the corresponding level. These two contributions may have different signs but sum to s_K.

Call a level empty if all i in P_l have g_i(U) = 0. At most Σ_{g_i(U)>0} c_i of the δ levels are nonempty. Thus there are at least Σ c_i max(0,g_i(U)−1) empty levels. Each empty level needs R_l ≥ k−1 ≥ 2.

Here is the accounting for signed contributions. Start with the set of empty levels. While a split copy has exactly one of its two levels in the current set, pay for that level with the entire scaled slack of that copy (at least two), and delete the level and the copy. A deleted copy contributes nothing to any surviving level. At termination sum the comparisons on the remaining levels. Every split copy contributes either its entire slack or zero, and every unsplit term contributes at most its scaled value. Thus the original total scaled value of the right-hand terms pays at least two per empty level. This proves (1). ∎

## 2. Three count coordinates (COMPUTER-ASSISTED)

Return to rank three. Assume just three active summands, each with a single critical line. Put D_i = 2−s_i, so 0 < D_i < 2. Write R for the set of eligible count rows in {0,1,2}³. An eligible unit of mass dominating D suffices for removal if on its t positive matchings the row of ones and t−1 tight count rows have determinant ±1. The proof of saturation and induction on face dimension is [TN §1](twonet_REPORT.md).

Suppose there is no such removal with t ≤ 3. Then

1. all three permutations of (0,2,2) occur,
2. the maximum sum of a row is four and Σ D_i ≤ 2,
3. in at least one coordinate both zero and two occur but one never occurs.

To verify these assertions [single.py](../code/trinet/single.py) orders the demands by symmetry and uses one Boolean per row. Assert nonemptiness and the negation of the conjunction of the claimed properties. For the last property one can test “a zero but no one” because the first property already guarantees a two. Exclude every single dominating row. Use the following additional valid clauses as needed.

- On a pair whose i entries differ by one, set the weight of the larger to D_i minus the smaller entry. Forbid availability when both weights are positive and all demands hold.
- On triples solve for two weights by the two-coordinate determinant formula of TN §5, using only determinant ±1. Forbid availability if all three weights are positive and all demands hold.
- For a nonnegative integer vector c let M be the maximum of c·r on available rows. Require c·D ≤ M by fractional feasibility. For **each** available maximizing row r, (1) with δ = 2Σ c_i − M gives
  ```
  c·D ≤ M − 2 Σ_{i with r_i=0} c_i.
  ```
  A clause using a proposed M and r allows either a row with higher score, absence of r, or this inequality. The weaker fractional bound only needs the higher-score alternative. It suffices to try primitive weights with entries from zero through four.

The implementation selects clauses using rational models and verifies UNSAT on the resulting subset. The rerun took 140 satisfiable intermediate models. Both Z3 and cvc5 gave UNSAT with the same encoding. The latter was given declarations and assertions including the separated inequalities, with no learned solver facts. Counts of intermediate models can vary.

**Hand consequence.** The only eligible rows of sum four are permutations of (0,2,2). Indeed a permutation of (1,1,2) either dominates or has count one on the unique coordinate i with D_i > 1. Mix it with a permutation of (0,2,2) having two at i, giving that permutation weight D_i−1. Every other demand is at most 2−D_i. Equality holds at i with unit change. This would give a removal.

## 3. The equations at maximum sum (PROVED)

Put F = Σ g_i − 2f. It is valid and zero at all three maximum rows. Its scaled value is 4−Σ D_i < 4. In the representation of §1, none of the three critical slacks occurs because each is positive at one maximum row. There can be at most one noncritical long-line term. Use edge bits and omissions for short lines as in TN.

In fact no such line K can occur on an active summand. If it lies on an inactive summand, its count is two at every maximum and its jump is unsplit. If in an active summand, its count must be two both when the local H is missed and when H is hit twice. Therefore K meets H at a point p, absent in the first case and present in the second. Its negative unit jump on p and on K−p is at two different levels because H has a unit positive jump. Compare those two maximum matchings at the level of the p jump, using the step potentials of §1. The H counts on all three summands change by even numbers, f and all right-hand bits are fixed, but the p contribution changes by one. This is impossible.

An inactive-summand line can be treated as an unsplit term throughout the following argument. Comparing each pair of maximum matchings at every level shows that the three positive H jumps must share one level, since the two changing counts differ by +2 and −2 and all unsplit terms are fixed there. At least one of the two f levels therefore has no positive count. It costs k−1. If neither f level had a positive count, they would cost 2(k−1) ≥ 4, impossible. At the shared H level the comparison gives the identity modulo equations
```
Σ g_i = 1 + f + b₀,
```
where b₀ is the sum of right-hand terms on that level. In particular
```
k + Σ D_i ≤ 5,     scaled b₀ = 5 − k − Σ D_i < 2.
```
So b₀ consists of at most one bit. Any inactive line can only appear away from this level. No exclusion of such a line is needed. The identity holds on **all solutions of the equations**, even if a triple is dependent. Every maximum matching has b₀ = 0.

## 4. A line with no intermediate count (PROVED)

Fix a summand B where the count on H takes zero and two but never one on eligible matchings. Ignore its local base condition, retaining exactly three distinct covered ports there, eligibility, and every other condition. The possible triples form the bases of a rank-three matroid N on the B ports. Indeed between two witnesses join the alternating paths by strong orderings at every other summand as in TN §2. Flipping the path starting at any prescribed point of the first difference provides the basis exchange axiom. Both witnesses agree on f so it is preserved. Write M for the original simple rank-three summand. The common bases of M,N are precisely its eligible triples.

Choose a common base U avoiding H. For any N-nonloop a on H, at least one replacement into U by a is allowed in N, by the fundamental circuit. Every such replacement is forbidden in M, since it would give a single hit. At most one pair from U can be collinear with a, by simplicity and independence of U. Thus there is exactly one removable point i and a is N-parallel to i. Distinct such a require distinct i because a line through the complementary pair meets H at most once. Three such points would give H and the three lines through the pairs of U with six distinct intersections, excluded by SBO as in [TN §1](twonet_REPORT.md). A common base hitting H twice exists, so there are exactly two such nonloops a,b. Label U = {i,j,z} with a parallel to i and b parallel to j in N. In M the lines
```
L through a,j,z       and       R through b,i,z
```
are distinct and meet at z.

The parallel classes I of a and J of b, and the singleton {z}, exhaust the nonloops of N. To see this take a nonloop y outside H other than z. If y is independent of the pair a,b in N, then both {a,j,y} and {i,b,y} are N-bases. Avoiding a single hit forces y into L and R, impossible. If y is on the N-line of a,b but parallel to neither, then {a,y,z} and {b,y,z} are N-bases and the same contradiction follows. Thus y is in I or J. A y in I lies on R because {b,y,z} is an N-base. Likewise a y in J lies on L. With i,j,z independent this proves the description. In particular every eligible triple uses z and one member of each of I,J. The two-hit triple is {z,a,b}.

At least two ports are N-loops. One is a further point of H. Another is outside H ∪ L ∪ R. Indeed if the three lines covered the summand, any further long line would have to meet each of them in one distinct point, since it can meet each at most once. That gives the same four-line exclusion. With no further line, the extra point of H would be private, contrary to reduction. In particular at least two ports are outside L ∪ R as well.

Use scaled weights Z_B = w(z), T_B = w(N-loops) and I_B,J_B for the weights of the two classes. We have
```
Z_B ≥ 1,   T_B ≥ 2,   I_B + J_B + Z_B + T_B = 3k.
```
The slacks of the two arm lines satisfy
```
s_L, s_R ≥ 2,      s_L + s_R = k + w(outside L ∪ R) − Z_B ≥ k+2−Z_B.      (2)
```
Here only H is critical in this summand.

## 5. Charging the two class inequalities (PROVED)

For either class I or J on B the functional
```
h_I − f    or    h_J − f
```
is nonnegative on the whole matching polytope and zero at all eligible matchings. Use a fixed integer slack representation for each by TN §3. We show that **each representation must contain a long-line term from each of the other two active summands**.

Take one of them A and call the third C. Use eligible matchings U,V of maximum sum whose misses are A and B respectively. Join the alternating paths by strong orderings everywhere except at A. Flip one path bringing a point of A's critical line into U, and perform the complementary exchange in V. Such a path exists since the A counts are zero and two. Both new matchings have count one on A, keep f, and respect all base constraints except possibly at A. All common edges and common port degrees are preserved. In particular the possible extra bit in §3 stays zero. The C counts remain two by complementary exchange and the local upper bound. The equation of §3 now forces both B counts to be one. Thus neither new triple on A can be a base, by the hand consequence of §2. Each violates precisely one long-line inequality there by one, since a dependent triple in a simple rank-three matroid lies on a unique line. This line is noncritical because the critical count is one.

At B the old triples are {z,a,b} and {z,i′,j′}, with i′ in I−a and j′ in J−b. Shared z is fixed. Each new triple uses one of a,b and one of i′,j′. The combinations a,j′ and b,i′ are forbidden with z by the lines L,R, so the two new triples use a,i′ and b,j′ respectively. One misses I and the other misses J. Evaluate the class representations on these two edge vectors. The corresponding left side equals −1. All equations still hold, and the **only** negative slack is the violated line at A. The relevant representation must therefore include it. Repeating with C in place of A proves the claim. Each required line costs at least two, giving
```
I_B − 1 ≥ 4,    J_B − 1 ≥ 4,    3k ≥ 13.                           (3)
```

Now k > 4, so the extra bit of §3 would have scaled value less than one and cannot occur. Every eligible row has sum four. Hence by §2 all three summands have no intermediate count, and §§4–5 apply at each of them.

Return to the flips with A left free. At A the original triples now have the same form as at B. Their common port z_A is fixed and one point is exchanged in each direction. The two **dependent** mixed triples lie on the two different lines L_A and R_A from §4. In detail the mixed pairs a,i′ and b,j′ with z_A are independent, since L_A and R_A meet only at z_A. Dependence therefore forces the other two pairs. Thus across the two class representations at B we pay for both lines at A, and likewise both at C. From (2),
```
3k − Z_B − T_B = I_B + J_B
                 ≥ 2 + (k+2−Z_A) + (k+2−Z_C).
```
Consequently k ≥ 8 + Z_B − Z_A − Z_C. Sum the three cyclic inequalities to obtain mean(Z) ≥ 8−k. But (3) gives Z_B ≤ 3k−12 for each B. Together these imply k ≥ 5, contradicting §3. This proves T3. ∎

## 6. Verification and limits

[Reproduction instructions](../code/trinet/README.md). In addition to the 27-row test, [charges.py](../code/trinet/charges.py) checks the first and final scalar contradictions using both solvers and the local mixed triples for all 36 ordered triangles of the seven-point core. These are checks on implications, with no search over a bounded range of k or graph sizes.

**Failed approach.** The count inequalities alone leave a table with just the permutations of (0,2,2), for example with demands (7/4,1/8,1/8). For any nonnegative c a maximizing row misses an index of minimum weight, so (1) follows by summing the three slacks, whose sum is four. The demands are fractionally feasible even by mixing (2,0,2) with weight 7/8 and (0,2,2) with weight 1/8. All count differences are even. This is a failure of the abstract determinant test, and §§3–5 explain why the table cannot witness a failure in the matching problem.

**OPEN.** With several critical lines on a summand, a crossing flat in §1 can cost less than two. In §5 the two violated lines need no longer be noncritical. Thus the proof gives a new necessary condition on a minimal failure, leaving the multiple-line cases open. The graphic control violates the four-line exclusion used in §4. The ten-vertex IDP control gives no justification for the rank inequalities, potentials or strong path flips. The proof makes no deduction from IDP alone.
