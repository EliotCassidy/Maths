# Two rank-three constraints in an arbitrary matching graph

## Summary

- **Theorem TN (COMPUTER-ASSISTED).** In a bipartite matching graph with required vertices and optional ports on the right, prescribe on the ports the direct sum of at most two SBO matroids of rank at most three and any number of gammoids. The feasible matching polytope in all edge coordinates has a weak unimodular cover (WUC). In particular against a gammoid partner there is no H1 rank test for the last two rank-three summands. This gives affine ICP in every degree.
- **COMPUTER-ASSISTED consequence.** Three arbitrary rank-three SBO summands now require just one passing H1 cut as a sufficient condition. For partitions of arbitrary capacities it suffices that at most three blocks cross one summand. **OPEN** without further hypotheses.

- **PROVED reductions.** A bound on the slack of an integral supporting inequality forces a very short representation by active constraints. Applying this bound in the matching graph rules out a simultaneous two-unit jump on two competing lines. The argument also covers an arbitrary number of other summands with no critical lines.
- **COMPUTER-ASSISTED step.** The remaining question about two active summands concerns only their possible line counts. A removal may use three matchings. The determinant test on their counts is essential to the finite argument below.

## 1. The setting and induction

Use the graph of [H1 §1](onechoice_REPORT.md). All left vertices and some right vertices are required. The optional right vertices are ports, partitioned into summands with prescribed base matroids. Keep every edge coordinate. We seek WUC of the matching polytope when the summands are rank-three SBO. As in H1, the equations are unit degree at required vertices, and the inequalities are nonnegativity and the base constraints on the port degrees. This follows by matroid intersection on the edges. Loops can be deleted and parallel ports merged, keeping all edge labels. Thus the port matroids may be taken simple. Write h_H for the sum of degrees in H. In a rank-three summand we have total three, port degrees at most one, and h_H ≤ 2 on every long line H, meaning a rank-two flat of at least three points.

In a minimal failure minimize the total number of ports, then the minimal face dimension of the point. A zero port can be deleted. A full port can be made required and contracted. A tight line splits its summand into the rank-two restriction and rank-one contraction. Ranks at most two can be absorbed in the graph by [O §2.1](oct_REPORT.md). A port on at most one long line can also be eliminated by the matching lift of [L §1](long_REPORT.md). These reductions are valid with any other port summands unchanged. In the lifts the hidden coordinates are integral affine in the retained ones on the minimal face of a fibre vertex. The graph is arbitrary throughout, so we can eliminate a single private port even when its summand does not disappear. No summands left is the perfect matching case of O.

Thus each remaining summand has at least seven ports by [the six-point argument](four_REPORT.md). The four-line configuration with six distinct pairwise intersections gives that same non-SBO restriction and is excluded. On seven points the only remaining possibility up to labels is P, with long lines in order
```
012, 036, 156, 246, 345.
```
Indeed a line with h points requires h distinct outside pairs for the second lines, so on at most seven points all long lines are triples. [local.py](../code/oct/local.py) enumerates these systems and checks all base bijections as needed, as detailed in O.

Work on the positive edge support. Remove fixed unit edges and their required endpoints. These changes are integral affine on the face in use. Let m be the minimum of the edge values and the unused port capacities, and f a bit attaining it (edge selection or port omission). We have m ≤ 1/3. Otherwise all participating required vertices have degree two in the graph and each port has degree one. The paths ending at ports pair them on the right, with complementary endpoint values. With n summands this gives 6n ports by the total rank, contradicting at least 7n. Scale the point by k = 1/m, writing w for the result. For affine functions on the original polytope use their homogeneous evaluation at (k,w) when speaking of scaled values.

Let
```
g_H = 2 − h_H,    s_H = 2k − h_H(w),    D_H = 2 − s_H.
```
Critical means D_H > 0. Call a matching eligible if f = 1. In a convex representation scaled by k the eligible mass is one, with average counts dominating D. This follows from the capacity two on the rest. Conversely any unit of eligible mass dominating D can be removed. Nonnegativity and unused port capacities are protected by the minimum choice, and domination gives the residual line bounds. On dividing by k−1 we land on a smaller face because f vanishes. Every line where the demand holds with equality is tight there as well.

Suppose the removal uses t positive coefficients and there are t−1 such equalities for which the matrix of the all-one row and the corresponding count rows on the t removed matchings has determinant ±1. The functions f and the line slacks give the same absolute determinant and vanish on the residual face. They recover the removed coefficients integrally from an integral homogenized image. Induction and subtraction give saturation, and the analogous argument at zero gives independence. We use t = 1,2,3.

## 2. Two local facts (PROVED)

For two critical lines A,B on the same side, [R §2](multi_REPORT.md) applies unchanged to the port weights. They meet at a point p, have exactly two outside points and satisfy
```
4 > s_A + s_B = k + w(outside) − w(p) ≥ 3.
```
Indeed their union with at most one extra point would be removable by the four-line exclusion. Disjoint lines would have to exhaust the side. Thus each demand in a side with several critical lines is strictly between zero and one and every pair sums to at most one. A base misses at most one critical line there. Three critical lines force P by the concurrent and triangle counts in R.

**Path flip.** Suppose eligible U,V have counts (0,2) and (2,0) on A,B. Then there is an eligible W with counts (1,at least 1). On every line H in any other summand,
```
min(h_H(U), h_H(V)) ≤ h_H(W) ≤ max(h_H(U), h_H(V))
```
whenever the maximum is two or zero.

To prove this, the alternating paths between matchings pair their port differences. Join the ends in every other summand by a strong base ordering back from V to U, fixing shared ports. This leaves paths from the U-only to the V-only ports of the chosen summand, plus cycles. Flipping one such path respects f and preserves the other bases. On another summand the resulting base and its complementary exchange have the same total counts as the originals. Neither count exceeds two, which proves the asserted bounds. In the chosen summand U uses two B-arm points and an outside point x, while V uses two A-arm points and an outside point. If x is paired to an A-arm point use that flip. Otherwise the two flips replacing a B-arm point by an A-arm point cannot both fail, since the two lines through x would meet both arms in distinct points, giving the excluded four lines. This also covers a shared outside point.

If only one summand has critical lines, take a maximizer for a single demand. With several demands, a matching hitting all works. Otherwise two eligible matchings miss different lines by fractional feasibility. If the cross counts are two use the flip. We now have a matching missing A and another hitting A once, with the former hitting all remaining lines. Give the latter mass D_A. The pair-sum bound proves feasibility, and equality on A has unit change. This proves the one-active-summand step.

## 3. Short slack representations (PROVED)

**Lemma.** On the graph after the reductions of §1, any nonnegative integral affine functional vanishing somewhere on the polytope is, modulo its equations, a sum with nonnegative **integer** multiplicities of edge coordinates, unused port capacities and line slacks.

*Proof.* By linear programming duality the functional is a nonnegative real combination of the defining slacks, modulo equations, with no constant gap because the minimum is zero. Allow all port rank inequalities in each summand. In a given summand the weighted rank sets can be replaced by a chain. For completeness, keep their coefficient sum and their weighted incidence vector fixed and minimize the weighted sum of ranks. A decrease is impossible, by evaluation at a zero of the functional. Among minimizers maximize the weighted sum of squared cardinalities. These optima exist by compactness, allowing the empty set. Incomparable sets can be replaced in equal positive amounts by union and intersection, contradicting submodularity or the second optimum.

The matrix of these nested incidence rows on the incident edges, together with the whole-summand equations, required right vertex equations and required left vertex equations, is totally unimodular. Indeed in any subset of rows sign the right chains alternately from the largest selected set downwards starting positive. Each column gets zero or one there. Give the left equations negative signs. Unit rows for edges preserve total unimodularity. By the row-sign criterion and integrality of the objective coefficients the representation of the linear part admits integral multipliers, using only tight rows at a fixed zero and splitting free equation multipliers into two signs. Equivalently take a basic solution of that transposed system. The constant follows by evaluation at the zero. Each rank slack is a sum of the claimed slacks. For rank one use simplicity, for rank two use the line closure plus any omitted degrees (a short line uses two unused capacities), and for rank three use the degrees on the complement. ∎

**Network equations.** Direct each matching edge from left to right and continue from each port to its summand vertex with an arc carrying its degree. The equations are precisely incidence balances with integral right sides. A linear part vanishing on the directions of these equations is a potential difference on arcs. We may subdivide arcs to separate contributions, giving new vertices zero balance. In particular reserve one arc for f, using coefficient of the opposite sign if f is an omission. The same applies to any other bit. The count h_H uses coefficient +1 on the final port arcs of H. All these identities refer to the equations alone, before imposing any inequalities.

Assume in the rest of the two-side argument that **at most two summands have critical lines**.

**Lemma (two different summands).** Let A,B be critical lines on different summands, each attaining two on some eligible matching. Then some eligible matching has h_A+h_B ≥ 3.

*Proof.* Otherwise there are eligible matchings U,V with counts (2,0),(0,2). On the entire polytope
```
F = 4 − h_A − h_B − 2f ≥ 0,
```
since this holds at every matching. It vanishes on U,V. Its scaled value is s_A+s_B−2 < 2. Neither g_A nor g_B can occur in the lemma's representation, by evaluation on U,V. Every other line has scaled slack at least one, since a further critical line must be paired with A or B in its own summand. Consequently F is zero modulo equations or is just one bit or one other critical line slack.

First write the identity in the bit case as h_A+h_B+2f+b = 4, using b = 0 for the zero case. Take head minus tail potentials for its linear part as described above. Write α,β for the potentials at the two summand vertices. For a count arc of A the jump is from α−1 to α, and similarly for B. Replacing potentials by **any** function of them still gives a constant pairing with every feasible flow. Compare U,V. The f and b arcs carry identical values between them. The changes +2 and −2 on the two count groups therefore imply
```
φ(α) − φ(α−1) = φ(β) − φ(β−1)
```
for every function φ. Hence α = β. Take the step function equal to one at and above α and zero below. The count coefficients remain one, while the coefficient on the f arc has absolute value at most one. But there is also a matching with f = b = 0. Indeed the scaled value of f+b is less than three, at most k, with strict inequality to k. Comparing that matching with U gives a count change of two by the original identity, impossible with the step potentials.

If F = g_C, suppose C lies on the side of A. Then h_A−h_C+h_B+2f is constant. Both U and V meet C twice. In U the intersection point of A,C must occur, along with one point from each arm. In V it is absent and two C-arm points occur. Thus from V to U the A-only arcs of jump +1 gain one and the C-only arcs of jump −1 lose one, both ending at α. The B count loses two. The same comparison gives
```
φ(α+1) − φ(α−1) = 2(φ(β) − φ(β−1)).
```
Taking the indicator of α+1 gives an odd left side and an even right side. This contradiction proves the lemma. ∎

## 4. At least one of the two active summands has only one critical line (PROVED)

Call the single line S. If the opposite side also has just one critical line, use the upper boundary of the convex hull of eligible count pairs as in [O §2.3](oct_REPORT.md). Take a Pareto point dominating the demands and subdivide descending segments at all available pairs. A vertex works directly. A unit change in a coordinate lets us move toward the endpoint decreasing that coordinate until its demand is met with equality or we reach a feasible endpoint. The only possible segment changing both counts by two is (2,0) to (0,2) with sum at most two on all available rows. Section 3 excludes it.

Suppose now that the opposite side has several critical lines. If h_S never attains two on eligible matchings, then g_S−f ≥ 0 is tight at an eligible matching with h_S = 1 by fractional feasibility. Its scaled value is s_S−1 < 1. No term in the representation lemma can occur, since g_S is positive at that matching and all other positive slacks cost at least one. Thus h_S = 1 identically on eligible matchings and the one-active-summand step suffices.

Suppose h_S attains two. If there are two such matchings missing different critical lines on the multiple side, use the one-sided argument on this pair. Any needed flip preserves h_S = 2. Thus barring a solution, all eligible matchings with h_S = 2 miss the same line A. Fix one of them U. We claim some eligible V hits both A and S.

If h_A attains two, §3 gives the claim. If its maximum is one and D_S ≤ 1, the preceding argument with g_A−f makes h_A identically one on eligible matchings, contrary to U. Otherwise D_S > 1. In the absence of a joint hit, the inequality
```
6 − 2h_A − h_S − 4f ≥ 0
```
holds at all matchings and is tight at U and an eligible matching hitting A once. Its scaled value 2−2D_A−D_S is less than one. The only possibly cheaper term is g_S, positive at the latter matching. Thus this too is an identity modulo equations. A simple cycle through the f arc exists in the underlying undirected flow graph since f varies on full matchings. Take a unit circulation around it. Each summand vertex is visited at most once, so each count changes by at most one in absolute value, whereas 4f changes by four. This contradicts the identity and proves the claim.

For D_S ≤ 1, V either hits every critical line or misses some B on the multiple side. In the latter case the pair U,V gives the one-sided argument, including any needed path flip since its S count stays at least one. For D_S > 1 every joint hit has S count one. Choose a joint hit V of largest A count c, either one or two. Every eligible row satisfies
```
h_A ≤ c(2−h_S).
```
This holds at S counts two, one and zero by construction. Thus D_A ≤ c(2−D_S) by fractional feasibility. For c = 1 give V mass D_A, for c = 2 give V mass 2−D_S. Give U the balance. In the first case equality holds on A, in the second on S, each with a unit change. In the second case V could miss a further critical line B. We check that issue below.

For c = 1 the pair-sum bound already handles all other lines. For c = 2 if V misses B and the proposed mixture fails on B, then 2−D_S > 1−D_B ≥ D_A. If U hits B once, reduce the V mass to 1−D_B. This gives unit change and equality on B while meeting A and S. If U hits B twice use the flip to obtain W hitting A once with S count at least one, and use W with mass D_A against U. The same pair-sum bound handles every other critical line on that side. This completes the proof.

## 5. Two sides with multiple critical lines

### Size of the demand vector (PROVED)

On any side with at least two critical lines the sum of **all** its demands is at most one. For two this is §2. For three or more we have P. Number its lines starting at zero as in §1. The spokes 1,2,3 meet at 6, and the two transversals 0 and 4 are disjoint, so at most one transversal is critical. We may permute the spokes and interchange the transversals independently.

For a triangle of critical lines the three slacks sum to the weight of the three points in just one of these lines plus twice the weight of the outside point, at least five. For the three spokes the demands sum to 6−3k+2w(6) ≤ 4−k ≤ 1. An additional transversal has demand at most k−1−w(6) by subtracting the other transversal of weight at least three. In that case the four demands together are at most 5−2k+w(6) ≤ 4−k ≤ 1.

Discard any line that every eligible matching hits, since its demand is less than one. If this leaves a side with zero or one line, use §§2–4 on the remaining lines. Any discarded line still has scaled slack at least one, as needed in §3. Also, each remaining line attains two. Otherwise g_H−f has minimum zero by fractional feasibility, its scaled value is less than one, and §3 forces it to vanish identically, contrary to a miss.

### Finite assertion (COMPUTER-ASSISTED)

Take one of the following lists on each side, interchanging sides as necessary.

| type | retained lines | possible local counts admitted by the check |
|---|---|---|
| d | two | all pairs in {0,1,2} except (0,0) |
| t | triangle | counts on 1,2,0 of each base of P |
| p | concurrent triple | counts on 1,2,3 of each base of P |
| x | all four | counts on 1,2,3,0 of each base of P |

This includes all projections after discarding lines. Order the two demands for d, or the retained spoke demands otherwise, in decreasing order. Use only positivity and the sum bound on each side. The individual point weights, graph and location of f are no longer needed.

Give each concatenated count row a Boolean saying it occurs among eligible matchings. Omit rows with no zeros, since any such row already solves the problem. A query with lower and upper bounds on some entries means the disjunction of the corresponding Booleans. The checker uses subsets of rows encoded as bit masks for these queries. Inclusion among masks gives implications between their answers. This adds no assumption about the matching graph.

Use the following necessary conditions.

1. Each retained coordinate attains both zero and two. Each pair across sides attains a sum of at least three, by §3. For two lines on one side, a row positive on both exists as well. If none existed, the separate maxima would give the two crossed rows of §2 and the flip would give a joint hit.
2. On one side, rows with (0,2) and (2,0) on i,j imply a row with (1,at least 1), including the lower bounds from §2 on the opposite side. These implications also apply to lower-bound queries. If both witnesses have an opposite count at least one and one has it at two, the new row has it at least one. If both have two it stays two.
3. Given (0,2) on i,j, there is always a row with i count one. Choose a witness missing j, which must hit i. Either this gives i count one directly or use the flip. The same dichotomy preserves an opposite positive count if both witnesses hit it and one hits it twice.

Exclude removals as follows.

**Two rows.** For q missing i and r hitting i once give r mass D_i and q the balance. All other demands on that side hold, since q hits them and the side sum is at most one. On the other side let q hit every line except possibly j, and r every line except possibly l, with different exceptions if both are present. At j require r to have count at least c with cD_i ≥ D_j. At l require q to have count at least b with b(1−D_i) ≥ D_l. The checker forbids these two rows being available under those tests for b,c in {1,2}, omitting tests for absent exceptions. It also uses the sufficient condition that all demands other than j on the opposite side are at most 1−D_i, dispensing with the l test and with restrictions on r there. The equality at i has unit change.

**Three rows.** For rows r,q,t choose coordinates i,j. Write x = r−t, y = q−t and Δ = x_i y_j − x_j y_i. If |Δ| = 1 solve
```
t_i + u x_i + v y_i = D_i,      t_j + u x_j + v y_j = D_j.
```
The determinant in §1 is ±1. Forbid availability together with u,v,1−u−v positive and the resulting mixture dominating D. The implementation uses exact rational models to choose some of these exclusions. It keeps both tested coordinates exactly on all three rows. On each other coordinate it may weaken the row descriptions to lower bounds, then requires the mixture of those lower bounds to reach the demand as part of the forbidden conjunction. If all three bounds there are at least one, this is automatic. Thus the clause is valid regardless of which model suggested it.

It suffices for a subset of the implications and exclusions to yield UNSAT. In particular a satisfying assignment would only describe a gap in these tests. Early tests with only two-row exclusions left candidate tables. They gave no counterexample to WUC.

**Additional implications for xx.** For i,j a spoke and the transversal, in either order, use the crossed rows of condition 2. There is a choice of flips giving i count one and **all four** local counts positive. This small claim is checked inside [proof.py](../code/twonet/proof.py) using [localpaths.py](../code/twonet/localpaths.py). Enumerate ordered bases U,V of P and every bijection of their differences, retaining the specified counts (0,2),(2,0). There are 16 instances for each of the six ordered line pairs. Try all subsets of the bijection, keeping the shared points and checking membership in the base list. At least one choice always works. This applies because the paths in §2 give just such a bijection. Any subset can be flipped together, with the other summands still bases by strong base orderability. The same complementary exchange proves the opposite count bounds. The checker uses this with or without one opposite positive count as in condition 2.

For xx split each side into s (largest spoke demand at least 1/2), t (transversal demand at least 1/2), l (both at most 1/2). These closed cases cover the possibilities. Exchange of sides leaves six pairs. For all other types use one job per unordered pair.

| jobs in order | number of satisfiable intermediate models before UNSAT |
|---|---|
| dd, dt, dp, dx | 5, 22, 12, 35 |
| pt, pp, tt, xp, xt | 59, 26, 142, 90, 226 |
| xxss, xxst, xxsl, xxtt, xxtl, xxll | 73, 67, 0, 196, 0, 0 |

**COMPUTER-ASSISTED.** All fifteen final systems were UNSAT in Z3 and cvc5. These are two solvers on the same encoding. The second receives only declarations and input assertions, including the valid implications and exclusions generated during refinement. Model counts can depend on solver choices. [Reproduction](../code/twonet/README.md).

Any failure of the removal step would supply a table and real demands satisfying one final system. Thus at most two active summands always permit removal. With at most two summands in total the smaller face is again in the induction. This proves TN in edge coordinates. H1 §1 projects to the original ground set for a gammoid partner. Extra gammoid summands are absorbed one at a time by that same argument. In detail the joining bits equal one minus the corresponding port degrees. With old edges fixed, the remaining hidden edges have prescribed degrees and form a forest on the positive support at a fibre vertex. On its minimal face leaf elimination supplies the integral affine inverse. This also applies if there are additional constrained ports in the old graph. ∎

## 6. Consequences for H1 (COMPUTER-ASSISTED)

In the [Hall cut theorem](onechoice_REPORT.md) stop the recursion at **two** rank-at-most-three SBO summands, with arbitrary gammoid summands allowed there too. No inequality is imposed at this last pair. A leaf with both coranks at most three works as well by reversing both summands as in H1 §1. The proof of the cuts uses the extension property for unrestricted matchings and so applies verbatim before this new terminal step. As in H1 one can open 2-sums using rank-one glue pairs. In particular any two rank-three SBO summands joined by direct sum or 2-sum work against **every** gammoid of matching rank.

For three arbitrary rank-three SBO summands against a rank-nine gammoid G it suffices to find **one** summand A with
```
r_G(A) ≤ 4    or    r_G(E−A) ≤ 7.
```
Another sufficient case, with no numerical condition, is that one summand is itself a gammoid. A cover of G by gammoid base polytopes also suffices if each cell admits a cut, possibly different cuts in different cells. Indeed a common point belongs to one such cell, and every binary vertex used there is an original common base.

**A pointwise cut for partitions of arbitrary capacities.** At the target x fix A. For each block C of capacity b put z = x(C ∩ A). Refine the partition partner by requiring the count on C ∩ A to lie between floor(z) and ceil(z). The refined partner is a transversal matroid. Give that block floor(z) slots private to A, floor(b−z) private to the complement, and one shared slot if z is nonintegral. Elements can use all their own side's slots and the shared slot in their block. Thus the size-b selections are exactly those with the indicated bounds. The target still belongs to this base polytope. Indeed within a block the unit box with total b and the indicated interval has only integral vertices. Two fractional entries in one part can be perturbed against each other, and with one fractional entry in each part the interval is slack and they again permit perturbation. Take products across blocks. A transversal is a gammoid by linking elements to slots.

If there are t nonintegral z values, the sum s of their fractional parts is integral since x(A) = 3. The possible count on A lies in [3−s, 3+t−s]. Hence min(s,t−s) ≤ 1 suffices. In particular **at most three blocks crossing one summand** suffices regardless of capacities or incidence at the other two summands. This applies at every point even when both rank bounds on the original partition fail at every cut.

### Exact examples

[three.py](../code/twonet/three.py) checks exchange and all strong base orderings needed on the factors by testing all pairs for a valid bijection. The partitions are SBO by matching within each block. Use AG(2,3) on labels 0 through 8 in row order as in [O](oct_REPORT.md), including its non-gammoid obstruction. The following counts are exact enumerations, independent of the all-point argument.

1. Add parallel copies of 0,1 at the end of the first of three planes. On the first plane take two private blocks {0,1}, {2,3}. The remaining seven points in order share seven blocks with the first seven points of both other planes. Distribute their last two points to slots 0,1 and 2,3 respectively. All capacities are one. Only the first plane passes the original singleton test. Its complementary rank is seven. After the cut both remaining planes meet all seven shared slots and neither has an internal slot. The 433 reduced choices expand to exactly 1,134 common bases of dimension 18.
2. With nine capacity-one blocks on corresponding labels, replace the first plane by the uniform rank-three matroid. Every singleton and complement has partner rank nine. The first summand is transversal on three slots and can be absorbed. Enumerating pairs of disjoint plane bases gives the same 1,224 common bases as direct enumeration, of dimension 16.
3. Keep all three planes. For each of the three rows take the nine points in that row across the planes as one block of capacity three. All singleton and complement ranks in the partition are nine. The pointwise cut applies. Intersecting with the partition and filtering triples of bases agree on 40,824 common bases of dimension 22.

### Limits

**PROVED reduction.** For any number of rank-three summands on one side, a minimal failure after §1 must have at least three summands with critical lines at the minimum-bit step. The removal proof with at most two active summands works even in the presence of the others. This statement concerns a minimal failure, since a residual point can change the set of critical lines. With three summands this leaves simultaneous activity of all three. Section 3 used the bound of two explicitly when accounting for other cheap slacks. Also the line-count tables here have only two groups of coordinates.

**OPEN.** Three arbitrary summands against an unrestricted gammoid and the general SBO question remain unresolved. The graphic control violates the four-line exclusion. The ten-vertex IDP control has no justification for the matching equations and strong path exchanges required here. No step derives WUC from IDP alone or presumes agreement of independently chosen state weights.
