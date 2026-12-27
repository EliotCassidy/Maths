# Two return arcs through several shared blocks

## Summary

- **PROVED, Theorem JT (§§1–3).** A ring of stages with two binary arcs between consecutive stages admits a weak unimodular cover (WUC) under local tests. The same two paths can visit arbitrarily many shared blocks. We maximize the mass using both lanes, cut the ring at a stage attaining the smallest upper bound, and reconstruct all state weights integrally. No independence of the supports on the unlabelled local choices is required.
- **PROVED, flow connectors (§3).** A stage can be any binary flow system with prescribed integral internal balances, two entrances and two exits. Internal cycles, bottlenecks, branching and merging in any order are allowed. A cut formula determines the maximum double mass. At equality the two ends of the single paths can be paired freely.
- **COMPUTER-ASSISTED, JT+ (§§4–5).** For every h ≥ 1 we obtain WUC and affine ICP in every degree for connected split-rigid non-gammoid SBO pairs on 81h elements of rank 36h, corank 45h and dimension 81h−1. Neither partner has a product separation with both sides of size at least two. There are exactly **two** necessary return arcs, independent of h. Both can be active through all h shared blocks simultaneously. The representatives are obtained by finite descent preserving the full intersection.
- **EXACT obstruction (§4).** At a degree-two target one of the three complementary state pairs has maximum common weight 1/2. Even these rank-four SBO seeds rule out a proof requiring every state maximum to be integral. The proof uses two specific maxima.
- **OPEN.** The two-return case with unrestricted interactions between shared blocks remains open. In particular a path may bypass a shared block and rejoin after another. We have no general reduction to stages with two arcs between them and no general proof of the local tests. The general SBO conjecture is unresolved.

[Code, arithmetic checks and logs](../code/lanes/README.md). These are internal research results.

## 1. Cutting the ring at a limiting stage (PROVED)

### Setup

Arrange finitely many stages cyclically. Each stage has two entrance bits, two exit bits and private binary coordinates. Its allowed choices have equal entrance and exit counts, called the throughput. The exit bits of one stage are the entrance bits of the next, up to a fixed permutation. These boundary bits are retained. The global polytope is the convex hull of all compatible choices. Empty systems can be ignored.

The six states at a stage are empty, double, and four single transitions from an entrance to an exit. The **tagged** version of a local choice appends the unit vector of its state. A tagged representation specifies all six masses. The boundary bits alone usually do not.

For a real nonnegative combination of global choices write k for its positive mass and q for the common throughput total. Let z denote the mass of terms with throughput two. Such a term uses both lanes at every boundary. At each boundary with totals p and q−p, the four masses for empty, double, first only, second only must be
```
k−q+z,    z,    p−z,    q−p−z.
```
Thus the common lower bound on z is L = max(0,q−k). We work with real masses even when k is an integer.

A support is saturated if an integral homogenized image of signed real coefficients forces all coefficients integral. We require affine independence too, checked by zero image forcing zero coefficients. A WUC covers every point by such simplices and immediately yields affine ICP by scaling. All recovery below is on the chosen support. A linear inequality tight at a positive combination is an equation on each used column, so is also an equation on signed combinations there.

### Theorem JT

Allow each stage to be either a six-state system passing §2 or a flow connector of §3. Then the global polytope has WUC. There is no bound on the number, sizes or ranks of the stages.

We state the common proof first. Each stage gives an upper bound D on z, at most the smallest incident lane total and at least L. The following three properties are proved separately below.

1. Every z in [L,D] can be used at that stage with the original local means. Away from the cut we can choose a local list whose signed coefficients are integrally recoverable from the local image and the empty, single and double totals. This includes zero recovery.
2. On lists realizing D, the double mass is recoverable by a homogeneous integer linear formula from the untagged local image alone. We only need this on the support used at equality.
3. At z = D the stage can close a chain with **any** joint distribution of the entrance and exit of the single terms having the prescribed margins. For a tagged stage the local coefficients are recovered given these transition totals. For a flow connector we will attach two separate pieces on single terms.

Choose z equal to the smallest of the upper bounds, and designate one minimizing stage for closure. Represent every other stage by property 1. Assemble these lists along the open chain by matching within each of the four boundary states. Margins agree by the displayed formulas. Match two positive entries by the smaller remaining weight until one list is exhausted. This gives a forest on the lists, since the first edge of any cycle would have exhausted an endpoint. Given the signed incident totals, leaf subtraction recovers all pair weights integrally. Iterate with the current prefixes.

The chain determines a joint table at the closing stage. For a ring of just one stage use the identity wires or their prescribed permutation as the chain, with one term per positive boundary state. Use property 3 to close, coupling by the six states in the tagged case. In the flow case follow §3. This gives a positive representation of the original target.

For signed coefficients with integral global image, first recover z at the closing stage by property 2. Hence all boundary state totals are integral. Recover each open-stage list by property 1, then recover the chain coefficients by the forests in assembly order. Now the closing table is integral, including the two separate lane labels on every single term. Recover the closing lists and the final forest coefficients. All steps send zero to zero. This proves JT subject to the properties. ∎

## 2. The six-state test (PROVED)

Group the six states into three opposite pairs, numbered 0,1,2. Pair 0 is empty and double. Pair 1 is the two straight single transitions and pair 2 the two crossed ones, after choosing lane names locally. Require the following.

- The tagged polytope has WUC in the private and tag coordinates.
- Two local choices in opposite states can be replaced by two choices in a different opposite pair preserving the sum of the private coordinates.
- A complete inequality description of the tagged cone consists of nonnegative tag masses and homogeneous integer rows. For each row written as
  ```
  a·x + Σ b_s λ_s ≥ 0
  ```
  with private totals x and state masses λ, let B_j be the sum of b on opposite pair j. Apart from rows with all three sums equal, two sums must tie for maximum. If the unique smaller sum is B_0 or B_1, require the difference from the maximum to be one. For B_2 the positive difference may be larger. A mass coefficient can be added to all b_s, and equations can be included as two rows.

For a JS block with two entrances and two exits and SBO seeds, the replacement property follows from strong orderings. View each gate occurrence and each diagonal as separate port copies, using parallel extensions. Between two choices match the differing left base elements by a strong ordering and likewise the differing right elements. Common copies are fixed. Join corresponding differing diagonal copies across the two sides. There are four unmatched gate ends, making two open paths in addition to possible cycles. Switch one path in both choices. Each side performs a subset of its allowed exchanges and the diagonal bits remain consistent. Exactly two of the four differing gate bits switch, giving a different opposite pair and preserving the sum. The same argument works through internal matching edges with just these four open ends.

### Computing the bounds

For fixed boundary totals the difference of the two weights in each pair is known integrally. Empty minus double is k−q. If the first entrance and exit totals are p and r, straight first-first minus second-second is p+r−q, and crossed first-second minus second-first is p−r. Put the positive excess on the larger state in each pair, calling these six quantities e_s. Choose either convention at a tie. Every table is uniquely
```
λ_s = e_s + t_j       for state s in pair j,
t_0 + t_1 + t_2 = S,   t_j ≥ 0.
```
Here t_0 = z−L. The value S is integral linear in the data on this choice of signs. For example sum the three states using the first entrance (double and two singles), and subtract their three excesses from p. This uses exactly one state per pair.

After substituting and using the sum equation, a row with unequal sums is exactly an upper bound on the t_j with the smallest B_j. Write C_j for the smallest such bound, capped at S, using S when none occurs. Constant tests hold by local feasibility. In particular C_0 and C_1 use integral formulas, since no division is needed. The bound C_2 may be fractional.

For any two indices i,j one has C_i+C_j ≥ S. Indeed a feasible representation minimizing the remaining t_l cannot have both weights of pair l positive. Otherwise switch a small equal mass by the replacement property, reducing t_l. Thus some feasible table uses t_l = 0. This is the triangle argument of [J §2](histogram_REPORT.md#why-independent-local-supports-can-disagree).

It follows that D = L+C_0 is attainable, and every smaller z down to L is attainable. For fixed t_0 on an open stage take
```
t_1 = min(C_1, S−t_0),       t_2 = S−t_0−t_1.
```
Indeed t_2 ≤ C_2 since C_1+C_2 ≥ S. At t_0 = C_0 both other caps are at least S−C_0. Thus **every** nonnegative table with those margins and z is feasible. This gives the freedom required for closure.

### Signed recovery

At a limiting stage, either t_0 = S or a row with unit difference is tight. The first case sets t_1 and t_2 to zero. The second recovers t_0 from the tight equation. This recovers z from the original image. At an open stage with z already recovered, the choice of t_1 either sets t_2 to zero or uses a tight row with unit difference. Thus all six tag totals are recovered integrally. On signed combinations the excess expressions use the originally chosen signs, without reevaluating any comparisons. A zero remainder means the state designated as smaller had zero weight and is absent on the support. These observations justify the formulas also at ties. Use tagged WUC on each chosen table. At closure the table is supplied by the open chain. Local saturation and independence now give precisely the coefficient recovery of §1. ∎

## 3. Arbitrary flow connectors (PROVED)

Take a directed graph with source s having just two outgoing boundary arcs, sink t having just two incoming boundary arcs, and no other incidences at s,t. A choice is a binary flow with prescribed integral net outflows b at the other nodes, summing to zero. Set b_s = b_t = 0. Keep all arc coordinates. For total image y of mass k, write div for net outflow and ε for the vector +1 at s and −1 at t. Then
```
0 ≤ y ≤ k,       div y = k b + q ε.
```
Internal cycles and parallel arcs are permitted. The graph need not be a union of trees.

We use two elementary flow facts. A box-constrained flow polytope with integral bounds and balances has integral vertices. The arcs not at bounds form an undirected forest at a vertex, since a signed cycle permits perturbations of both signs. With general bounds, leaf subtraction therefore recovers a chosen vertex integrally from the bounds and balances, on the face keeping its active bounds fixed. For zero-one boxes there is also WUC. Take a vertex on the minimal face and remove it with the minimum mass of a literal it uses (arc or complement). The residual obeys the scaled boxes and balances and either finishes or fixes a new bit. The vanished literal recovers the weight. Induction proves saturation and independence.

### The double mass is a cut minimum

For every node subset U containing s but not t let O and I be its leaving and entering arcs. Choose P ⊆ O and Q ⊆ I with
```
|P| − |Q| = b(U)+1.
```
Define
```
g = y(O−P) + k |Q| − y(Q).
```
Let D be the minimum of these g over all choices. The source cut bounds D by each entrance total, and the complement of the sink gives both exit bounds. On a single binary column of throughput j, g is nonnegative and at least j−1 by the balance equation. Thus any double mass is at most D, and D ≥ L.

For any L ≤ z ≤ D, seek the contribution w of the double terms:
```
div w = z (b+2ε),
max(0, y−k+z) ≤ w ≤ min(y,z).
```
The bounds are consistent. The cut test for bounded flows is that prescribed net outflow on any subset is at most the sum of outgoing upper bounds minus incoming lower bounds. This follows by subtracting lower bounds and applying max-flow min-cut with one auxiliary source supplying the positive balances and one sink collecting the negative ones. Expanding the choices of bounds on an arbitrary subset U gives all tests
```
z m ≤ g,       m = b(U)+2ε(U)−|P|+|Q|,
```
with the same formula for g and now arbitrary P ⊆ O, Q ⊆ I. The original balances give
```
g ≥ k m + (q−2k) ε(U).
```
For m ≤ 0 use g ≥ 0. For positive m and ε(U) ≤ 0 use z ≤ k. For ε(U) = 1 and m ≥ 2 use g ≥ k(m−2)+q together with 2z ≤ q. The only remaining case is m = 1 and ε(U) = 1, exactly the defining bound for D.

Choose w at a vertex. The residual y−w of mass k−z has throughput q−2z between zero and k−z. Add a return arc t to s carrying q−2z, giving balances (k−z)b. By binary box-flow integrality the residual splits into single and empty terms. To ensure recoverability, choose the contribution u of the singles at a vertex of the corresponding box-flow fibre:
```
l = q−2z,       a = k−q+z,
div u = l (b+ε),       max(0,y−w−a) ≤ u ≤ min(y−w,l).
```
This is feasible by the preceding split. Now w, u, y−w−u have binary box-flow covers at their respective masses z, l, a with throughputs 2,1,0 prescribed. Discard zero-mass groups.

Given signed integral data and the recovered z, leaf subtraction first recovers w and then u. Indeed a bound equality fixes a bit on the terms of a group or of its complement. For instance w_e = y_e−k+z means every non-double uses that arc. Thus all chosen bound equations hold under signed recombination. The three covers recover the coefficients separately. This proves property 1.

### Why the connector can close the ring

At z = D take a minimizing cut. Each double term contributes at least one to g, so tightness gives exactly one there and zero on every other term. Hence the signed double mass is g. In every single term all arcs in O−P are absent and those in Q are present. Its net outflow from U equals b(U)+1 = |P|−|Q|. This forces every arc of P present and every arc in I−Q absent. **All crossing bits are fixed among the singles.**

After fixing those bits the single flows on the two sides are independent box flows with integral balances per unit. The entrance choice belongs to the source side and the exit choice to the sink side. If a boundary arc crosses the cut its bit is already fixed. Cover the two restrictions of u separately. Attach the source-side terms to the open chain by entrance choice, then attach the sink-side terms by exit choice. Each is a forest coupling with matching margins. Attach the double and empty covers within their respective groups. This realizes any closing table and recovers all coefficients integrally by the two flow fibres, the local covers and the forests, including zero recovery. This proves properties 2 and 3 and completes JT. ∎

**EXACT checks.** [connector.py](../code/lanes/connector.py) enumerates all binary flows and their multisets through degree four on a branching and merging DAG, and through degree five on a cyclic graph and a version with nonzero balances. It compares all attainable integer double masses to the cut interval and every possible single table at the upper endpoint. [The log](../code/lanes/connector.txt) includes 411 degree-four targets on the DAG where the smallest lane total overestimates D.

### Application to transfers

In the [JS model](switch_REPORT.md#1-removing-blocks-visited-at-most-once-proved), apply its cut test first. At each removed block we have local matching covers. The remaining graph keeps the turn edges between successive arc slots. It can be read as a flow system between the retained hubs. Direct flow in the combined direction, with one capacity-one arc per original arc and one per allowed turn. At an arc slot the incoming turn total and outgoing turn total both equal its use bit, the complement of its idle edge. These are exactly flow balances, with the two ends of a connection at the respective hub gates. This gives an integral affine correspondence to the JS matching coordinates. A direct wire can be subdivided into two arcs with equal bits.

Whenever these connections group into two-entrance two-exit connectors in cyclic order, JT applies with the retained hub choices (diagonals and gate bits) as intervening stages. The connector graphs can be arbitrary inside this grouping. The JS forest couplings then attach the removed blocks. Finally the [JC fibre argument](cycle_REPORT.md#keep-the-transfer-bits-before-projecting) projects to the real common bases. In brief, fix the visible middle edges at a fibre vertex of the global matching model. Tight rank chains give integer node totals, and hidden positive edges form a forest since a cycle allows alternating perturbation. Leaf subtraction on this minimal face recovers all hidden totals integrally. Thus the cover projects with saturation and independence.

For a special case, suppose every block has two entrances and two exits and deleting two arcs makes the graph acyclic. In a topological ordering of the remainder the first block needs both deleted arcs entering, and the last needs both leaving. Every proper prefix then has exactly two forward arcs leaving, by equality of the original degrees. The next block must receive both of them. Thus the graph is a ring of consecutive two-lane stages. The same applies to the shared portion of a circulation after discarding arcs that never occur, whenever the indicated degree and return tests hold. This observation alone does not impose that degree pattern on a general two-return graph.

## 4. A six-state certificate and a fractional maximum

### The rank-four hub (COMPUTER-ASSISTED)

Take the [rank-four seeds A,B of JC+](cycle_REPORT.md#seeds-and-local-cover-inputs) on symbols 0 through 8. The two outgoing gates are 0,2 and the incoming gates 1,3. Write a single state by **outgoing then incoming** symbol. Use tag order
```
empty, double, 01, 23, 03, 21.
```
For a state with outgoing set O and incoming set I use every diagonal subset d disjoint from both such that d ∪ O is an A-base and d ∪ I a B-base. [inputs.py](../code/lanes/inputs.py) compares this definition with the JS graph, forgetting the internal pairing for a double. The group sizes are 90, 8, 25, 26, 22 and 27. The two possible double pairings give exactly the same diagonal sets.

Use fourteen coordinates, the first eight diagonal bits and all six tags. Their integer span recovers the mass as the tag sum and the omitted diagonal bit by the equation that the diagonal size plus throughput is four. Thus a determinant-one cone in these coordinates gives a saturated simplex in the original coordinates.

**Facets.** Compute the dual of the cone on the 198 columns by incremental double description. Start with fourteen independent inequalities, maintaining rays of their dual basis by integer elimination with gcd normalization. Add each remaining inequality, keeping nonnegative rays and intersecting each adjacent pair of strictly opposite signs with its hyperplane. This is exhaustive since a new extreme ray must come from a two-dimensional face. Two old rays are adjacent precisely when no third ray vanishes on all their common tight rows. Indeed those equalities give the smallest face containing the pair. The code stores the complementary masks of strict inequalities, uses the necessary twelve common rows as a prefilter and verifies all final masks and primitive normals. All operations here use Python integers.

There are 97 facets. Apart from the six tag inequalities, the counts by (B_0,B_1,B_2) after subtracting their minimum are

| Triple | Count |
|---|---:|
| (0,0,0) | 33 |
| (0,1,1) | 14 |
| (1,0,1) | 11 |
| (1,1,0) | 27 |
| (2,2,0) | 6 |

These pass §2, including the distinction between the last two pairs. The replacement property holds by SBO, verified on the seeds by [the rerun checks](../code/routing/README.md).

**Cover.** [cover.cpp](../code/lanes/cover.cpp) recursively covers a face by cones from one chosen vertex to its nonincident facets. This covers the face by extending rays from the vertex to the opposite boundary. Facets of a face are its inclusion-maximal proper intersections with parent facets. For a face of homogeneous rank k each facet needs at least k−1 columns. The cost function for choosing the vertex affects search order only. Stop at a simplex and compute its determinant and scaled inverse by fraction-free Gauss–Jordan elimination with row interchanges. Check the inverse identity explicitly.

For a nonunit simplex matrix M with absolute determinant D and integer inverse numerator B = D M⁻¹, try a configuration column v and write a = Bv. For every i with a_i positive replace column i by v. These cones together cover M's cone. Indeed for nonnegative weights c subtract v with coefficient min over positive a_i of D c_i/a_i. At least one corresponding coefficient vanishes and none becomes negative. The new absolute determinant is a_i. Its inverse numerator keeps row i of B and replaces each other row j by
```
(a_i B_j − a_j B_i) / D.
```
This follows by multiplication with the replacement matrix. The checker accepts only if every positive replacement is unit or recursively certified. It permits some equal-determinant steps with finite search limits. Reaching a limit cannot certify a branch.

All divisions in elimination and replacement are checked for zero remainder. Matrix entries are bounded by 10⁶ after every exact division. Products and differences in those updates use signed 64-bit integers, bounded in absolute value by 2·10¹². Dot products with binary columns and the inverse checks have at most fourteen terms of magnitude at most 10⁶. Facet coefficients are checked to have magnitude at most 100, so even the vertex-ordering scores are below 256·140001. All assertions must be enabled.

[The runs](../code/lanes/cover.txt) give the following counts. These are two orders of the same proof program.

| Order | Initial simplices | Nonunit | Largest index | Uncovered |
|---|---:|---:|---:|---:|
| Normal | 1,210,642 | 9,309 | 3 | 0 |
| Reversed | 1,210,248 | 9,703 | 3 | 0 |

This proves tagged WUC. The [earlier JS proof](switch_REPORT.md) used the four individual turn edges. Its cover alone would not give the present certificate, since the double tag is a joint event.

### Why the choice of maximum matters (EXACT)

Give every gate mass one at total mass two. Take diagonal totals in symbol order
```
(0,1,0,1,2,1,1,0,0).
```
The three pairs have equal weights within each pair, with t_0+t_1+t_2 = 1. The following valid row, checked on every column, uses the first eight diagonal bits x and all six tags λ:
```
−2x_1 − x_2 − x_3 − 2x_4 − x_5 + (6,3,4,5,4,3)·λ ≥ 0.
```
It gives 8 ≤ 9−2t_2. Equality holds using half a copy each of diagonal masks 58,48,82,88 in states empty, double, 03,21 respectively. Thus the maximum of t_2 is exactly 1/2. Integer decompositions exist. For instance masks 58,80 in empty and double give the target, as do 56,82 in states 01,23. These also demonstrate that the two unit-slope maxima can each reach one here. This is a failure of a particular recovery rule, not of ICP.

## 5. The same two paths through h hubs (COMPUTER-ASSISTED)

**Theorem JT+.** The family in the summary exists for every positive h.

Use h modules indexed cyclically with nine blocks 0 through 8 per module, each with the seeds in §4. In combined directions use
```
C    01  15  56  63  23  28  78  74  40
D    02  27  78  84  14  16  56  53  30
```
Here ab goes from block a to b. **Only 40 and 30 advance to the next module.** In particular both copies of 56 stay inside their module. The physical systems are C as given and D reversed. This changes where the [JS+ modules](switch_REPORT.md#4-a-ring-of-two-path-examples-computer-assisted) are joined. At h = 1 the two constructions coincide.

At 0 label the outgoing gates to 1,2 by 0,2 and the incoming gates from 3,4 by 1,3 respectively. Order other incidences within each direction by C before D then list position. The branching blocks 1,2,5,7 have incoming gate 1 and outgoing gates 0,2,3. The merging blocks 3,4,6,8 have outgoing gate 0 and incoming gates 1,2,3. As in JS, each physical system gives an SBO matroid by direct sums, principal extensions and rank-preserving deletion.

Deleting just the two advancing arcs of the last module leaves a DAG ordered by module and then layers 0 / 1,2 / 5,7 / 6,8 / 3,4. The routes following 0,1,6,3,0 and 0,2,8,4,0 around the ring give two arc-disjoint cycles. They can occur together, using the double state at every hub. Every displayed turn has a witness by §4 and the [JR star counts](routing_REPORT.md#4-exact-local-cover-proofs-computer-assisted). Thus two deletions are necessary. All branching and merging blocks have the two JC star covers verified again in the routing runs. Their networks between hubs are connectors of §3. Apply JT alternating the h hubs with those connectors. This proves WUC in the original intersection.

**Cuts and descent.** Ignoring directions, C traverses 0,1,5,6,3,2,8,7,4,0, advancing at 40. D traverses 0,2,7,8,4,1,6,5,3,0, advancing at 30. Each is one simple cycle of length 9h. The entries at zero-based indices 4 and 6 in each list disagree with the traversal, the other seven agree. Reversing the physical direction of D only exchanges the classes. In C the disagreeing arcs 23 and 78 cannot both be used, since they require different branches after 2. The agreeing arcs 28 and 74 have the same conflict. In D the disagreeing arcs 14 and 56 require different branches after 1, as do the agreeing arcs 16 and 53. Thus every common base misses an arc of each class in each partner.

By the [two-arc cycle lemma](switch_REPORT.md#3-descent-when-a-traversal-class-has-only-two-arcs-proved), independently descend in both matroids while retaining all those bases. The required hypotheses on the seeds, including their two-bit prescriptions, split rigidity and product tests, were rechecked. A split strictly reduces the base count of the partner being changed, and the lemma ensures one SBO half retains all required bases. No new common base can be created. Matroid intersection gives the same polytope after descent. The resulting partners are connected and split-rigid, with no nontrivial product cut. Both have the non-gammoid seed minors of [JR §5](routing_REPORT.md#5-which-matroids-could-represent-the-same-common-bases-proved-with-exact-inputs). This is an existence argument for the representatives. Split rigidity of the initial transfer systems is not assumed.

**Dimension.** Both physical cycles have mixed directions. Minimize block counts weighted by a topological numbering of physical C. This exposes the product of 9h seed intersections, since C must then be inactive and zero imbalances force D inactive as well. This gives 8·9h directions and also [JX](routing_REPORT.md#6-a-lower-bound-for-single-matching-lifts-proved) cost at least 9h+1 for one matching lift by individual edge bits and complements. Every arc belongs to a realizable directed cycle, by choosing a path through its module and continuing through the remaining modules. All simple directed cycles are realizable since each required single turn has positive count. Their sum is a positive circulation, so their span contains every signed circulation by shifting to nonnegativity and decomposing into cycles. Each zero-sum block change is the physical incidence of signed flows separately on C and D by connectivity. Together these give a signed combined circulation since D is reversed. Thus there are 9h−1 additional independent block directions. This gives dimension 81h−1 at rank 36h and corank 45h. ∎

**EXACT counts.** Between two hubs there are ten choices of one bridge, with multiplicities 4,1,1,4 in the two-by-two array. There are 4·4+1·1 choices of a disjoint pair. Every hub allows every boundary state of matching size. Hence there are 1+10^h+17^h transfer states. They have distinct block changes by protected recovery on each physical cycle.

[ring.py](../code/lanes/ring.py) builds a four-by-four matrix T indexed by empty, first, second, both on the incoming wires. For each transition it sums the products of the hub and eight star counts over bridge choices giving the next incoming state. By cyclic multiplication the common-base count is trace(T^h). For h = 1,2 the script separately enumerates all transfer subsets per partner, joins them by equal block changes and compares the sets of real outputs at every block against the diagrams. The results agree with the matrix.

| Shared blocks | Return arcs | Transfer states | Common bases |
|---:|---:|---:|---:|
| 1 | 2 | 28 | 415,651,420,391,125,000 |
| 2 | 2 | 390 | 150,880,543,665,638,242,247,427,203,125,000,000 |

**Controls and scope.** The same cone program rejects both the graphic opposite-pairs tetrahedron and the [ten-vertex IDP control](alln_REPORT.md#1-theorem-d6) in binary coordinates. A rejection alone only signals a failed cover search. JT uses complete local descriptions and saturated covers, with the first two maxima recovered integrally. It does not infer a cover from IDP. With shared blocks that cannot be put into cyclic order separated by two wires, one could try grouping them and checking a larger six-state cone. The argument does not guarantee its slopes or tagged cover. Even the empty state of a single block can contain a general common-base problem if no seed restriction is imposed.
