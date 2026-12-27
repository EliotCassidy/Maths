# Local matching lifts without product separations

## Summary

- **PROVED, Theorem JC (§1).** Start with two systems of transfers between equal-rank pairs of blocks. Reverse the second system. If deleting one return arc leaves an acyclic graph from its head to its tail, local matching covers imply a weak unimodular cover (WUC) of the common bases. There is also a fixed-degree affine ICP version. The block ranks are unrestricted. A fibre vertex supplies the missing transfer totals. During assembly there is at most one unfinished path.
- **PROVED, cycle lemma (§2).** For a suitably oriented cycle of transfers between rigid blocks, neither the original matroid nor any intermediate matroid retaining a specified set of bases has a nontrivial product separation. One can descend to a split-rigid SBO matroid while retaining all those bases.
- **COMPUTER-ASSISTED, Theorem JC+ (§3).** For every even t ≥ 8 there are pairs of connected split-rigid non-gammoid SBO matroids on 9t elements of rank 4t and corank 5t, with **no product separation in either partner** having both sides of size at least two. Their common-base polytope has dimension 9t−1 and WUC, hence affine ICP in every degree. We specify the polytope explicitly. The split-rigid representatives are obtained by finite descent, with no change to the common bases. A single matching lift in the sense of [JX](routing_REPORT.md#6-a-lower-bound-for-single-matching-lifts-proved) has cost at least t+1.
- **EXACT (§4).** At t = 8 the polytope has 4,471,283,721,093,750 vertices. A second program checks a simplex of 72 common bases with a unit homogenized minor.
- **OPEN.** We do not know that the original cycle matroids are themselves split-rigid. We have no reduction of arbitrary split-rigid pairs to this type of lift. The general SBO question remains open.

[Reproduction instructions and logs](../code/cycle/README.md). These are internal research results.

## 1. Routing with a single return arc (PROVED)

Partition the real elements into blocks Eᵥ. On each block take matroids Aᵥ and Bᵥ of the same rank rᵥ. There are two systems of directed arcs between distinct blocks, one for each partner. Each arc has a designated symbol at each end, called its gate. **All incidences at a block, across both systems, use distinct symbols.** The directions just specified are called physical directions.

For each partner independently start with a base in each of its blocks. A selected arc with tail symbol a and head symbol b removes a and adds b. Before the transfer a must be present and b absent. Afterwards their bits are 0 and 1. Choose any subset of arcs satisfying these conditions simultaneously, including the empty subset. Call the resulting matroids the original transfer matroids.

**Matroid and SBO check.** Start with the direct sum. For each arc add a new b′ by principal extension on {a,b}, delete the old b and rename b′ to b. In reverse a chosen b′ must be replaceable by the old b or by a still available a. These are precisely the unchanged and transferred possibilities. All previous bases remain possible, so deletion preserves rank. Disjointness of the gate pairs permits the choices simultaneously. Direct sums use separate strong bijections, principal extensions preserve SBO by [Lemma 4a](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2), and rank-preserving deletion restricts the bijections. Thus SBO of the seeds suffices.

Keep the first directions and reverse the second to form the **combined graph**, distinguishing all arcs. Assume there is an arc f from z to s such that after deleting f there is a topological ordering starting at s and ending at z.

### The local test

At v use the elements of Aᵥ as left ports and those of Bᵥ as right ports. Put in the diagonal edges between copies of each symbol. Add one required right vertex and one required left vertex joined by an edge. Each **outgoing** gate in the combined graph can use its left port to reach the required right vertex. Each **incoming** gate can use its right port to reach the required left vertex. A matching must cover the required vertices and a base of the ports on each side. It either uses the edge joining the required vertices (inactive), or selects one outgoing and one incoming arc (a turn). Retain every matching edge coordinate.

When one of the two arc lists has size one, replace the required vertices and their incident edges by all edges (a,b) from an outgoing left gate to an incoming right gate. These form a star, so at most one can be used. The two descriptions are integrally affinely equivalent. Each turn bit is read on the corresponding edge of the nonsingleton list, or either list if both are singletons. Conversely sum the appropriate turn bits at each gate and subtract the total from one for the inactive edge.

**Theorem JC.** If the local matching polytopes all have WUC, the common-base polytope Q of the transfer matroids has WUC. The implication also holds for affine ICP in any one fixed degree k.

WUC means every real point has a positive representation on affinely independent vertices whose homogenized columns span a saturated lattice in their real span. Thus integral signed homogenized images on this support have integral coefficients, and zero image forces zero coefficients. For affine ICP in degree k we require independent support with nonnegative integral weights on every integral target of mass k.

### Keep the transfer bits before projecting

Use a global bipartite graph. Keep the two sets of seed ports. For each real symbol i add required vertices Rᵢ on the right and Lᵢ on the left. Add the middle edge LᵢRᵢ and the two ordinary edges from left port i to Rᵢ and from Lᵢ to right port i. For a physical transfer a to b add

- in the first system, an edge from left port a to R_b,
- in the second, an edge from L_b to right port a.

The extra edge bits y are the transfers. The output xᵢ is one minus the middle bit. Matchings are exactly common bases with transfer witnesses. Indeed, the occupied ports give the initial bases. An extra edge uses its tail port and supplies the head symbol, precluding an ordinary use of either. The two sides supply the same real set because of the middle edges. Conversely the witnesses prescribe all edges. The matching polytope P is an intersection of two base polytopes on the edges, using parallel port copies and rank-one blocks at the required vertices. The same holds locally, with parallel copies paired according to the strong bijections for SBO seeds. Assume Q nonempty throughout.

Here is the [JL projection argument](prefix_REPORT.md#4-a-lift-that-bypasses-the-obstruction-proved) in this setting. Over a given normalized target take a vertex p of the fibre in P fixing the middle edges. In each edge matroid take a maximal chain of tight rank sets including empty and full. Tight sets are closed under union and intersection by submodularity. Every tight set is a union of chain difference blocks, since otherwise intersecting with the upper chain set and adjoining the lower would refine the chain. Block totals are integer rank differences.

Draw one edge per positive hidden coordinate joining its blocks in the two chains. These edges form a forest. An even cycle, including a parallel pair, would allow a small alternating perturbation in both directions preserving all tight rows, zeros and visible coordinates, contradicting the fibre vertex choice. Leaf subtraction therefore recovers every hidden coordinate by integral affine formulas from the visible coordinates on the minimal face of P containing p. All terms of any positive representation of p stay on that face. Homogenize constants by the mass. Saturation and independence upstairs descend under projection, and an integral visible target of degree k lifts to integral kp. This avoids assuming that block counts determine transfer totals in a cyclic system.

### From global matchings to local matchings

In a global matching the change in block size in each partner equals its physical inflow minus outflow. These changes agree because the initial ranks agree. Thus selected combined arcs form a binary circulation. The acyclic graph alone has no nonzero circulation. With f selected there is a single unit of flow from s to z, hence just one directed path, closed by f. This follows by following positive arcs and subtracting the path, leaving an acyclic circulation.

On an active block let a be the combined outgoing gate and b the incoming gate. The initial left base contains a and omits b, and the initial right base contains b and omits a. All other bits agree. Indeed a either leaves the first base or is added to the second, and b either enters the first or leaves the second. Use a and b on the turn and the common initial part on diagonals. The real output consists of the diagonals together with

- a if its arc is a reversed second arc,
- b if its arc is a first arc.

At an inactive block use only the diagonals and the inactive edge. These rules are reversible for local matchings agreeing at the two ends of each arc. In particular every local edge total is integral affine in the global matching coordinates. For the diagonals subtract from x the active physical head bits. The gate edges are the y bits and the inactive bit is one minus the outgoing sum. Conversely all global edges are recovered by affine formulas from compatible local choices. Use the displayed output rule, the y bits, the middle complements and the remaining demand at each required vertex for the ordinary edges.

### Assemble in topological order

Represent each local image of p on a saturated independent support, dropping zeros. The local images are feasible by taking any matching representation of p. Arc masses agree at the ends. For the degree-k assertion work with the integral images of kp and use independent integral representations.

At s an active term starts a path, with its outgoing edge pending. An inactive term has no pending edge. At the next vertex group the current prefix terms by the pending edge if it ends here, and put all others in one group, including those with an edge ending later. Group the local terms by incoming edge or inactivity. The group masses agree. Indeed each pending edge has retained exactly its mass since leaving its tail, and the remaining mass agrees by subtraction.

Within each group couple the two lists by repeatedly taking the smaller of two remaining positive masses, exhausting at least one entry. Extend the prefixes by these pairs. A skipped vertex leaves the pending edge unchanged. A visited vertex replaces the arriving edge by its outgoing edge. At z an active prefix necessarily arrives there, and exactly those terms that started at s close by f. This last assertion uses the fact that at every earlier visited vertex a path must continue, and no path can start later. Thus all terms are compatible and their global edge totals give p by the affine reconstruction above.

Each coupling has forest support, since the first edge of any putative cycle exhausted one endpoint. For any signed combination of the final terms with integral homogenized global image, all local images are integral. Local saturation recovers integral sums on the original local terms. In assembly order, leaf subtraction in each coupling forest now recovers integral sums on the extended prefixes. At the end these are the individual coefficients. Zero image similarly gives zero throughout using just independence, excluding also repeated final columns. Integer masses remain integer in the forward couplings. Applying the fibre argument finishes both assertions. ∎

## 2. A cycle lemma for split rigidity (PROVED)

Work with one transfer matroid R whose physical graph is an orientation of a simple cycle. Choose a traversal. The arcs agreeing and disagreeing with it form two classes. Assume each class has at least three arcs. Each seed is connected, split-rigid and SBO, has at least four symbols and no product separation with both sides of size at least two, and realizes all four bit prescriptions on any two symbols.

Call an activation **protected** if it omits at least one arc of each class. Let H be all bases made by protected activations, including all baseline (no-transfer) bases and all feasible single and double transfers. Consider any SBO matroid M on these elements with
```
H ⊆ bases(M) ⊆ bases(R).
```

**Cycle lemma.** Every such M is connected, contains each seed as a minor and has no product separation with both sides of size at least two. In any level split with two SBO halves, one closed half contains H. In particular there exists a split-rigid such M.

### Recovering small sets of transfers

Write δ for the vector of block counts minus the seed ranks. For any activation vector y we have δ = Dy with D the signed incidence matrix (positive at the head). Its kernel is spanned by the vector equal to +1 on one traversal class and −1 on the other, since flow in traversal coordinates is constant. Thus a nonnegative vector vanishing somewhere on each class is uniquely determined by its image even among **all** nonnegative vectors. This also applies to the sum of two activations whenever their union is protected.

We use the following consequence repeatedly. Swapping the parts on a subset U between two bases preserves the sum of the two δ vectors. If both recombinations are bases and the original union is protected, their transfer vectors must sum to the original sum. Suppose a link crosses U at its two gate symbols and one original base has the pre-transfer pair (1,0) while the other uses the link and has (0,1). The swap separates the post-transfer bits. Neither recombination can use that link. This contradicts recovery of the sum.

Fix baseline bases in all blocks except one. Its size must be the baseline size, hence all transfers vanish by uniqueness at zero. This coordinate face displays the seed, a minor after contracting fixed ones and deleting fixed zeros. Exchanges in these faces connect each block, and baseline versus a single transfer gives an exchange across each link. Thus M is connected.

Fix all blocks except two adjacent ones in the same way. All imbalances are confined to the two endpoints. The only possible nonempty flow is on their single connecting link. Indeed the graph has no directed cycle and a flow between the endpoints decomposes into directed paths. The complementary path cannot be directed since both classes have at least three members. All choices for the single link are retained. The resulting two-block minor is the 2-sum obtained by attaching a parallel virtual element at the tail gate and a series virtual element at the head gate, then gluing those virtual elements. With the head virtual chosen we get baseline, and with the tail virtual chosen we get the transfer. The attachments themselves are 2-sums with three-element uniform matroids of ranks one and two. Thus this minor is split-rigid by the [2-sum lemma of JR §2](routing_REPORT.md#2-split-rigidity-and-the-example-construction-proved-apart-from-the-finite-seed). All glue elements are neither loops nor coloops by connectivity.

### No product separation

Suppose bases of equal U count may always swap their U-parts. Fixing coordinates preserves this property. By the one-block minors, membership in U is constant on each block except possibly at a single symbol per block. Two split blocks are impossible. Choose baseline bases with opposite unit changes of U count in those two blocks and unchanged bits elsewhere. The swaps would have opposite nonzero block imbalances, whereas recovery of the zero sum forces no transfers in either.

Colour each block by its majority membership. For a cut with both sides of size at least two the colours are nonconstant, so at least two cycle links cross colours.

If there is one exceptional symbol, choose a crossing link avoiding that particular symbol, possible by distinct gates. Compare a baseline base to a single transfer there. Prescribe the pre-transfer pair in both initial choices. Vary the exceptional symbol between them so its contribution relative to its block colour cancels the unit change of U count. This is possible even in an endpoint block by the two-bit hypothesis. The U counts agree and the swap contradicts recovery of the link.

With no exception choose two crossing links. Prescribe their pre-transfer pairs simultaneously, possible since each block has only two gates in this partner. If the two changes have the same sign use the links separately in two bases. If opposite, use both versus neither. Either way the U counts agree and the swap contradicts recovery, since any two links form a protected set.

### A split cannot strictly separate two protected bases

Suppose x(S) = k is an internal integer level cutting the base polytope of M into two SBO base polytopes. At level k the S-parts can be swapped freely. The section maximizes x(S) in the lower half, so consists of the product of restriction and contraction bases. Also, fixing coordinates on which a split still crosses strictly gives a split with two SBO halves in the resulting minor. Indeed the coordinate face intersects each half in the same coordinate face conditions, and minors preserve SBO.

The baseline product cannot have values strictly on both sides. Each block gives an integer interval of S counts by basis exchange. If just one interval varies, fixing the other blocks gives a split of a seed. If two or more vary, there are two allocations at the internal total k with different block counts on S. To see this, start with any allocation and move a unit from a block above minimum to a different block below maximum. Such a pair exists since the total is internal and at least two intervals vary. Swapping S-parts between the corresponding baseline bases gives nonzero imbalances, impossible by recovery at zero.

Assume for contradiction that H has values strictly on both sides. Complement S and adjust k if necessary so the baseline maximum is at most k. Choose a protected witness above k with a minimum number of active links. Turning off any one of them with the same initial seeds leaves a protected base at or below k. Thus the witness is at k+1, and every active link raises the count by one, from outside S to inside. If at least two are active, turn off different links in two copies. These bases are both at k. Swapping S-parts contradicts recovery on the original protected set.

Consequently there is just one raising link e and the witness starts at the baseline maximum k. If the baseline count can decrease in either endpoint block, fix the other blocks outside this pair at the witness values. The remaining two-block minor crosses strictly, contradicting its split rigidity. If the count can decrease in another block, lower it there by one in the transferred witness. Compare this level-k base to the original baseline before transfer, also at k. Swapping S-parts again contradicts recovery of e.

The only case left is a constant baseline count k. Then S is a union of blocks, since in a connected seed a nonconstant membership gives an exchange changing the count. To have a protected base below k there must be a decreasing link. Prescribe its pre-transfer pair and that of e simultaneously. Using both versus neither gives two bases at k, and their swap contradicts recovery. This proves the assertion about H.

Start with R, which is SBO by §1. Whenever a split with two SBO halves exists, retain a half containing H. The number of bases strictly decreases because the split is internal. Each new matroid still satisfies the inclusions, and termination gives the claimed split-rigid representative. This is a finite existence proof. One could order the cuts and halves lexicographically to specify a choice. No assertion that H itself is a matroid is needed. ∎

## 3. Two cycles with no individual product cut (COMPUTER-ASSISTED)

**Theorem JC+.** The family in the summary exists for every even t ≥ 8.

### Seeds and local cover inputs

Use [JR §§2,4,5](routing_REPORT.md). At each block take A from the first matroid in record B of [the seed data](../code/marked/seeds.json). On 0,...,8 its bases are the four-sets satisfying the following subset bounds, with bit i representing symbol i.
```
rank at most 2 on 265
rank at most 3 on 51, 60, 149, 170, 195, 204, 240, 271, 338, 356
```
Take B to be A relabelled by images 5,8,4,3,0,7,1,2,6 in order. Each has 108 bases. The 90 common bases have dimension eight.

The [rerun checks](../code/routing/README.md) verify matroid exchange and SBO, connectivity, the two-symbol prescriptions and absence of nontrivial product cuts or even a swappable internal level. In particular the seeds are split-rigid. For non-gammoid status the checked rank-three minor of A contracts mask 2 and retains mask 505. It is simple on seven points with five three-point lines and no longer lines. Its whole-set Mason alpha is 7−3−5 = −1, excluding a gammoid by the rank-three criterion in JR §5. B is isomorphic. Gammoids are minor closed.

The local cover inputs have nine diagonals and one of these lists of turns. The last column gives the number of matchings for each listed turn.

| Outgoing gates | Incoming gates | Turns in order | Counts |
|---|---|---|---|
| 0 | 1,2,3 | (0,1), (0,2), (0,3) | 25,25,22 |
| 0,2,3 | 1 | (0,1), (2,1), (3,1) | 25,27,25 |

Both graphs have 90 inactive matchings. The [exact JA runs](../code/routing/cover.txt) cover all real points. The ranks on the parallel copies are enforced by the seed cyclic-flat bounds pulled back to incident edges, port degree bounds, boxes and total four. The cyclic-flat lists and resulting matching sets were checked separately. For the covering argument see [JA](adaptive_REPORT.md) and [JR §4](routing_REPORT.md#4-exact-local-cover-proofs-computer-assisted). There were 245,944 and 251,712 minimum-bit domains respectively with no failures in either edge order. These are reruns of one cover program.

### Oriented cycles and gates

For t = 8 take these traversals, closing each to its first vertex.
```
C    0 1 7 6 5 4 2 3
D    0 3 6 2 1 5 4 7
```
C belongs to the first partner and D to the second. In the **combined** graph orient each edge from smaller to larger except the closing edge of D, which is f from t−1 to 0. The physical directions on D are therefore the reverse of these combined directions.

To grow by two blocks, start with the distinguished common edge x = 4, y = 5. Insert x < a < b < y between these consecutive labels and relabel by order starting at zero. Replace the edge in C by x,a,b,y and in D by x,b,a,y, reading backwards if traversed from y. Use a,b as the next distinguished endpoints.

At t = 8 the combined indegrees in label order are 1,1,1,3,1,3,3,3. Old degrees do not change under insertion. The new a has indegree one and b has indegree three. Each total degree is four. At each block list incident arcs in traversal order on C followed by traversal order on D, retaining this order within each direction. For indegree one assign the incoming gate 1 and outgoing gates 0,2,3. For outdegree one assign the outgoing gate 0 and incoming gates 1,2,3. This realizes precisely the two stars above. The increasing order after deleting f proves the hypothesis of JC. Hence the original intersection has WUC.

### Every common base survives descent

For each cycle its two traversal classes in the combined orientation have size at least three. In each class there are two increasing arcs whose half-open intervals [u,v) overlap. At t = 8 the following witnesses are written in **traversal** order, with the interval taken between the smaller and larger labels.

| Cycle | Agreeing with combined direction | Disagreeing |
|---|---|---|
| C | (1,7), (2,3) | (4,2), (3,0) |
| D | (0,3), (1,5) | (6,2), (5,4) |

Each subdivision preserves the claims. On C the entire subdivided interval is covered by three arcs of the old class. On D the two outer fragments [x,b) and [a,y) have the old class and together cover [x,y). So an old overlap survives on at least one fragment and class sizes never decrease. Reversing D to physical directions merely interchanges its classes.

An increasing path can use at most one arc crossing any fixed gap between consecutive labels. Thus it misses at least one arc of each class in each cycle. None of the overlap witnesses requires f. By §1 even after closing the path with f, both activations are protected. The empty choice is protected too.

Apply §2 separately to the two partners. Every original common base remains in both, and deletion of bases cannot create common bases. Matroid intersection therefore gives **the same Q** for every such pair of descendants. These matroids are connected SBO and have the non-gammoid seed minors and no nontrivial product cuts. Descend to termination on each side for split rigidity. The WUC just proved carries over verbatim.

### Dimension and cost of a single lift

The baseline product is an exposed face. Minimize the sum of v times x(Eᵥ) over the blocks. Any active C arc strictly increases this value from baseline. When C is inactive the block deviations vanish, forcing D inactive by §2. Hence this face is a product of t seed intersections of dimension eight each. [Theorem JX](routing_REPORT.md#6-a-lower-bound-for-single-matching-lifts-proved) applies to any single matching lift by individual edge bits and complements, even from a face. Summed over the non-gammoid port summands N on both sides, the cost
```
Σ min( floor(rank(N)/3), floor(corank(N)/3) )
```
is at least t+1. In particular at least t+1 such summands are needed if each has rank or corank at most five.

It remains to show that block-size changes span all t−1 possible directions. Every arc belongs to a path closed by f. Indeed in the acyclic graph every vertex except 0 has a predecessor and every vertex except t−1 a successor. Every such route can actually be used because all local turns and inactivity have positive matching counts, and compatible choices give a global matching.

The sum of these route vectors is a strictly positive circulation. Any signed circulation becomes nonnegative after adding a sufficiently large multiple of that sum. Nonnegative circulations decompose into directed cycles by repeatedly removing the minimum flow on a positive cycle, and every directed cycle uses f. Thus the route vectors span the whole signed circulation space. For any zero-sum block vector d, choose signed physical flows with incidence d separately on C and D, possible on each connected graph by elimination on a spanning tree. Together these give a signed combined circulation since D is reversed. Its first incidence is d. Consequently the realized block changes span the zero-sum space. Adding these directions to the baseline dimension gives 8t+t−1 = 9t−1, the maximum at fixed total rank 4t. This proves JC+. ∎

## 4. Finite checks, scope and controls

**EXACT.** [The cycle checker](../code/cycle/verify.py) independently enumerates the transfer subsets of each cycle, groups them by physical block changes and compares all compatible pairs with the path list. It constructs local real outputs directly from the physical transfers, comparing their sets with the star formula for every state. Different compatible states have different block counts. Within a state the choices multiply. The resulting [counts](../code/cycle/expected.txt) include the inactive state.

| Blocks | States | Common bases |
|---:|---:|---:|
| 8 | 10 | 4,471,283,721,093,750 |
| 10 | 12 | 36,211,304,488,710,937,500 |
| 12 | 14 | 293,307,680,123,512,207,031,250 |
| 14 | 16 | 2,375,789,828,667,578,393,554,687,500 |

For t = 8 the log gives 72 masks, bit 9v+i for symbol i of block v. [A separate replay](../code/cycle/replay.py) uses the explicit physical arcs, rebuilds both seeds from the bounds, and tries all 256 transfer subsets per partner per mask in reverse. Each mask has exactly one witness per partner and both are protected. The homogeneous matrix omitting the last element coordinate has determinant 1 by fraction-free elimination. Thus the sum of these masks is an integral degree-72 example whose normalization lies in the relative interior, with a full-dimensional saturated support. This point check is separate from the all-points argument.

**Scope.** JR recovered transfer totals from tree cuts. A cycle has a signed kernel, so that recovery is unavailable in general. JC uses a vertex of the matching fibre and the single pending edge to avoid prescribing a joint distribution on several open paths. With multiple return arcs the same procedure need not record which start must be joined to which end. No general gluing theorem for that case is proved here. Nor does the descent test enumerate all splits of a 72-element matroid.

**Controls.** The [graphic negative control](../code/adaptive/README.md) again gave exit 1 and twelve failed domains at six free coordinates for M(K₄) against opposite pairs. Failure of this test alone would only reject this certificate. JC requires local WUC hypotheses, and the ten-vertex IDP example has no such certified lift here. No step infers WUC from IDP.
