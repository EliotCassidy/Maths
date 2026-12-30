# Partition sums on a cycle of intact replacements

## Summary

- **PROVED, Lemma 77.** In any kernel dimension, a cycle that keeps all closed row groups intact must change at least two of their unordered pairs of partition sums in a single step. Groups whose partition sums are collinear can be removed by projection, with a precise prohibition on triples in the quotient.
- **COMPUTER-ASSISTED, Theorem 78.** In the no-common-zero case of [Lemma 74](orbit_REPORT.md), a failure in kernel dimension three cannot have an intact replacement cycle on three groups with **at most ten distinct partition sums** across the groups. There is no bound on degree, rank, length of the cycle or number of rows. Any such cycle in a failure has period at least five. At period five there must be at least twelve individual group selections.
- **COMPUTER-ASSISTED, Corollary 79.** In any dimension h, an intact cycle on h closed groups needs at least 2h+4 distinct partition sums. There is also a test in terms of all available partitions of fixed row sets, without specifying a cycle in advance.
- **EXACT.** [Replay](../code/intact/README.md) and [output](../code/intact/results.txt). The proof uses integer linear algebra, nonnegative representations, strict linear inequalities and the lattice obstruction from the unchanged outside columns. It uses no numerical solver.
- **OPEN.** Intact cycles with more partition sums, changes to the row groups, the common-zero case and the general SBO conjecture. This does not improve the unconditional degree bound of eleven or prove WUC.

## 1. The setting and the cycle

Use the notation and optimization of [Theorems 71–73, §1](line_REPORT.md#1-optimal-decompositions). Take a binary IDP polytope, an integral target on the cone over its minimal face F, and nonnegative integral slacks of total value at most three. On the homogeneous span of F let K be their common kernel of dimension h. No vertex of F is in K. Optimize the numbers of rows covered by triples, budget-two rows covered by doubles and all rows covered by doubles, in that order. We use only the following consequences, which also hold after unit removal.

* A closed group is a connected unmarked component of the graph of double-singleton rows. Group i has a sum A_i of its double vertices taken once and a sum B_i of its singletons. Both are **partitions** of its rows, meaning sums of homogeneous vertices with these rows equal to one and all other rows zero. Call the vectors themselves partition sums. Different decompositions of the same vector count just once. Nonempty disjoint row groups cannot share a sum.
* The differences e_i = B_i − A_i are independent in K. The combined contribution W = Σ(2A_i+B_i) stays fixed under parity replacements. Outside vertices and their coefficients stay fixed. A real nonnegative representation of W cannot contain three copies of any partition of a nonempty union of the closed rows. Indeed those copies yield a new triple. Reserve the triple and the old outside triples, and complete the integral cone remainder by IDP. This contradicts the first maximum. In particular this prohibition applies to any integral point of the cone with those partition row values, since IDP decomposes it into vertices.
* An even nonempty selection T has Σ_{i∈T} e_i even. Replace the selected rows by their old A vertices once and an IDP decomposition of the half-sum of their A and B sides twice. This stays optimal.

Call the step **intact** if the selected closed components after replacement have exactly the same row sets as before, up to ordering. This is equivalent to one nonempty cell in each row and column of the allocation table of Lemma 74. Label by row sets throughout. For i in T the ordered pair changes from (A_i,B_i) to (C_i,A_i), where

    2 Σ_{i∈T} C_i = Σ_{i∈T} (A_i+B_i).                         (1)

All other pairs stay put. An intact cycle means a nonempty sequence of these steps returning to the same tuple of ordered sums. We allow a return even if the vertex decompositions differ. When speaking of period we count steps. For a finite closed walk take a shortest contiguous return whenever necessary.

For Theorem 78 suppose the target fails affine ICP. With h = 3 we consider three closed groups. Their independent differences span K. The intersection J of K with the outside span is a line by [Corollary 72 and the proof of Theorem 71](line_REPORT.md#3-why-two-components-cannot-sustain-a-failure) for a three-group state of projected rank two. If the projected rank were smaller, the binary line lemma there would force collinearity of the integral double sums throughout the reachable states. Indeed the lattice of the rational intersection contributes at least two independent binary dimensions to the outside span, by primitivity and the odd minor argument. Collinearity precludes a cycle by the halving argument below. Projected rank three is impossible in a failure by independence of the outside columns. Write j for the nonzero reduction of a primitive generator of J in the rank-three lattice Λ = K ∩ ℤⁿ, including degree.

## 2. A reduction that works in any dimension

**Lemma 77.** Assume there are h closed groups in dimension h. The following arguments also apply to any system of h pairs with independent differences, the conservation law (1), and no real representation by nonnegative weights of total three per group that puts all three units on one displayed sum in a group. Here the displayed sums can be taken from anywhere on the cycle. Translating every option in a group by a common vector simply translates the target by three times this vector.

**A step with two changes.** A step with every C_i = B_i is impossible by (1) and independence. If exactly one C_i differs from B_i, say in group r, equation (1) gives

    C_r − A_r = (e_r − Σ_{i∈T, i≠r} e_i)/2.

All other differences are preserved up to sign. Thus the absolute determinant halves. A cycle needs a step with at least two changed unordered pairs. Also a return to the same unordered pair in every group forces the same ordered state. Otherwise conservation gives a nontrivial signed sum of the differences equal to zero.

**Projection.** Translate the initial A_i to zero so all vectors lie in K. Suppose the sums used by one group lie on a line. Quotient by its direction and delete that group. The other differences remain independent at each state. The prohibition on a real triple of a displayed option survives. To see this, lift any proposed quotient representation by choosing one preimage per option. Interpolate from the original representation in a fixed state toward these weights on the remaining groups. Correct the error along the deleted line by varying the two weights of its original pair in opposite directions, starting at two and one. If either hits zero before the proposed endpoint, the other hits three. Otherwise the proposed triple is realized. Both outcomes contradict the prohibition.

Discard steps with no surviving selection. Some step remains, since steps on the deleted group alone would keep halving its difference up to sign. Equations (1) still hold, and a surviving step cannot be stationary by independence. This gives another nonempty cycle. In one dimension the only group would halve at every step, which is impossible. Projection therefore stops with at least two groups, each using at least three sums. This reduction uses no assertion of IDP or integrality in the quotient. ∎

**A period observation.** Put S = Σ e_i. Each step changes S by −3/2 times its selected sum. Selecting all sends S to −S/2. If all but one step select all groups, the sole proper nonempty selection would have sum parallel to S at that state, impossible by independence. A cycle cannot consist solely of full selections either. Thus there are at least two proper selections. On a group selected f > 0 times there are at most f sums, since each singleton sum was the preceding double sum in cyclic order. An unselected group has two sums.

## 3. Enumerating possible returns without bounding the vectors

We prove three finite assertions. In a real system as in Lemma 77, two groups cannot cycle with at most eight sums in total, and three cannot cycle with at most nine. For three groups with at most ten sums, the extra lattice conditions in §5 will also exclude every cycle in a failure.

Here is the enumeration in [check.py](../code/intact/check.py). For each group use labels for distinct sums in order of first appearance, beginning with 0 for A and 1 for B. Work with a shortest return and rotate to a step maximizing the number of changed unordered pairs. That number is at least two by Lemma 77. The first step can be sorted in descending lexicographic order of the new pairs by permuting groups. From (a,b) allow exactly the following possibilities in a group.

* Keep (a,b).
* Use (c,a), where c is any known label other than a or the next unused label, subject to the total budget. This includes c = b.

At least one unordered pair must change and the maximum set at the first step cannot be exceeded. A repeated tuple of unordered pairs is forbidden except for the ordered return to the start, by Lemma 77 and shortest return. These rules bound the tree without any limit on the coordinates or a period cutoff.

**Formal coordinates.** Translate the first options to zero. Represent the second options by the standard basis vectors in a formal rational vector space of dimension h. Every actual realization factors through a linear map from this space, allowing the dimension to grow as follows. If a step uses l ≥ 1 fresh labels in different groups, give the first l−1 new options independent formal coordinates and solve (1) for the last. Clear denominators by scaling all coordinates together. With no fresh label, quotient by the residual vector r in (1) if nonzero. Concretely, choose r_i ≠ 0, send v to r_i v − v_i r and drop position i. Every realization kills r and so still factors. Reject forced coincidences in a group, dimension below h, or dependent directions at any visited state. The latter is checked by all h-row minors. These are necessary tests, with no assumption that the remaining formal coordinates are independent in the actual realization.

**Real triples.** The translated target is the sum of the initial second options. When the formal dimension equals h, try putting weight three on a displayed option in one group. For the other groups, search for nonnegative weights of total three each giving the residual vector. The function `triple` uses interval tests only to skip searches. Every rejection here is backed by an explicit representation. The function `representation` picks subsets of options, subtracts a reference option in each and solves a square system of differences by Cramer's rule. It checks signs and the reconstructed total after clearing denominators. A missed representation could only leave more cases. This part also works for the real quotient in Lemma 77.

The two smaller searches leave no closed list. For the ten-sum search twelve closed lists remain. Six have four steps and formal dimension four, six have five steps and formal dimension three. These counts retain labelled versions. The next two sections exclude them.

## 4. Testing all displayed options against a state

At a state let D have the three actual difference columns. For a further option v in group j write q = D⁻¹(v−A_j). Insert weight t on v, take it from A_j and adjust the B weights to 1−tq_i, with opposite adjustments to the A weights. This leaves the target unchanged. Unless one of the original two weights in group j is the first to hit zero, another group reaches a triple. A tie with another group is also forbidden. If q_j = 1/3 both original weights in j vanish together at t = 3, itself impossible. Thus one of these two systems is necessary.

    q_j > 1/3,    −2q_j < q_i < q_j                     for i ≠ j,
    q_j < 1/3,    −(1−q_j) < q_i < (1−q_j)/2           for i ≠ j.

Indeed the stopping times in j are 1/q_j in the first case and 2/(1−q_j) in the second. This uses all displayed options, even ones first seen much later.

In formal dimension four each actual three-column determinant is the value of the **same linear functional** on the vector of its four three-row minors, by determinant expansion under the realization map. Normalize the sign so the first state has positive determinant. At each subsequent state try both signs. Cramer's rule now makes the displayed alternatives strict homogeneous linear inequalities in the functional. For each option branch on the alternatives and retain only systems passing exact Fourier–Motzkin elimination. In `possible`, positive and negative coefficients of an eliminated variable are paired with positive multipliers canceling that variable. Zero coefficients are retained on the remaining variables. A zero row or opposite rows contradict strict positivity. Dividing by a positive gcd preserves signs. For all six four-step cases the very first state already gives no system.

## 5. The lattice obstruction for the five-step lists

In formal dimension three the realization is invertible. Let Γ be the lattice generated by the translated displayed options. To obtain coordinates in Γ the verifier finds three of the generators forming a basis and explicitly checks that every generator has integer coordinates in it. The images belong to Λ, since the original options were integral and differ from the first partition on the same rows.

**If Γ maps injectively modulo two into Λ**, the map on reductions is an isomorphism. Primitive directions retain their binary colors under this identification, since an image of a primitive vector has odd gcd. Two sets of colors are forbidden for j.

1. For a nonempty sum of differences in any visited state, its primitive direction cannot have color j by [Lemma 74](orbit_REPORT.md#2-necessary-conditions-in-arbitrary-degree).
2. For distinct double sums X,Y on the cycle the primitive direction of X−Y cannot have color j. Indeed the convex set of [Theorem 71, §2](line_REPORT.md#2-a-convex-set-of-possible-sums-of-doubles) contains the segment between them. Consecutive ambient lattice points on it differ by that primitive vector. Color j would contradict the midpoint lemma there, since j belongs to the binary span of the outside columns and is nonzero. Translating the double sums in the calculation preserves differences.

For each of the six lists these tests together exclude all seven possible colors.

**If the reduction has a kernel**, let c be any nonzero binary vector killed. In Γ coordinates the verifier finds, for each of the seven possible c, a group i and an integer vector z of color c such that

    z/2 ∈ conv(P_i),        W − 3z/2 ∈ Σ_{k≠i} 3 conv(P_k),

where P_k lists the translated options and W is the translated target. The first membership uses convex weights with a common denominator among 2, 4, 6, 8 and 10. The second uses the same representation checker as §3 in doubled coordinates. This is a witness search, so the denominator list needs no completeness assumption.

For the killed color the image of z/2 is integral in Λ. Add back the first partition in group i. The result is an integral cone point with the correct row values by the first membership. IDP gives a partition. The second membership realizes three copies of it in a real representation of the original W, violating §1. This exhausts the two possibilities for the lattice map.

## 6. Periods and consequences

**Theorem 78.** Sections 3–5 exclude an intact cycle with at most ten sums in a failure with three groups in dimension three. For the period claims, if any group uses only two sums, project it away by Lemma 77. A two-group cycle with at most five steps has at most eight sums if both groups move, since there are at least two proper selections. If only one moves its difference keeps halving. Section 3 therefore excludes this case. With all three moving, a cycle of length at most four uses at most 3·4−2 = 10 sums. A five-step cycle would need at least eleven individual selections.

It remains to exclude precisely eleven selections at five steps. Every appearance as a new double sum must then be distinct within its group, and each group occurs at least three times. [period.py](../code/intact/period.py) enumerates the words of five nonempty selections satisfying these counts, up to cyclic rotation and permutation of groups. It uses masks 1, 2 and 4 for the individual groups. If a group occurs f times its successive double labels starting from 0 are 2 through f−1, then 1, then 0, since the initial singleton was the final preceding double. Thus the word determines all labels. Apply exactly the formal construction of §3. Of 37 representative words, 16 fail the initial construction or independence test. All others have formal dimension four. Applying §4 with the same functional across states eliminates the remaining 21 by the fourth state. This proves the period assertion. ∎

**Corollary 79.** For h groups spanning a kernel of dimension h an intact cycle requires at least 2h+4 sums. Otherwise repeatedly project away groups with collinear options. The excess over two per group never increases because projection cannot create new labels. The resulting nonempty cycle has at least two groups and each has at least three options. With excess at most three this leaves two groups with at most seven sums or three with at most nine. Both fail the real tests of §3. ∎

**Application to affine ICP.** In dimension three without common zero vertices, suppose a three-group optimum has the property that all reachable parity replacements preserve its three row groups. If the total number of distinct partition sums available on these sets is at most ten, the target has affine ICP. One can count all integral cone points with the prescribed partition row values, or just sums used by reachable states. Indeed a failure always has a parity relation, and a finite trajectory extended indefinitely would repeat. The same argument applies to a terminal strongly connected component of the replacement graph with only intact steps. A terminal component in a failure cannot stay at two groups by Theorem 71. Partition sums are finite since every vertex meets a row. All of these statements apply to SBO common-base pairs by their [known IDP](../../higher/README.md).

**Limits and controls.** All checks are independent of degree. The bound is on partition choices, which can increase with the instance. An exploratory run raising the three-group budget to eleven timed out after 240 seconds without completing the enumeration. No conclusion is drawn at that budget. A split or merger of row groups invalidates the fixed labels. The argument does not assume that all options in a group have a consistent two-coloring across the other groups' choices. The [control replay](../code/intact/README.md) repeats K₄, which fails IDP and is outside SBO, and C10P, whose degree-ten obstruction has slack kernel dimension six and common zero vertices. No WUC or general ICP conclusion follows from excluding these cycles alone.
