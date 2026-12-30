# Two free directions without a common zero vertex

## Summary

- **PROVED, Theorem 68.** Let P be any binary IDP polytope and b = (k,w) an integral target. Take nonnegative integral slacks of value at most three on b. If their common kernel on the homogeneous span of the minimal face has dimension at most two, b has an integral decomposition with affinely independent support. This removes the common zero vertex hypothesis of [Theorem 66](seven_REPORT.md) for **affine ICP**.
- **PROVED, Corollary 69.** For arbitrary SBO pairs, affine ICP holds at every target with at most **two** coordinate minority counts above three, in every degree. The result also applies to an unrestricted SBO paired block on its zero-cost face, and more generally to the cells of Theorem 60, using the kernel test there.
- **PROVED, Proposition 70.** In the new case one can obtain either independence modulo two or affinely independent support with exactly one nonzero parity relation, on a single closed component. In a failure of the stronger test a minimum-area pair must merge and its combined difference before merging must be divisible by four.
- **EXACT.** A degree-22 target on the split-rigid pair G has kernel dimension two, no common zero vertex and no proper nonempty rank slack below three. A binary IDP example exhibits an actual merger. [Replay](../code/descent/README.md) · [results](../code/descent/results.txt).
- **OPEN.** The stronger modulo-two conclusion of Theorem 66 in the full new case, saturation at denominator seven, and the general SBO conjecture. The proof uses no rank bound or numerical search. The arithmetic checks are supplementary.

## 1. Statement and preliminaries

Write v = (1,x) for a vertex x, suppressing the distinction when adding columns. Let F be the minimal face at w/k, L the real span of its homogeneous columns, and G a finite family of linear forms on L, integral on L intersected with the ambient integer lattice, nonnegative on F and satisfying g(b) ≤ 3. Define

    K = {z in L : g(z) = 0 for every g in G},    h = dim K,
    Z = {homogeneous vertices of F in K}.

**Theorem 68.** If h ≤ 2 then b is a sum of k vertices of F whose distinct homogeneous columns are linearly independent over the rationals.

It suffices by Theorem 66 to prove this when h = 2 and Z is empty. Recall that the integer decomposition property (IDP) applies in the cone over F. An integral point of this cone is a sum of vertices by IDP on P, the face condition and binarity. This includes the empty sum at zero.

Choose a decomposition maximizing the number of rows g positive on a vertex used at least three times, then the number positive on one used at least twice. Call it optimal. A **triple** on a row means that one vertex occurs three times and has value one there. It uses the whole budget. A real nonnegative representation preserving all old triples cannot create a triple on a new row. Otherwise reserve the old and new triple copies just once per vertex. The remainder is an integral cone point. IDP completes a decomposition improving the first maximum. We will use this even with nonintegral coefficients on the other vertices.

For convenience we give the graph facts from [Theorem 66, §3](seven_REPORT.md#3-slacks-up-to-three), with the opposite sign convention for differences.

1. In a parity relation, a nonempty subset of distinct columns sums to an even vector. Its half-sum decomposes by IDP. Remove one copy of each selected vertex and insert the new decomposition twice. On every row meeting the selection positively the selected total is two, so this gives coverage by a double. Rows already tripled cannot meet the selection. No row covered by a double loses such coverage. By optimality every touched row already had a double. The budget of three forces the row to meet precisely a double and a singleton, each of value one and both selected. Indeed a double outside the selection would cost at least two more, and a double inside cannot have value two.
2. On the distinct support vertices join the two ends of each such double-singleton row. Mark the vertices touched by any other row. A component having no mark is called closed. Every vertex meets some row since Z is empty. Thus every closed component has an edge. A parity relation selects whole closed components and nothing else.
3. In a closed component write A for the sum of the doubles, each taken once, and B for that of the singletons. Each side is a partition of the component's rows in the sense that it has value one on each and zero elsewhere. Put e = B − A in K. The contribution is 2A+B = 3A+e. All closed differences are real-linearly independent. Indeed given Σ t_i e_i = 0 with some t_i nonzero, replace the coefficients 2,1 on the two sides by 2−λt_i,1+λt_i. At the first zero as λ increases, the opposite side has coefficient three. This contradicts the triple observation. In particular there are at most two closed components.
4. Suppose the selected components in a parity relation have combined sums A and B. An IDP decomposition C of (A+B)/2 is a partition of their rows. Each vertex of C is active on some such row, so occurs just once and cannot touch the outside. It cannot coincide with a vertex of A, since A+2C would create a new triple. Thus the replacement leaves an optimal decomposition with doubles C and singletons A on exactly the selected rows. They form one or more closed components. Other components, including all marks outside, are unchanged. The new sum of differences is A−C = −(B−A)/2.

## 2. A single closed component already gives rational independence

**Lemma.** If Z is empty and an optimal decomposition has at most one closed component, its support is affinely independent. This lemma needs no bound on h.

**Proof.** With no closed component, use fact 2 and reduce a primitive integral dependence modulo two. With one such component, any dependence on its vertices has opposite coefficients at the ends of every edge, since only these two have positive value there. Thus a primitive integral dependence on the full support would give

    t e + Σ c_v v = 0,                                           (1)

where the sum uses only the unchanged outside vertices. By fact 2 each c_v is even and t is odd. Some c_v is nonzero since e is nonzero.

The difference e is even. Replace the whole component by fact 4. Even if it splits, the new total difference is −e/2. Hence (1) holds with this new total, t replaced by −t, and every outside coefficient divided by two. This is a genuine relation on the new support since a sum of differences assigns opposite unit coefficients on the two sides of each new component. Every outside coefficient must still be even by fact 2. Repeat on the same row set, taking **all** its current components. At each step the odd coefficient and the even outside coefficients make the new total difference even, so the parity replacement is available. A fixed nonzero outside integer cannot be divided by two indefinitely. ∎

This step separates the two goals. A parity relation on a single component does not imply a rational dependence.

## 3. Reducing the area for two closed components

Suppose every optimal decomposition has a parity relation and exactly two closed components. Choose one minimizing the absolute determinant of its two differences e₁,e₂ in a fixed basis of K. We call this the area. The choice exists by finiteness. Coordinates in the following calculations use e₁,e₂ as basis, so determinants measure **ratios** to this minimum. We do not assume that e₁,e₂ form a lattice basis.

A parity relation exists. If it uses just one component, its replacement cannot split, since the other component stays closed and at most two are possible. The area halves. Thus both components are selected. Put A = A₁+A₂, B = B₁+B₂. In particular

    (e₁+e₂)/2 and (e₁−e₂)/2 are integral.                       (2)

Use fact 4. The new decomposition on these rows is A+2C. By assumption it has two closed components. Split A into their singleton sums A'₁,A'₂, and C into their double sums C₁,C₂. Write

    w_j = C_j − A'_j,         w₁ + w₂ = (e₁+e₂)/2.

These are negatives of the new differences, which does not affect the area. Interchange the new labels so the first coordinate of w₁ is at least its second. Write

    w₁ = (u,−v),     w₂ = (1/2−u,1/2+v),     t = u+v,    s = u−v.

Interchanging both old and new labels preserves t and replaces s by 1−s. Take s ≤ 1/2. The area ratio is t/2, so t ≥ 2 by minimality. It follows that v = (t−s)/2 ≥ 3/4. The parameters need not be integers.

### 3.1 If the partition changes, a triple is feasible

Let A_ij be the group of vertices common to A_i and A'_j. Each row and column of this two by two array has a nonempty group. For real c₁,c₂ ≥ 0 take

    (b₁,b₂) = (1,1) − c₁w₁ − c₂w₂.

Give every vertex of B_i coefficient b_i, every vertex of C_j coefficient c_j, and every vertex of a nonempty A_ij coefficient 3−b_i−c_j. Coefficients on coincident vertices are added. This has the correct total because it equals

    3A + b₁e₁ + b₂e₂ + c₁w₁ + c₂w₂ = 2A+B.

No restriction is imposed by an empty group. Use the triple observation of §1.

- If A₂₁ is nonempty, set c₁ = 0 and c₂ = 1/(v+1/2). Then b₂ = 0, b₁ = t/(v+1/2) and b₁+c₂ ≤ 3, since 3(v+1/2) ≥ 3t/2+3/4 ≥ t+1. All coefficients are nonnegative and A₂₁ gets three. Thus A₂₁ is empty.
- Now A₁₁ and A₂₂ are nonempty. If u ≤ v/2, set c₁ = 2/v and c₂ = 0. Then b₂ = 3 and b₁ = 1−2u/v ≥ 0. We have b₁+c₁ ≤ 3 since u+v ≥ 1. The only possible negative coefficient would be on the empty group A₂₁. So B₂ gets three, impossible.
- Consequently u > v/2. If A₁₂ is nonempty, set c₁ = 1/u and c₂ = 0. Then b₁ = 0, b₂ = 1+v/u < 3 and c₁ < 2/v ≤ 8/3. Again all required coefficients are nonnegative and A₁₂ gets three.

Thus only the diagonal groups remain. In particular A'_i = A_i, so C_i and A_i partition exactly the same rows.

### 3.2 If the partition stays fixed, interpolate separately

For each i, every direction z in the triangle

    conv{0,e_i,w_i}

gives a feasible cone point A_i+z, by convex combination of A_i, B_i and C_i. If z is integral in the original coordinates, IDP gives a partition of the same rows. We seek two such directions z₁,z₂ with unchanged sum and smaller absolute determinant.

If s ≤ 0 take z₁ = (1/2,−1/2) and z₂ = (0,1). Integrality follows from (2). The first direction equals

    (−s/(2v)) e₁ + (1/(2v)) w₁.

The weights are nonnegative and sum to at most one since t ≥ 1. The second direction is e₂. Their area ratio is 1/2.

If 0 < s ≤ 1/2, take the positive integer l = floor(t)−1 and put

    z₁ = w₁ − l(e₁−e₂)/2,        z₂ = w₂ + l(e₁−e₂)/2.

These directions are integral by (2). The sums of the two coordinates of w₁,w₂ are s₁ = s and s₂ = 1−s. In each triangle the segment from w_i to s_i e_i keeps this sum fixed, while the coordinate in position i minus the other goes from t to s_i. Since s_i ≤ 1 ≤ t−l < 2, the displayed z_i lie on these segments. Their area ratio is (t−l)/2 < 1.

In both cases let the new partitions be P_i with sums A_i+z_i. Replace the selected part by A+2(P₁+P₂), keeping its total by the sum of directions. As in fact 4 there is no overlap with A and optimality is preserved. The two old row groups stay disjoint, each producing at least one closed component. There can be only two, so each group gives exactly one with difference −z_i. This contradicts minimality.

We have proved the existence of an optimal decomposition independent modulo two or with at most one closed component. Apply §2 to finish Theorem 68. ∎

## 4. Consequences and the parity question

**Corollary 69.** For common bases of any two SBO matroids on the same ground set, let w be integral in kQ. If at most two indices i have min(w_i,k−w_i) > 3, affine ICP holds at w. The statement is valid for arbitrary k and arbitrary rank.

**Proof.** Use the Davies–McDiarmid IDP consequence as in [Corollary 67](seven_REPORT.md#4-consequences-on-one-block-and-on-arbitrary-pairs). For every index except the exceptional ones choose its smaller literal, x_i or degree minus x_i. On their homogeneous kernel the degree determines all coordinates except the exceptions. The base-size equation Σ x_i = r times degree fixes the sum of the exceptions. This leaves at most two directions, including the degree. Apply Theorem 68. ∎

For a general binary IDP polytope without the base-size equation the same proof allows one exception. On the zero-cost face for an arbitrary SBO block A in [Theorem 60](defects_REPORT.md#2-a-necessary-and-sufficient-test-for-paired-padding), apply the criterion on the original paired intersection or in the retained bits. The two representations are related by integral affine maps with integral inverses. A high count on a retained bit corresponds to two exceptional coordinates before dropping complements. For A = M ⊕ N* one can instead use the old common-base equation and allow two exceptional retained bits. On each other cost cell the necessity argument of Theorem 60 gives a binary IDP polytope as an integral copy of a face of the SBO padded intersection. Theorem 68 applies there as well. If the chosen local targets pass, the forest coupling in Theorem 60 yields affine ICP at the combined target. These statements require no gammoid or tree presentation.

**Proposition 70.** Assume h = 2 and Z empty. There is an optimal decomposition independent modulo two or an affinely independent optimal decomposition with a one-dimensional parity kernel. If no optimal decomposition is independent modulo two, there exist optimal decompositions with two closed components. For any minimum-area such pair, neither e_i is even, e₁+e₂ is divisible by four in the ambient lattice, and every half-sum replacement of both components merges them into one. In particular any optimal two-component example with area below four in a lattice basis of K ensures independence modulo two is attainable.

**Proof.** The conclusion of §3 with facts 2 and 3 gives the first assertion. If every optimal decomposition has a parity relation, a one-component state has even nonzero difference. It must eventually split under repeated replacements, since an integral nonzero vector cannot halve forever. Thus there are two-component states. Minimize their area. A single even difference would permit a smaller area as before. Both components together are therefore selected. The argument of §3 excludes any replacement leaving two components, so each replacement merges. Its difference −(e₁+e₂)/2 has to be even. In lattice units the original determinant is then divisible by four, since adding the first column to the second preserves it. ∎

**Remaining gap.** After a merger the support is already sufficient for affine ICP by §2. For independence modulo two one must still handle a later split. Repeated halving controls the sum, but two new differences at that later split need not be measured against the original partition by §3. Also, h ≥ 3 can allow three independent closed differences. The proof does not settle these situations or provide a general WUC.

## 5. Exact illustrations and controls

**An actual merger.** Use the following nine binary vertices in seven coordinates, given by masks with the first bit least significant, in the order a through i.

    15, 71, 8, 16, 32, 112, 73, 18, 36

Take the first six coordinate slacks. The nine maximal minors of the homogeneous matrix in deletion order are 1, −1, 1, −1, 1, −1, −2, 2, −2. The unique relation up to scaling is

    a+b+c+d+e+f = 2(g+h+i).

The polytope has IDP. From any nonnegative real representation subtract as much as possible from the left side, adding the corresponding right side. A column among a through f disappears, and the remaining system has determinant of absolute value one. At degree nine, with first six counts three and last count two, all integral representations are

    2a+b+c+2d+2e+f       and       a+d+e+2g+2h+2i.

This follows from the relation, the unit coefficients on the left and nonnegativity. Both are optimal. The first six rows are independent, h = 2 and Z empty. In the first representation the edges are ab three times, ac, df and ef. In the second they are ag twice, ah, ai, dh and ei. The two components have merged and the binary rank has risen from five to six. This example tests the abstract lemma, with no assertion of a matroid presentation.

**Pair G.** Use the two lists of the [marked instance G](../code/marked/seeds.json). The replay reconstructs the bases by the supplied bounds, checks exchange and strong orderability for every unordered pair on each side, and intersects the families. They have 1,086 common bases in affine dimension twelve. Take k = 22 and

    w = (11,8,3,19,3,19,3,19,3,3,19,3,19).

The only proper nonempty subset rank slacks equal to three, taking the smaller partner rank, are the eleven literal bounds at positions 2 through 12 (zero-based, using the complement subset for lower bounds). The remaining proper nonempty slacks exceed three. In particular the target has full minimal face. The eleven forms have rank eleven on its homogeneous span, and no common vertex realizes all eleven zeros. A certificate, writing addition of homogeneous columns by mask, is

    3(7840+5544+5352+5273+5163+4267) + 5292+1198+1197+1195.

The ten distinct columns are independent modulo two. This tests the new range of the criterion. G already has a separate WUC proof by [Theorem JA](adaptive_REPORT.md).

**Controls.** The replay rechecks the [two controls of Theorem 66](seven_REPORT.md#5-examples-and-controls). The graphic K₄ pair lacks the degree-two IDP split, and its graphic partner fails strong orderability. At the degree-ten C10P obstruction every nonnegative integral slack of total at most three vanishes. The evaluation check tests even arbitrary affine rows integral on the vertices. Its kernel has dimension six. Neither control is covered by Theorem 68.
