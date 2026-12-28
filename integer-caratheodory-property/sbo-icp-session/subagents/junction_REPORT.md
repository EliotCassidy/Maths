# Splitting a network of four-terminal blocks on one edge

## Summary

- **PROVED, Theorem JU (§§1–4).** The two-arc boundaries of [JT](lanes_REPORT.md) can be removed entirely under a stronger local slope test. Connect any number of six-state blocks by any binary flow network, including cycles, bypasses and parallel arcs. Require tagged WUC, opposite replacement and unit differences in the tagged inequalities. **One block may use JT's original test**, allowing a nonunit difference on one opposite pair. The whole system has a weak unimodular cover (WUC), hence affine ICP in every degree. There is no bound on rank or on the number of return arcs.
- **PROVED, capped orientations (§§2–3).** At a four-terminal block the sum of the three deficits from the unconstrained maxima is at most the free mass. This stronger inequality survives a recursive split. A vertex of the split polytope is recovered by forest elimination. The second branch spends what the first actually leaves, which makes the tight equations work for arbitrary signed coefficients.
- **PROVED, JU-I (§6).** At an integral target allow the original JT test at every hub. Affine ICP follows if at most one hub has both a nonintegral cap and another cap below the free mass. More generally the proof bounds the dimension of the space of dependencies.
- **COMPUTER-ASSISTED, JU+ (§5).** For every h ≥ 1 we obtain connected split-rigid non-gammoid SBO pairs on 99h symbols of rank 44h, corank 55h and intersection dimension 99h−1, without individual nontrivial product cuts. They have WUC. Two return arcs are necessary and sufficient. In each module two shared blocks can each be visited twice while bypassing the other. The construction uses a new assignment of gates on the earlier rank-four seeds.
- **EXACT.** [Checks and logs](../code/junction/README.md) include all 202 local columns, a comparison with physical transfers giving 38 patterns at h = 1, and small integer tests of the recursion including the exceptional bound.
- **OPEN.** With several blocks having nonunit differences, JT still covers its ring case. JU gives no general way to avoid all such rows at once. Higher valence shared blocks and arbitrary local seed intersections also remain open. This leaves unrestricted two-return networks and the general SBO conjecture unresolved.

These are internal research results.

## 1. Statement and local coordinates (PROVED)

Use a finite graph with a bit at each edge end. Exactly one end of each edge is selected. Keep the edge bits (one end suffices). Ordinary nodes prescribe an integer number of selected ends. A special node, called a hub, has four ends and chooses two, together with a private binary vector from a finite list for that pair. All private vectors are kept. A state is a two-subset X of the four terminals. Its opposite is the complementary pair Xᶜ. There are three types j, each consisting of two opposite states. The **tagged** list appends one of six unit vectors to each private choice, according to its state.

In flow language, select an outgoing end when the arc is used and an incoming end when it is unused. At an ordinary node the prescribed count is indegree plus prescribed net outflow. A hub with two entrances and two exits has the six states of JT, with the two incoming bits complemented. This correspondence is integral affine in both directions. The choice of ordinary nodes and connections is unrestricted. A loop can be subdivided using a degree-two ordinary node of count one.

**Theorem JU.** The convex hull of compatible choices has WUC under the following tests at each hub.

1. The tagged list has WUC.
2. Two choices in opposite states can be replaced by two choices of another opposite type preserving the private sum.
3. The tagged cone has a complete description by nonnegative tag masses and homogeneous integer rows
   ```
   a·x + Σ b_X λ_X ≥ 0,
   ```
   where x is the private total and λ the tag totals. For each row the sums B_j of the two coefficients in each type are either all equal or two tie for maximum and the third is smaller by one. At **one** hub, for **one** type, allow any positive difference when that type is the smaller one.

Equations can be included in both signs. The proof also gives a pointwise version. At the point in question only caps strictly below the free mass need an attaining row with unit difference, except for the one allowed exception.

For WUC it suffices to find a representation with positive weights in which any signed real coefficients giving integral total mass and integral image are integral, and zero data force zero coefficients. These properties give saturation and affine independence respectively. Scaling at an integral target then gives affine ICP.

### The deficit inequality

Write k for positive real mass, b_i for the total selection of terminal i (using b here for margins), so Σ b_i = 2k. Set
```
e_X = max(0,b(X)−k),           λ_X = e_X + t_j    (X of type j).
```
Indeed λ_X−λ_Xᶜ = b(X)−k. The three nonnegative remainders t_j sum to S = b_i−Σ_{X containing i} e_X for any i. Conversely these equations give all nonnegative tables with the stated margins. Throughout signed recovery freeze the branch of every maximum at the original positive target, choosing consistently at ties. In particular use e_X = b(X)−k on one side and e_Xᶜ = 0 on the other even at a tie. Then t_j is the weight of the state with designated zero excess. The identities hold linearly on signed combinations.

At fixed feasible private and terminal totals, substituting in test 3 gives constant tests and upper bounds on individual t_j. Let C_j be the minimum of these bounds and S. The feasible tables are exactly
```
Σ t_j = S,         0 ≤ t_j ≤ C_j.
```
For a tight bound C_j < S from a unit difference, the signed t_j is integral whenever the private image, terminal totals and mass are integral. Indeed, the row is tight on every used tagged choice by nonnegativity. Substitute the frozen expressions, replacing the common maximum coefficient times Σ t_j by that coefficient times S. This solves for t_j without division. Zero data give zero. When t_j = S the other remainders vanish by absence of their designated states, giving the same recovery.

The key extra inequality is
```
δ_j = S−C_j ≥ 0,             Σ δ_j ≤ S.                       (1)
```
Start with any feasible tagged representation. Within each type pair off equal amounts from the two opposite lists until one is exhausted, splitting real weights as needed. The paired amounts over all types total S. Each paired piece can stay in its type or move to one other type by test 2. Choose one such move per piece. For each j, **simultaneously for all pieces that can supply j**, place them in j and leave the others in their original types. The excesses are unchanged. Thus C_j is at least the sum of amounts offering j. Summing gives Σ C_j ≥ 2S, proving (1). In particular C_i+C_j ≥ S for different indices.

## 2. The orientation problem and its split (PROVED)

Ignore private choices for now. Specify margins at every end between 0 and k, summing to k on each edge and to the prescribed count times k at every node. At each hub impose arbitrary caps in [0,S] satisfying (1). Here S and e are computed just from the margins. A representation is a weighted list of integral orientations of the prescribed counts, with the given margins, whose **aggregate** hub tables respect the caps.

**Orientation lemma.** There is such a representation with the following recovery guarantee. Supply the signed mass, edge totals and, for every tight cap below S, the signed remainder of that type. One specified hub-type may be omitted. Integral supplied data force integral coefficients on the list, and zero data force zero coefficients. No cap itself has to be integral.

### Existence before recovery

The margins at a single hub always admit a table without caps. The box section with coordinate sum two at unit mass has binary vertices, since two fractional coordinates can be perturbed against each other. In particular S ≥ 0. For a useful normal form order the margins decreasingly. If the second and third sum to at most k then every positive excess is incident to terminal 1. Otherwise complement all four bits and reorder. This interchanges opposite states, preserving the remainders, and again makes all excesses incident to the largest terminal. In this form, writing e_j for the excess at pair 1j with j = 2,3,4,
```
b_1 = S + Σ e_j,        b_j = S + e_j,        k = 2S + Σ e_j.
```
In particular S is the smallest of the eight literal totals b_i and k−b_i in either convention.

Split the hub's two selections into one red and one blue. Put all b_1 on red. Distribute S more red among the other three terminals in amounts a_j ≥ δ_{type(1j)} summing to S, possible by (1). Fill the remaining margins with blue. Each colour has mass k. In any realization respecting these colours, pair 1j has mass at most the blue total at j, namely S+e_j−a_j ≤ e_j+C_{type(1j)}.

All colour margins can be realized together. Make a node demanding one unit for each original edge and let ordinary nodes supply their prescribed counts. Use two supply nodes of one unit at each uncomplemented hub, feeding its terminals, each of which can send at most one unit to its edge node. At a complemented hub each terminal instead supplies one unit, sending it either to its edge node (original selection) or to a red or blue demand node (complemented selection), each colour demanding one unit. All connections have unit capacity, including the direct ordinary incidences. The proposed totals divided by k give a feasible flow. With integral balances all vertices are integral, since arcs strictly between bounds form a forest at a vertex by cycle perturbation and leaf subtraction then determines integral flows. A convex decomposition and scaling now give the required list. Colours are discarded. No signed recovery of colour totals is asserted.

### Splitting one edge

If all bits are constant use one orientation. Otherwise choose a varying end f of total z, with 0 < z < k. If there is an exceptional hub with S > 0, choose f there, possible by the literal formula. When S = 0 the exception is unnecessary.

Seek the totals w of the group selecting f. Write b for all original end totals and r = b−w for the other group. Require the edge and node sum equations at mass z, w_f = z, and
```
max(0,b_i−k+z) ≤ w_i ≤ min(z,b_i),
w(X) ≤ z + e_X + C_j                 (all hub states X of type j).       (2)
```
The second group's analogous bound follows from the one for Xᶜ since w(Xᶜ) = 2z−w(X) and e_X−e_Xᶜ = b(X)−k. Any feasible list from above supplies such a split by grouping terms. In fact w(X)−z counts the first group's mass on X minus that on Xᶜ.

Write primes for the quantities e,S,t at w,z and double primes for those at r,k−z. Put
```
m_j = e'_X + e''_X − e_X = e'_{Xᶜ} + e''_{Xᶜ} − e_{Xᶜ}.
```
Equality follows by subtraction and nonnegativity by the positive-part inequality. Then
```
S = S' + S'' + Σ m_j,          t_j = m_j + t'_j + t''_j.              (3)
```
The first identity follows by summing at one terminal, the second by adding tables. The pair bounds in (2) are equivalent to m_j ≤ C_j. Indeed for A = w(X)−z and B = r(X)−(k−z), m_j is the smaller absolute value for opposite signs and zero for like signs. Equivalently it is max(0,A−e_X,−A−e_{Xᶜ}).

For the exception drop **both** bounds of that type and take a vertex minimizing its m_j. At that hub f is fixed in each child, so S' = S'' = 0. The table is determined linearly from w and b. For instance the mass of pair fi is w_i, hence m_{type(fi)} = w_i−e_{fi}. Thus this is a linear objective up to a constant. The minimum satisfies the dropped bounds by existence of a fully feasible split. Without an exception choose any vertex. In either case extremality refers to the system **without** any omitted rows.

### Spending the caps

For the first group use caps min(S', C_j−m_j). After representing it use for the second
```
min(S'', C_j−m_j−t'_j).
```
Both systems satisfy (1). To see this in one calculation, subtract amounts n_j ≥ 0 with n_j ≤ C_j and Σ n_j = N ≤ S. At size T = S−N the deficits after clamping are
```
max(0, δ_j−N+n_j).
```
One positive deficit is at most T by n_j ≤ C_j. If at least two are positive their sum is at most S−2N+N = T by (1). For the second group use n = m+t'. For the first, first subtract m, obtaining size S'+S'', then decrease the size to S' with caps clamped again. Decreasing the size by d decreases each still positive deficit by d, preserving the inequality. The final table respects the original caps by (3).

Apply the orientation lemma recursively to the first group, then the second, with no exception in either. The number of varying edges strictly decreases in both. This constructs a positive list. It remains to justify the claimed recovery.

## 3. Recovering a split vertex (PROVED)

Use arbitrary signed coefficients on the final list. Quantities with hats denote their signed images. In particular ẑ is known from end f. We show that the supplied data in the orientation lemma recover the signed w integrally. The actual vertex and the positive list are used to choose equations, never to round a signed quantity.

### Which equations are available

The node and edge equations hold in each group. Each tight literal bound in (2) fixes a bit in one of the groups. For instance w_i = b_i−k+z means every term in the second group selects i. Hence the signed equation uses just the signed mass, signed z and signed end totals. Keep all such equations, including w_f = z.

If a retained pair row for X is tight at the vertex, then for the completed positive representation
```
w(X)−z = λ'_X−λ'_{Xᶜ} ≤ λ_X ≤ e_X+C_j = w(X)−z.
```
Consequently the cap is tight, the first group never uses Xᶜ and the second never uses X. On every signed combination,
```
ŵ(X) = ẑ + λ̂_X = ẑ + ê_X + t̂_j.
```
Here t̂_j is supplied if C_j < S. If C_j = S it is recovered as the signed S by absence of the other designated states. No omitted pair row is used. These equations suffice even though a cap on an aggregate table need not be a valid inequality on individual orientations.

### Why there is no division

Write l_i and u_i for the lower and upper literal bounds in (2). Two tight pair rows of different types at the same hub have the form ab and ac, with d the fourth end. Subtracting the node equation from their sum gives
```
w_a−w_d = e_ab+e_ac+C_{type(ab)}+C_{type(ac)}
        ≥ e_ab+e_ac+S = b_a−e_ad = min(b_a,k−b_d)
        ≥ u_a−l_d ≥ w_a−w_d.
```
The first inequality uses (1). The penultimate comparison follows from u_a ≤ b_a, u_a ≤ z and l_d ≥ max(0,b_d−k+z). Hence a and d are at bounds. Given the node equation and these tight literals, either pair equation implies the other at the level of homogeneous directions. Opposite pairs are already redundant modulo the node equation. Thus at most one pair equation per hub is needed after retaining all tight literals. If several types are tight, compare each with one chosen row.

Split a node having a retained pair equation into two nodes for the pair and its complement. Their totals are given by the recovered pair total and its difference from the original node total. After fixing the tight literals, the remaining unknowns are edge ends with prescribed edge sums and prescribed node sums. A free edge with one fixed end is determined immediately. The remaining graph on the split nodes is a forest. Along any undirected cycle one could perturb the two ends of each cycle edge oppositely, balancing at each node, giving a nonzero direction killing every tight equation. Small perturbations of either sign would then contradict extremality in the chosen system. This also excludes parallel cycles. Leaf subtraction now recovers ŵ integrally and sends zero to zero. The same holds for the second group's totals by subtraction.

### Why recursion needs only the supplied rows

The signed excesses in both children are now known, using the signs fixed separately at their positive targets. Thus the signed m_j in (3) are known. The identities in (3) hold with these frozen expressions. In particular they involve no comparison of signed data.

- If a first-group cap strictly below S' is tight, t'_j = C_j−m_j. Since the final table satisfies the original cap, (3) forces t''_j = 0 and t_j = C_j. The designated state for t''_j is absent. Hence the signed t'_j is recovered by subtracting the signed m_j from the signed t_j. The latter is supplied or recovered at S as above. The exceptional hub has S' = 0 if its exception was used, so no such demand arises there.
- The first recursive recovery gives all first-group coefficients. In particular **all** its signed remainders are known. If a second-group cap strictly below S'' is tight, (3) again gives t_j = C_j. Recover the signed t''_j by subtracting the signed m_j and the now known signed t'_j. Again no exceptional row is required. Apply the second recursive recovery.

The base case recovers the single coefficient from the mass. Every step preserves integrality and sends zero to zero. This proves the orientation lemma. ∎

**EXACT regression.** [split.py](../code/junction/split.py) uses multisets of actual orientations to enumerate possible integer child margins on a doubled triangle through degree five and on the complete graph on five vertices through degree three. It checks all integer cap triples satisfying (1) at those margins, choosing a lexicographic split, and repeats with each possible strict cap omitted from recovery in turn. It tests saturation by integer gcd elimination on the support with just the edge bits and the permitted tight state bits. A state bit differs from its remainder by an integral linear expression at the chosen signs, so these rows suffice. The [counts](../code/junction/split.txt) are 63,268 ordinary and 188,208 exceptional cases. In 29,394 calls on the doubled triangle the chosen support loses independence or saturation if all tag rows are discarded. A different choice of support may behave differently.

## 4. Private choices and SBO transfers (PROVED)

Start at any positive-mass target of the full system. Each local projection is feasible. Compute its caps by §1. Apply the orientation lemma omitting the possible exceptional type. The resulting aggregate table at each hub is feasible with the given private target by the complete row description. Choose a tagged WUC representation there, dropping all zero weights.

Attach the hubs successively. Within each state pair a current term and a tagged local term with the smaller of their remaining weights, continuing until the two lists are exhausted. The paired entries form a forest on the lists, since the first edge placed on a purported cycle exhausted an endpoint. This realizes the desired target with genuine compatible choices.

For integral signed image on the final support, the original private totals and end totals are integral. The necessary signed tight remainders are integral by §1. Apply the orientation lemma to recover the totals on all original orientation terms. This supplies every signed tag total, including the omitted one. Tagged saturation gives integral totals on the original local terms. In assembly order recover the coefficients of each coupling by leaf subtraction. For zero data all steps give zero by local independence and the zero case of the lemma. This proves JU. ∎

### Transfer corollary

Use the [JS transfer model](switch_REPORT.md#1-removing-blocks-visited-at-most-once-proved). After retaining both the diagonal and transfer bits, remove any blocks of maximum binary throughput at most one with the JS local covers. The remaining ordinary turn and idle connections form a binary flow network. At each arc slot the incoming and outgoing turn totals equal the use bit, which complements its idle bit. The same applies with a hub gate replacing an end. Thus the edge coordinates in the two descriptions determine one another by integral affine formulas. If all remaining blocks have two incoming and two outgoing gates and pass JU, the remaining graph has WUC with no restriction on its wiring. In particular any number of ordinary one-entrance or one-exit stars with the local covers is allowed.

For clarity, at a hub a choice consists of diagonal symbols d and active outgoing and incoming gate sets O,I. They are disjoint, and d ∪ O and d ∪ I are bases of the two seeds. The private vector records d. Opposite states differ at all four gates. To verify replacement for SBO seeds, distinguish gate and diagonal uses by parallel copies. A strong bijection of underlying bases lifts by pairing representatives, including those of common symbols. Between the two choices use such a bijection on each side and omit identical copies. Join corresponding differing diagonal copies across the sides. The resulting paths have the four differing gate occurrences as ends, with possible additional cycles. Switching along one path exchanges subsets of the strong bijections, preserves agreement of the diagonal copies and their total, and flips precisely two gate positions. The new choices are still bases on both sides, so have balanced throughput. This gives another opposite type.

The [JS assembly](switch_REPORT.md#1-removing-blocks-visited-at-most-once-proved) applies because no remaining matching uses two turns at a removed block. The local simplex coefficients there recover the turn totals before applying JU, and the final couplings are forests. For the projection to common bases, in the [JC matching model](cycle_REPORT.md#keep-the-transfer-bits-before-projecting) the visible bits complement the middle edges. At a vertex of the fibre fixing these edges, successive differences of maximal tight rank chains in the two edge matroids give node totals equal to integer rank differences. Every tight set is a union of chain blocks by intersection and union closure and maximality. Positive hidden edges between the two partitions form a forest since an alternating cycle would allow perturbations preserving the fixed coordinates and all tight rows. On the minimal face leaf subtraction thus recovers hidden totals from the visible ones and mass integrally, including zero recovery. A positive representation stays on that face. This proves WUC and affine ICP for the projected intersection.

The corollary also applies after grouping subgraphs into hubs when the grouped tagged tests are proved and all private coordinates are retained. The mere fact that deleting two arcs makes the graph acyclic does not provide those tests.

## 5. Two return arcs with bypasses (COMPUTER-ASSISTED)

**Theorem JU+.** The family stated in the summary exists for every positive integer h.

### Local input

Use the [JR rank-four seeds A and B](routing_REPORT.md#2-split-rigidity-and-the-example-construction-proved-apart-from-the-finite-seed) on 0 through 8. The rerun checks verify SBO, connectivity, split rigidity, absence of nontrivial product cuts, all two-bit prescriptions, non-gammoid minors and the eight-dimensional common-base polytope. There are 90 common bases. Use outgoing gates 0,3 and incoming gates 7,8 at a hub. In order empty, double, 07, 38, 08, 37, the six diagonal lists have sizes 90, 9, 25, 27, 25, 26. The two digits of a single state give outgoing then incoming symbol. [hubdata.py](../code/junction/hubdata.py) compares direct diagonal tests against all pairs of seed bases with those differences.

Use the first eight diagonal bits and six tags. The tags sum to the mass and the diagonal size plus throughput is four, recovering the omitted bit by an integral formula. The 202 columns have homogeneous rank fourteen. The 90 facets include the six tag inequalities. On subtracting the minimum, the opposite coefficient sums have the following counts among the others.

| Sums | Count |
|---|---:|
| (0,0,0) | 33 |
| (0,1,1) | 14 |
| (1,0,1) | 20 |
| (1,1,0) | 17 |

Thus every difference required here is one. Replacement holds by §4. The [cover runs](../code/junction/cover.txt) give tagged WUC.

| Order | Initial simplices | Nonunit | Largest index | Uncovered |
|---|---:|---:|---:|---:|
| Normal | 1,193,551 | 24,486 | 3 | 0 |
| Reversed | 1,198,315 | 19,722 | 3 | 0 |

We use exactly the [JT facet and cover algorithms with their arithmetic checks](lanes_REPORT.md#4-a-six-state-certificate-and-a-fractional-maximum). Briefly, incremental integer double description of the dual cone intersects two-dimensional faces with each new column inequality. The common tight rows give the adjacency test. Coning from a vertex to the opposite facets recursively gives simplices. For a simplex matrix M of absolute determinant D, let a = D M⁻¹v for another column v. Replacing column i by v for all positive a_i covers the old cone, by subtracting v up to the first zero coefficient. Each new index is a_i. Every required replacement branch must terminate at index one. The checker verifies the exact inverse numerators, divisions and size bounds of JT, with the same dimension and column limits. The two orders use the same code. The graphic opposite-pairs and ten-vertex IDP controls both fail the cover search as expected. No inference from IDP or from a failed search is needed.

### Construction

Take h modules cyclically, each with blocks 0 through 8 and X,Y. Write the two **combined** arc lists as follows. A string of three symbols is a two-arc path.
```
C    01  15  5X6  63  23  28  7Y8  74  40
D    02  27  7X8  84  14  16  5Y6  53  30
```
Only 40 and 30 advance to the next module. The physical systems use C and reversed D. At 0,X,Y assign outgoing gates 0,3 in C,D order and incoming gates 7,8 in C,D order. At blocks 1,2,5,7 use incoming gate 1 and outgoing gates 0,2,3. At 3,4,6,8 use outgoing gate 0 and incoming gates 1,2,3. Order incidences within a direction by C before D then list position. The latter eight blocks have the two star covers of [JR §4](routing_REPORT.md#4-exact-local-cover-proofs-computer-assisted), verified again. All incidences at a block are distinct. As in [JC](cycle_REPORT.md#1-routing-with-a-single-return-arc-proved), take direct sums of the seeds and implement each physical transfer by principal extension on its two gates followed by deletion of the old head. These operations preserve SBO and the rank stays 44h since all original bases still occur. By §4 we obtain WUC.

Deleting the two advancing arcs in the final module gives a DAG, ordered within modules by layers
```
0 / 1,2 / 5,7 / X,Y / 6,8 / 3,4.
```
The routes 0,1,6,3,0 and 0,2,8,4,0 continued around the ring give arc-disjoint cycles, so two deletions are necessary. Both routes can instead use 0,1,5,X,6,3,0 and 0,2,7,X,8,4,0 together, or replace both occurrences of X by Y. The choice can be made independently per module. All required local states have witnesses. In particular these three hubs cannot simply be separate six-state stages in JT. The double state at 0 would force the double state at every such stage. A larger grouped stage would require its own tests.

### Descent and dimension

Ignoring directions, the two traversals in each module are
```
C    0 1 5 X 6 3 2 8 Y 7 4 0
D    0 2 7 X 8 4 1 6 Y 5 3 0.
```
Each makes one simple cycle of length 11h. In combined directions the disagreeing arcs are 23, 7Y, Y8 in C and 14, 5Y, Y6 in D. Reversing the second system exchanges its traversal classes. Arcs 23 and 7Y cannot both be active, since 7 can be reached only via 2 and 2 has just one entrance. The agreeing arcs 28 and 74 conflict for the same reason. Likewise 14 and 5Y conflict, as do 16 and 53, since 5 requires the unique input through 1. Thus every common base has activations missing an arc in each class of each partner.

Apply the [JC cycle lemma](cycle_REPORT.md#2-a-cycle-lemma-for-split-rigidity-proved) separately in each partner, with at least three arcs per class. Its seed hypotheses were verified above. Each descent step keeps all protected bases in one SBO half and strictly decreases the number of bases. Every original common base survives and no new one can occur. The final partners are connected and split-rigid, with no product separation having both sides of size at least two. The seed minors persist, so both partners are non-gammoid. By matroid intersection the common-base polytope is unchanged. This establishes existence by descent, without assuming split rigidity before descent.

There are 11h blocks, with 8·11h independent directions at baseline by the seed dimensions. Every combined arc lies on a directed cycle, since each segment can be reached from 0 and continued to the next 0. Every simple directed cycle is realizable by the single states. The sum of their vectors is strictly positive, so their span contains every signed circulation by shifting to nonnegativity and decomposing into cycles. Each zero-sum vector of block changes is a physical incidence image on each traversal separately by connectivity. Together the two signed flows form a combined circulation because the second direction is reversed. Hence the block counts give 11h−1 additional independent directions. The total size is fixed, giving dimension exactly 99h−1. ∎

**EXACT check.** For h = 1, [bypass.py](../code/junction/bypass.py) joins the two physical transfer subset lists at equal block imbalances. It checks the missing traversal arcs, uniqueness by imbalance and the actual output sets at every block against the local choices. Different imbalances specify disjoint outputs. Within one pattern the output choices multiply by independence of the seed blocks. The [log](../code/junction/bypass.txt) gives 38 patterns and 3,366,079,689,256,101,562,500 common bases.

### Limit of the WUC argument

The original JT gates have a [degree-two target](lanes_REPORT.md#why-the-choice-of-maximum-matters-exact) with one maximum equal to 1/2. With one such hub, choosing f there turns its exceptional remainder into a linear objective and removes it from both descendants. With several such hubs a split may leave a positive free mass elsewhere. There the excess loss m_j is a maximum of linear forms, and minimizing one objective does not enforce the others. Simply retaining a tight difference-two row would require division in §3. This leaves a gap in that extension. Even a single hub with arbitrary seeds may already contain an unrestricted common-base intersection in its inactive state.

## 6. Integer targets with many JT hubs (PROVED)

For this section assume the original [JT local test](lanes_REPORT.md#2-the-six-state-test-proved) independently at every hub. Each hub may have its own exceptional type with positive differences greater than one. Work at an integral target, including the edge totals and mass. In the transfer corollary use an integral lifted target and the local covers at the removed blocks as in §4.

**Theorem JU-I.** Call a hub relevant here if one cap is nonintegral and at least one of the other two is strictly below S. Let q be the number of such hubs. There is an integer representation whose homogenized support has nullity at most max(0,q−1). In particular **affine ICP holds at the target when q ≤ 1**, even with arbitrarily many nonunit rows. Scale both target and mass by the least common multiple of the positive differences in the tests (or one if none). Then q becomes zero. For the original JT rank-four gates doubling always suffices for this conclusion.

**Proof.** By the excess formulas S and e are integral. At most one cap per hub is nonintegral, since the others come from unit differences or S. Round that cap down. The sum of the three integer caps is still at least 2S by (1), as rounding their sum down preserves this inequality. If both other caps are S we can even set the nonintegral one to zero, still preserving (1). These changes only restrict the original choices of table.

Apply the orientation lemma to the modified caps, omitting the rounded type at one relevant hub if possible. The positive orientation weights are integers. Indeed, apply the integrality assertion to the constructed list itself. All required tight remainders now equal integer caps. Hence the full tag tables are integral. Tagged WUC and the forest couplings of §4 give integer weights throughout.

For a signed dependence on the final support, the original private, edge and mass data are zero. Any unchanged tight cap strictly below S gives zero signed remainder by its tight row, **even if division by a nonunit is required**. The numerator is zero. Any cap set to zero has an absent designated state. Thus at most q−1 further scalar zero equations are needed when q > 0, namely the signed tight rounded remainders at the other relevant hubs. With them the orientation lemma and the recovery in §4 give zero coefficients. The map from the dependence space to these extra scalars is therefore injective, proving the bound. Coalescing identical terms can only decrease nullity. The same proof after JS attachments and projection uses the zero recovery of the JS simplices and the JC fibre face. Finally all cap formulas are homogeneous with denominators dividing the stated multiple. For the transfer version scale the same fibre vertex and removed-block representations. ∎

**EXACT examples and limitation.** With the original JT gates, take every terminal margin equal to half the mass. [rounding.py](../code/junction/rounding.py) verifies the following from the complete tagged facets in JT order.

| Mass | Diagonal totals, symbols 0 through 8 | Caps |
|---:|---|---|
| 2 | (0,1,0,1,2,1,1,0,0) | 1, 1, 1/2 |
| 4 | (1,1,1,2,4,2,1,0,0) | 2, 1, 3/2 |

The first point does not count towards q. The second is obtained by adding masks 29 and 48 in the empty and double states, with the same sum as 52 and 25 in the crossed states. It counts towards q. Copies can occur simultaneously, for instance on a ring with identical margins. In that case JT already supplies WUC. For arbitrary wiring, rounding 3/2 to 1 may create a tight **artificial** bound while the original row is slack. Integrality of the weights alone does not establish independence in this situation. No counterexample follows.
