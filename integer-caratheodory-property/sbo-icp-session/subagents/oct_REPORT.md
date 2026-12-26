# Three crossing blocks and two rank-three summands

## Summary

- **COMPUTER-ASSISTED.** Theorem O and Corollary O2 give WUC and affine ICP in every degree for the direct sum or 2-sum of two simple rank-three sparse paving SBO matroids against **every** capacity-one partition of the appropriate rank. This covers the three outstanding MS-AG pairs. Z3 and cvc5 checked all six finite demand cases with the same encoding.
- **PROVED, with an EXACT check.** The proposed requirement in onesided §8 that the two sides admit saturated simplices inducing the same state weights is false, even for two copies of AG(2,3) joined by a 2-sum. At the example point the two sides have seven and three possible distributions respectively, with none in common. A saturated simplex exists globally.
- **OPEN.** This does not refute Conjecture M, WUC or ICP. The general SBO question remains open.

## 1. A failure of equal weights

Use two disjoint copies of the affine plane over the field of three elements, labelled by x + 3y. The bases are the noncollinear triples. The two copies use 4 as the 2-sum point. The following table specifies the capacity-one partition on the remaining sixteen elements. Join the two parts of each of A, B and C into one block. The two internal blocks stay separate. Each local base uses its own copy of 4, denoted D, exactly when the other omits it. This is the fourth coordinate in the usual realization of the six states as the pairs of a four-set.

| Side | A | B | C | D | internal | target on 0 through 8, multiplied by 6 |
|---|---|---|---|---|---|---|
| left | 2,6,8 | 1 | 3 | 4 | 0,5,7 | 6,3,1,3,3,0,1,0,1 |
| right | 1 | 3 | 5 | 4 | 0,2,6,7,8 | 6,3,0,3,3,3,0,0,0 |

Omit D on both sides to obtain the global target. The exchange and SBO axioms of the plane are checked on all base pairs in [state.py](../code/oct/state.py). The partition has the blockwise bijection. The 2-sum is SBO by the splicing proof after Corollary U6 in ngam_REPORT. It has the plane as a minor (on the second side fix two elements completing D to a base, contract them, keep one element extending that pair to a base in place of D and delete the rest). The plane is not real representable by Sylvester–Gallai. In a real representation one could choose an affine chart containing all nine points, yet every pair is on a line with a third point. Thus the sum cannot be a gammoid, since [gammoids are real representable](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-39%3AMatroids.pdf#page=11) and real representability passes to minors.

The four local labels A through D all have mass 1/2 on each side. Thus t = 3 and s = 3/2. Every local base at the target contains 0 and selects a pair of labels. With the zero coordinates discarded, on the right these pairs have unique representatives and all six work. A distribution on the pairs with these margins gives equal weights to opposite pairs, by subtracting the sums of complementary margins. Using two different opposite pairs with positive weight gives an affine dependence on the right, since both opposite sums are identical. Independence therefore requires a single opposite pair, a corner of the weight triangle. Complementing the states preserves each corner.

On the left, the three representatives of A have positive mass and are parallel after contracting 0 to the representatives of B, C and D respectively. At any corner, A must always accompany the same other label. This excludes one of its three representatives. Hence **no two independent local supports have matching weights**. Adding the auxiliary bits of the piece construction does not change this argument since they are affine functions of the local block counts. The obstruction even persists in a relative neighbourhood by closedness. For each of finitely many pairs of independent supports the compatible barycentric weights form a compact polytope whose image is closed.

For the global simplex take 0 on both sides and use these left pairs, each once with weight 1/6,

    2 3     6 4     8 1     1 3     1 4     3 4

On the right use the representatives of the complementary labels. Each displayed pair avoids parallelism, so these are common bases after forgetting D. They have the prescribed mean. In any rational combination with integral homogenized image, the first three coefficients are integral by coordinates 2,6,8 on the left. Among the last three, the total minus the left coordinate 1 recovers the last coefficient after subtracting known terms, and similarly coordinate 3 recovers the fifth. The fourth follows by subtraction. These formulas also give independence.

**EXACT check.** Saturation forces all positive coefficients to be multiples of 1/6. The checker enumerates all six-term multisets on each side after discarding fixed coordinates' incompatible vertices, and tests the gcd of maximal minors of the distinct homogenized columns. There are seven different state distributions on the left, three on the right, and no common distribution. The global support passes the same test. This is a failure of a sufficient proof strategy only.

## 2. A theorem bypassing the state distributions

**Theorem O (COMPUTER-ASSISTED).** Let L and R be simple rank-three SBO matroids on disjoint sets, each with all lines of size at most three (rank-three sparse paving). For every partition of their union into six nonempty blocks, the bases of L ⊕ R taking one element per block have a WUC. There is no bound on the number of elements or crossing blocks beyond those implicit in the statement.

**Corollary O2 (COMPUTER-ASSISTED).** The same conclusion holds for the 2-sum of L and R against any partition into five capacity-one blocks. In particular it holds for two copies of AG(2,3) with **any** such partition. All these pairs have affine ICP in every degree.

*Proof of the corollary.* Reinstate the two copies of the glue point as a sixth block. The bases project bijectively to the bases of the required intersection. In each summand the omitted coordinate is 3 minus the sum of its retained coordinates. This is an integral affine inverse and preserves saturation. Strong base orderings combine on direct sums. In the 2-sum, when two bases use the same copy of the glue point, it is fixed by the local bijection and can be dropped. When they use different copies, splice the arrow into one copy with the arrow out of the other. Exchanging the resulting arrow amounts to exchanging both original arrows, leaving exactly one glue point selected. Thus the 2-sum is SBO. Partition blocks have their own bijections. Finally for integral kp a saturated simplex through p gives integer coefficients on multiplying by k. ∎

**EXACT applications.** The three MS-AG timeouts in onesided §9 were pairs 4, 5 and 10. The script `cases.py` reconstructs them from the two basepoint labels and the partition in the archived log.

| pair | crossing blocks | common bases | dimension | all points |
|---|---:|---:|---:|---|
| 4 | 5 | 100 | 11 | O2 |
| 5 | 4 | 124 | 11 | O2 |
| 10 | 3 | 112 | 11 | O2 |

This changes the tally on that list to 225 of 232. The other seven timeouts are in RR. The new proof does not depend on any earlier run of the cover prover.

### 2.1. Reductions and the case with one remaining rank-three constraint (PROVED apart from the small-core enumeration)

We give the necessary details of the matching argument from [rank_three_network.md](../../matroids/rank_three_network.md), including the upgrade to saturation. All points below can be real. We call a line of size three a triple. The base inequalities of a simple rank-three matroid of this kind are the coordinate boxes, total three and x(H) ≤ 2 for triples H. This follows by checking ranks 0 through 3. Throughout, configurations satisfying both matroids' polytope constraints admit convex representations by common bases by matroid intersection.

Here are two useful observations.

1. If at p we remove a positive weight m < 1 on vertices and the normalized remainder lies in the polytope, a saturated simplex for the remainder extends to one for p provided there are integer affine functions vanishing on the remainder's face with unimodular evaluation matrix on the removed vertices. Indeed, apply those functions homogenously to any integral combination image to recover the removed coefficients integrally. Subtraction recovers the others. Applying the same inverse to a zero relation gives independence.
2. For a coordinate projection take a vertex of the fibre over p. On its minimal face projection is injective, since any kernel direction there would allow motion of both signs. A saturated simplex at that vertex, with zero weights discarded, projects to a saturated simplex if each hidden coordinate on that face is integral affine in the retained coordinates. This follows immediately by lifting a homogenized integral image. Any positive support used at the vertex lies in that face.

Use bipartite matchings with every left vertex required and right vertices required or optional. The optional right vertices are ports and the set of covered ports must be a base of the direct sum of the port matroids. Keep **all edge coordinates**. The initial graph has six left vertices, one for each block, with a private port for each element. More generally, the edge polytope is described by nonnegativity, degree one at required vertices and port degrees in the prescribed base polytope. Indeed on the left this is a partition matroid, on the right it is a direct sum of rank-one blocks and parallel copies of port elements indexed by incident edges. Ignore infeasible systems. Thus the description is integral.

A port summand of rank at most two can be absorbed into the graph. For a loop delete its edges (forced zero). For each nonloop port make it required and attach a new left vertex adjacent to it, also adjacent to a new required right vertex for its parallel class. Each class vertex can instead be covered by one of c−r additional required left vertices adjacent to all classes, where c is the number of classes and r the rank. Thus exactly r different classes furnish covered old ports, which is exactly a base for ranks one and two. The construction projects onto the original polytope. In a fibre the new edges touching old ports have fixed values, as do the private edges to classes by subtraction. The remaining positive edges at a fibre vertex form a forest, since an even cycle permits alternating perturbations. Zero edges stay zero on the minimal face. Removing leaves shows all hidden coordinates there are integral affine in the old ones. Observation 2 applies.

For a simple rank-three summand, a port with degree zero at the target can be deleted along with its incident edges. A port of degree one becomes required and is contracted. Both operations work on the corresponding face. Tightness on a triple replaces that summand by the direct sum of its restriction to the triple and contraction by the triple, of ranks two and one. Their bases are precisely the maximizing bases, so the preceding absorption applies. Deletion and contraction preserve SBO by completing bases with the same contracted elements, fixed by an SBO bijection. Deletion retaining rank three keeps simplicity and the line size bound.

A point i on at most one triple can be removed from a simple rank-three summand with no fixed ports. Let S consist of the other two points of its triple if present, and of all remaining points otherwise. A pair J completes i to a base iff J can be completed in the deletion by some point of S. Indeed, in the triple case the line of J contains S exactly when it is that triple. In the other case i is not a coloop and the deletion has rank three.

Make all ports of this summand required. Give each a new left neighbour with an edge also to its own fresh port in the deletion, except that the neighbour of i can instead go to any fresh port in S. By the completion test projection recovers precisely the old matchings. At fixed old edge values, only the allocations from the neighbour of i remain undetermined. The fresh port vector is in the deletion base polytope, bounded below by the old degrees and fixed outside S. Its total fixes the sum allocated. At a fibre vertex the maximal chain of tight rank sets, including the empty and full sets, partitions the points into consecutive differences. Every tight set is a union of these pieces by closure under union and intersection (otherwise intersect with the upper chain member and unite with the lower to refine the chain). Within a piece at most one coordinate is off its prescribed lower bound or fixed equality, since two such coordinates admit a small transfer. Thus each is recovered by integral subtraction from the piece rank difference on the minimal face. Observation 2 again applies. The new port matroid on this summand is a deletion, hence SBO. The other summand is unchanged.

**Small cores (COMPUTER-ASSISTED, elementary enumeration).** On at most six points no simple rank-three SBO matroid with only triple long lines has every point on at least two triples. On seven points there is just one such matroid up to relabelling, with triples
`012, 036, 156, 246, 345`. Call it P. In `local.py` generate every family of three-subsets with pairwise intersection at most one by appending in increasing order and excluding incompatible later choices. Keep minimum incidence at least two. For n = 3, 4, 5 none survive. For n = 6 there are 30 families, all failing SBO. For n = 7 the counts by 5, 6, 7 triples are 420, 210, 30 respectively. Testing all pairs of remaining bases and all exchange bijections leaves exactly the 420 relabellings of P. The sparse paving condition makes these families matroids directly, since among exchanges adding different elements to a fixed pair at most one is forbidden.

Consequently any summand of size at most six, or of size seven other than P, can be removed entirely by the preceding operations. Only use the private-point operation on a summand we intend to remove completely, or when just one summand remains. This ensures that when two large summands remain in the main argument, we still have the original block graph, possibly with deleted elements.

**One summand.** With no port matroid left the edges of perfect matchings have only nonnegativity and degree equations. Remove a matching in the minimal face with the minimum weight of its used edges. Unless this finishes, a used edge vanishes and gives the unit evaluation in Observation 1. Induct on the number of positive edges.

With just one rank-three summand use the reductions above, minimizing first the number of ports, then the dimension of the minimal face of a failure. We may assume at least seven simple ports, all varying, each on at least two triples. Take m the smallest positive value of any varying edge or port bit or its complement, and f a bit attaining it. A bit is varying here if its value is strictly between zero and one. We have 3m ≤ 1. Otherwise in the fractional edge graph each participating required vertex has degree two and each port has degree one (count the unused capacity too). The resulting paths between ports have even length as ports are all on the right. Their endpoint degrees sum to one on each path, forcing six ports by total rank three.

Call a matching eligible if f = 1 and all fixed bits are respected. Put
```
s_H = 2 − p(H),       d_H = 2m − s_H
```
for each triple H, using port degrees. Only triples of positive demand are critical. Removing mass m on eligible matchings respects nonnegativity, boxes and degree constraints in the residual of mass 1−m. For the triples we need total removed incidence at least d_H. These demands are fractionally feasible because the eligible part of a representation has exactly mass m. With at most one critical triple take a maximizer of that count.

For distinct critical triples A,B in one summand let O be the set outside both in that summand. Then
```
4m > s_A + s_B = 1 + p(O) − p(A ∩ B).
```
Disjointness would give at least 1+m ≥ 4m. Otherwise their intersection point has weight at most 1−m and |O| ≥ 2. Thus |O| = 2, the summand has seven points, and d_A+d_B ≤ m. In particular each demand is less than m and no base misses two critical triples.

If no eligible matching meets all critical triples, take two missing different triples A and B, possible by fractional feasibility. If the matching missing B meets A once, take it with mass d_A and the matching missing A with mass m−d_A. This meets every demand. The residual is tight on A, so f and the slack of A give determinant ±1 in Observation 1. Interchange A and B as needed.

If both cross counts are two, write the port sets as U = {b₁,b₂,x} and V = {a₁,a₂,y} with b's in B−A, a's in A−B and x,y in O. Alternating paths in the symmetric difference pair U−V to V−U. Flipping one path retains all fixed bits and f, since these agree at the ends of the comparison. If x is paired to an a, that flip in U gives a base meeting A once. Otherwise the two flips replacing a b by an a cannot both give forbidden triples. Such triples through x together with A and B would be four triples on six points with all six pairwise intersections distinct. This is the excluded six-point system above. A valid flip gives a matching meeting A once, which either works alone or can be paired with U as before. In every removal f vanishes in the residual, strictly reducing the face dimension. This proves WUC for the one-summand matching problem.

The same argument works if critical triples occur on just one side of the original two-summand problem. In place of paths in the matching graph, take the SBO bijection on the other summand from its part in V to its part in U. Follow arrows from U elements to V elements in the same partition block and back by this bijection on the other summand. This gives disjoint paths from the first summand's U to its V, plus cycles, with common elements fixed. A path flip preserves the blocks and the other base by SBO. It preserves any prescribed common element. This gives exactly the individual flips just used. The bijection on the other summand is the only exchange hypothesis needed in this path argument.

### 2.2. The two-summand step (PROVED except for the finite check in §2.4)

Suppose Theorem O fails. Minimize the ground size and then the dimension of the minimal face of the failed point. By §2.1 all coordinates are strictly between zero and one and no triple is tight. Deleting a zero element leaves the partition form, and contraction or a tight triple reduces one summand to ranks at most two. Both sides have at least seven elements, and a side of size seven is P.

Every block has size at least two and some block has size at least three. Take an element f of minimum weight m, so 3m ≤ 1 and every weight lies in [m,1−m]. Here eligibility simply means inclusion of f. Use the same slacks and demands as in §2.1 with the two sets of triple inequalities. We seek either

- a single eligible base whose counts multiplied by m dominate the demands, or
- two eligible bases U,V with positive masses summing to m that meet all demands, with equality on some triple where the counts differ by one.

Either gives the induction step. Indeed remove this mass, divide by 1−m and use the theorem on the residual. The element f vanishes. In the second case the triple becomes tight as well, and evaluating f and the triple slack on U,V has determinant ±1. The proof never requires the residual to retain the same critical triples.

If all critical triples are on one side, §2.1 applies. With critical triples on both sides, a side having at least two must be P by the slack computation in §2.1. We first handle one critical triple on each side.

### 2.3. Two competing triples (PROVED)

Let f be on the left. Write A for the critical triple on the left and B for that on the right. The count pairs of eligible bases lie in {0,1,2}², and their convex hull contains a point dominating (d_A,d_B)/m by fractional feasibility. Take a dominating point on the Pareto boundary. A vertex works directly. On a descending edge subdivide at every available count pair. Between consecutive pairs, if either coordinate changes by one, move to the endpoint of the feasible interval determined by its lower bound. Either an available pair works or the bound holds with equality in a mixture with unit change. The only possible exception is (2,0) to (0,2) without (1,1) and with no pair positive on both coordinates. This grid calculation is also checked in `local.py`.

We exclude the exception. Take witnesses U with counts (2,0) and V with counts (0,2). In particular f is outside A. Call the five blocks other than the block of f slots. Let X be the two slots used by A in U and Y the two used by B in V. All choices below keep f. Two distinct points on a triple together with a point off it always form a base, and a fixed pair has at most one forbidden third point.

*Disjoint X and Y.* Keep U on the left. On the right use the two B points of V and the remaining right point of U, which is outside B. This meets both triples.

*One shared slot.* Write X = {a,b}, Y = {a,c} and let d,e be the remaining slots. Denote the two chosen A points by A_a,A_b, and similarly for B. Keeping U on the left, try B_c and the two right points of U in d,e. If no joint hit exists, **every** right choice in d,e gives a forbidden triple with B_c. Hence each slot has exactly one right point, off B. Each has a left point too because no block is a singleton. On the left try f, A_b and a left point of d or e. At least one choice works. On the right take B_a,B_c and the unique right point of the unused slot among d,e. This meets both.

*X = Y = {a,b}.* Rename slots so V uses c,d on the left. Write x_c,x_d for these left points and y_c,y_d,z for the right points in c,d,e of U. For i in {a,b} and j in {c,d} try
```
left     f, A_i, x_j
right    B_i', y_j', z
```
where primes indicate the other index of each pair. The forbidden left choices form a matching in the two-by-two grid, since no pair occurs on two triples. The same holds on the right. If none works, both matchings are perfect and complementary. In particular slot e has no second right point, since changing z would repair a right failure where the left works. Thus e has a left point x_e. At least one of f,A_i,x_e is a base. Use B_i',y_c,y_d on the right. This is a base because B_i' lies on a forbidden triple with z and one of y_c,y_d, and the other y cannot lie on that triple. This finishes the proof for two demands. ∎

### 2.4. Several competing triples (COMPUTER-ASSISTED)

It remains to justify the following finite assertion. If one side has at least two critical triples and the other at least one, one of the two removals in §2.2 exists. The following is the full reduction to linear real arithmetic in [demands.py](../code/oct/demands.py).

Divide all masses by m and write k = 1/m, a **real** variable at least 3. Each point weight is in [1,k−1], each summand weighs 3k and each block weighs k. Name the block of f zero. The other five blocks can be numbered in order of first use in the first summand, with unused numbers last. No tie-breaking condition on the minimum weight is imposed. The scaled demands are D_H = 2−2k+w(H). They are strictly less than 2. For two positive demands on the same side their sum is at most 1.

Use P on the first side. On each P side in the check assign all seven labelled points to blocks. Require at least two positive demands. Keep a table indexed by a set of three distinct blocks and the vector of all five triple counts. An entry holds if **some** base with these counts uses exactly those blocks. When f is on this side it must be selected and assigned weight one. Otherwise block zero is excluded here. The table takes the disjunction over bases sharing an entry.

When both sides have multiple critical triples, interchange the summands so f is on the first. In P the three triples through 6 are spokes, and the other two are disjoint transversals. One can simultaneously permute the spoke pairs and swap the transversals. A critical pair cannot be disjoint. Thus up to independent relabelling on each side a critical pair has indices (1,0) or (1,2) in the displayed zero-based list for P. This gives the four jobs 00, 02, 20, 22. Additional critical triples are allowed.

When the second side has just one critical triple H, the jobs `left` and `right` distinguish the side of f. Here the number of elements on the second side is unbounded. Model it as follows.

1. Assign the three H points individually in nondecreasing block order. In each block j let u_j be the total weight of the other points on this side. It is zero or at least one. There are at least four points outside H. Use the necessary bound that the sum of the values 0,1,2,4 assigned respectively to u_j in {0}, [1,2), [2,3), [3,∞) is at least four. Indeed each value bounds the number in that group capped at four. When f is on this side either mark it among the H points or require u₀ = 1 or u₀ ≥ 2 and select it as the sole available off-line choice in slot zero. In either case restrict that slot to f.
2. Within each set of three distinct allowed blocks specify which slots use H and which use points outside H. There must be a point available in each specified group. With two H points this always gives a base. With zero or one, allow a Boolean variable saying every such choice is forbidden. When this variable holds each of the three groups of available points must be a singleton, since a fixed pair has at most one forbidden third point. Impose this for H groups and the necessary weight bound u_j ≤ k−1 for unforced off-line groups. Two blocked patterns cannot share two groups, because that would give two distinct forbidden triples sharing two points. The slot restricted to f counts as a singleton regardless of its original group size.
3. Record whether each count 0,1,2 can be achieved for the three blocks by any unblocked pattern. These conditions may allow fictitious second sides. Every actual side gives a model with the **exact** table by setting a block variable true precisely when the nonempty pattern has no base. No assertion about a relaxed model being realizable is needed.

Join the tables on complementary sets of blocks. An available row r of the joined table records all relevant counts of an eligible common base. Omitted inequalities on the arbitrary second side have nonpositive demand. To seek a failure impose these necessary conditions, with vector inequalities componentwise.

- If D_i exceeds an integer b, some available row has r_i > b. This follows from fractional feasibility.
- No available r satisfies r ≥ D.
- For available r,q and an index i with r_i−q_i = 1, set λ = D_i−q_i. Exclude 0 < λ < 1 and q + λ(r−q) ≥ D holding together. Such a mixture meets demand i exactly and has the required unit difference.

Only linear arithmetic is used, since the rows in each clause are constants. The program adds instances of the three conditions as needed. It terminates successfully only on UNSAT. In particular an incomplete search for cuts cannot create a certificate of success. All jobs must first admit a model before adding cuts.

| job | left | right | 00 | 02 | 20 | 22 |
|---|---:|---:|---:|---:|---:|---:|
| refinement rounds in the recorded run | 50 | 26 | 88 | 83 | 74 | 66 |
| Z3 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT |
| cvc5 | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT |

For cvc5 we re-emit the original axioms and the selected clauses into a fresh solver, without learned facts. Thus two engines check unsatisfiability, sharing one encoding. This excludes every remaining failure of §2.2, proving Theorem O and Corollary O2. ∎

### 2.5. Limits and checks

- **Controls.** The four triples of the graphic matroid of K₄ give precisely the forbidden configuration on six points. It fails the SBO test in the small-core enumeration and would also invalidate the flip proof. The binary ten-vertex example has no such summand and block description. The proof uses the matroid inequalities, the local geometry of triples and SBO. IDP by itself does not give the argument.
- **Failed approaches and verification.** The independent-support approach fails in §1. An early solver prototype overwrote entries having the same counts, yielding spurious candidate failures. The final code uses an explicit disjunction for each table entry. The five triple counts take only 23 different values on the 30 bases of P. A preliminary run with a unique lightest element was superseded by the checks above allowing all ties. Reproduction instructions are in [code/oct](../code/oct/README.md).
- **Open.** Longer lines invalidate the argument about singleton groups. A third summand changes the six-block argument and the number of simultaneous demands. No result here handles general separations with three crossing blocks, arbitrary split-rigid partners or all SBO pairs. These are internally checked research drafts.
