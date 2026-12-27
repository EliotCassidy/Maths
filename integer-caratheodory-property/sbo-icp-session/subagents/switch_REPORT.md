# Several simultaneous paths in the matching lift

## Summary

- **PROVED, Theorem JS (§1).** The [JC](cycle_REPORT.md) local tests suffice with arbitrarily many return arcs if no binary circulation can visit any block twice. A unit-capacity cut test decides this at each block. More generally, remove just the blocks passing the test and keep the others in a smaller matching problem. A cover there and the local covers suffice. The proof works in arbitrary rank for WUC and separately for affine ICP in any fixed degree.
- **PROVED, Theorem JS2 (§2).** Two paths can pass through the same block, with either pairing possible. For a network of branching trees followed by merging trees, use a matching problem on the remaining blocks with one edge for each possible connection. A ring of such problems linked by a single bit needs only separate covers.
- **COMPUTER-ASSISTED, Theorem JS+ (§§3–4).** For every h ≥ 1 we give a pair on 81h elements of rank 36h, corank 45h and dimension 81h−1 with a weak unimodular cover (WUC), hence affine ICP in every degree. Both partners are connected split-rigid non-gammoid SBO matroids without any product separation having both sides of size at least two. The combined graph requires **2h return arcs**, all usable simultaneously, with two visits to each of h blocks. At h = 1 there are 415,651,420,391,125,000 common bases. The split-rigid representatives exist by descent preserving all common bases.
- **PROVED obstruction with EXACT data (§5).** Already at h = 1 and degree four every real representation forces four affinely dependent local states at the shared block if one keeps just the diagonal and incident arc bits. Independent local representations in those coordinates cannot work. The extra matching edges distinguish the four states and the global support is saturated.
- **OPEN.** With several unrestricted blocks surviving the cut test the remaining matching problem can still contain a general SBO intersection. Even for two return arcs we have no proof for arbitrary local matroids and arbitrary networks. No ICP counterexample is claimed.

[Verification and reproducible logs](../code/switch/README.md). These are internal research results.

## 1. Removing blocks visited at most once (PROVED)

### Setup and statement

Use the [transfer model of JC §1](cycle_REPORT.md#1-routing-with-a-single-return-arc-proved). To recall the definitions, each block v has matroids Aᵥ,Bᵥ of equal rank on its real symbols. A physical arc in one partner has a designated symbol at each end. All incidences at a block use distinct symbols across both partners. Starting with local bases, any subset of arcs can transfer simultaneously, each removing a present tail symbol and adding an absent head symbol in that partner. This gives matroids by principal extension on the pair followed by deletion of the old head, preserving SBO for SBO seeds as proved there. Orient the **combined** graph by keeping the first directions and reversing the second.

Retain the transfer bits y as well as the real common base x. At each block let d be the set of diagonals, namely symbols present in both initial bases. Its left base is d together with the outgoing active gates, and its right base is d together with the incoming active gates. The three sets are disjoint. The output x is d together with the active **physical head** symbols in either system. These rules follow by inspecting one transfer at a time, and conversely they reconstruct the two transfers to the same output. Equal ranks give flow conservation. Thus y is a binary circulation, a zero-one arc vector with inflow equal to outflow everywhere.

We work in (d,y) coordinates. By the [middle-edge construction and fibre proof of JC](cycle_REPORT.md#keep-the-transfer-bits-before-projecting), WUC upstairs suffices. Indeed these coordinates and the full matching coordinates there determine one another by integral affine formulas. The extra edges are y, middle edges are 1−x and ordinary edges are the residual demands at their required vertices. For a target in x take a vertex of the fibre. On its minimal face, tight rank chains on the two edge matroids give integer node totals, and positive hidden edges form a forest since an alternating cycle contradicts extremality. Leaf subtraction recovers all hidden coordinates integrally from x and the mass. Positive representations stay on this face. This also handles integral targets at fixed degree.

Call a block **removable** here if every binary circulation has throughput at most one there. Split the block into a source with its outgoing arcs and a sink with its incoming arcs. Give each arc capacity one. Maximum flow equals maximum throughput, by integrality and identifying the ends of the flow again. Equivalently a cut of capacity at most one suffices and is necessary. A block with a single entrance or exit passes immediately. JC's single return arc implies the test everywhere.

Choose any set U of removable blocks. At each use the JC local graph. Keep the two seed port sets joined by diagonals, one extra required right vertex receiving outgoing left gates and one extra required left vertex feeding incoming right gates. Join the required vertices for inactivity. Thus a local choice is either inactive or makes one turn from an incoming arc to an outgoing arc. All its edge bits are read from d and the incident y bits including the inactive bit by subtraction.

Build a **remaining matching graph** as follows.

1. For each arc e put required vertices Lₑ and Rₑ on the left and right with an idle edge between them. Its value is 1−yₑ.
2. At each block outside U keep the A and B ports with diagonals. For outgoing e connect its left gate to Rₑ. For incoming e connect Lₑ to its right gate.
3. At v in U discard the ports and add the edges Lₑ to R_f for incoming e and outgoing f at v. Call these turn edges. They may also be restricted to turns with some local witness.

As usual, required vertices are covered and covered ports on each side must give a base of the corresponding direct sum. Keep all matching edges. These systems are matroid intersections, using rank-one blocks for required vertices and parallel copies for ports. For SBO seeds a strong ordering of projected bases pairs their actual representatives, proving SBO of the expansions.

**Theorem JS.** If the local graphs at U and the remaining graph have WUC, so does the common-base polytope. The implication also holds for affine ICP at any fixed degree. When all blocks are removable the remaining graph needs no test.

### Proof

Fix a point upstairs with mass one. Choose a saturated simplex in each local graph through its image, retaining only terms of positive weight. A saturated simplex has independent homogenized columns and recovers integral coefficients from any integral signed homogenized image. For each turn take the total mass of its terms. Give the corresponding turn edge that value. These masses need not be determined by the incident arc means alone.

In the remaining graph give the idle edges their prescribed complements and the retained blocks their diagonal and gate values. Every required vertex has degree one by the turn margins. Each retained block has its prescribed base vector on the ports. Thus this is a point in the matching polytope by matroid intersection. This step permits choosing the local simplices independently. Take a saturated representation in the remaining graph.

Every matching in it induces a binary circulation. At retained blocks this follows from equality of ranks and at removed blocks from the pairing by turns. The cut test now ensures that each removed block uses **at most one** turn in this matching, even though its turn edges were introduced separately. The matching terms consequently agree in total mass with the local terms for each turn and also for inactivity.

Attach the local lists one block at a time. Within each turn or inactive group repeatedly couple two positive entries with the smaller of their remaining masses. The pairs form a forest because the earliest edge on a purported cycle exhausted an endpoint. This realizes all original means in (d,y) and gives genuine vertices by the gate rules.

For an arbitrary signed combination of the final terms with integral homogenized image, recover integral local images from (d,y) and the mass. Local saturation gives integral totals on each original local term. Summing by turn recovers the new edge totals integrally. All other remaining matching coordinates follow directly. Its saturation now gives integral totals on its original terms as well. Leaf subtraction in each successive coupling forest recovers integral coefficients on the final support. For zero image every step gives zero by independence. This proves WUC. For the degree-k statement start with integral mass-k data, use independent integer representations, and observe that every forward operation preserves integers. The zero-image proof is unchanged.

With no retained blocks the remaining graph has only required vertices. Perfect matchings have WUC directly. Subtract a supported perfect matching with the smallest weight on its edges. Existence follows by the bipartite matching theorem. The residual is nonnegative with constant degree and at least one used edge vanishes. Recurse on the smaller support. The vanished coordinate recovers the removed weight and proves saturation and independence by induction. ∎

**EXACT check.** [cuts.py](../code/switch/cuts.py) compared all cut minima to all binary circulations on the 4,096 loopless simple directed graphs on four labelled vertices, allowing opposite arcs. The graphs passing everywhere number 543, 1,428 and 105 with respective minimum feedback arc counts 0, 1 and 2. On these graphs the turn matching of each given circulation is unique. The proof uses no bound on graph size.

## 2. Keeping several visits at a block (PROVED)

The following simplification of JS is useful when the remaining graph still has ports. Call the retained blocks hubs. From each outgoing hub gate grow a tree directed outwards, with a single incoming arc and several outgoing arcs at each branching block. Into each incoming hub gate draw a tree directed inwards, with a single outgoing arc and several incoming arcs at each merging block. Trees have disjoint internal blocks. Connect output branches of the first trees to input branches of the second by individual arcs called bridges. Allow empty trees, direct connections and parallel choices. Every bridge determines a unique directed path from one outgoing gate to one incoming gate. Paths may share initial and final segments.

**Theorem JS2.** In this setting use the local JC stars at all branching and merging blocks. For the remaining test keep just the hub ports and their diagonals, adding one edge from the left starting gate to the right finishing gate per bridge. WUC of these graphs suffices, as does affine ICP in a fixed degree for that degree.

**Proof.** Each branching or merging block passes the cut test. The JC graph there is integrally affinely equivalent to the diagonal edges and a star of turns, since each turn is read at the end with several choices. In the remaining graph of JS a matching selects paths determined by its bridges. Two paths sharing a tree segment use a common hub gate, and conversely distinct available gates allow the paths simultaneously. Thus matching choices correspond bijectively to the stated smaller graph. A bridge bit is its active arc bit. All tree arc bits and star turn bits are sums of the bridge bits for paths using them, with idle bits recovered by subtraction. This is an integral affine isomorphism. ∎

Two useful operations on this smaller graph preserve both conclusions.

**Parallel copies.** Pool parallel edges to apply the test once. To restore labels, couple the terms using a pooled edge to its copies with their given weights by a forest, and repeat for each pool. In the signed recovery use summed edge coordinates for the original terms, and each individual edge coordinate for its label total. Leaf subtraction suffices.

**A ring with one common bit.** Suppose each hub has local edges and there is a bundle from one left gate at hub i to one right gate at hub i+1, indices cyclic. There are no other inter-hub edges. Each bundle has total at most one. Equal ranks at each hub imply that in a matching these totals are the same bit throughout. Redirect each bundle to the corresponding receiving gate of its own hub, retaining its labels. Each local matching now has a marked bundle bit. Conversely local matchings with the same bit restore a global matching by sending each selected bundle edge to the next hub. The receiving gate is occupied exactly when its local copy was occupied. For fractional targets the redirected edge totals are therefore feasible locally with matching bit masses. Couple the local lists successively within bit values. All local edge coordinates are read integrally in the full graph, so forest recovery proves the claims. Parallel labels must be restored before this coupling if a pooled edge included both marked and unmarked copies.

## 3. Descent when a traversal class has only two arcs (PROVED)

We need a strengthening of the [cycle lemma](cycle_REPORT.md#2-a-cycle-lemma-for-split-rigidity-proved). Use its seed hypotheses. Each seed is connected, split-rigid and SBO, has at least four symbols and no nontrivial product separation, and realizes all four prescriptions on any two symbols. One partner is an orientation of a simple cycle of these blocks. The two classes of arcs, agreeing and disagreeing with a traversal, now need only **two** arcs each.

Retain the following bases in H.

1. As before, include every activation omitting at least one arc of each class, with any valid initial seeds. Call such activations protected.
2. Also include every activation of at most two arcs starting with **every** gate pair in the pre-transfer position, tail present and head absent. Such seed choices exist since the cycle uses two gates per block in this partner.

**Lemma.** Every intermediate SBO matroid containing H and contained in the original transfer matroid is connected, has all seeds as minors and has no nontrivial product separation. A split into SBO halves always leaves H in one closed half. Thus we can descend to a split-rigid such matroid.

**Proof.** Write D for the physical incidence matrix and δ for block sizes minus their ranks. Then δ = Dy. As in JC the kernel is generated by the traversal signs. A nonnegative vector missing an arc in each class is uniquely recovered by δ even among nonnegative competitors. This applies also to the sum of two activations with protected union. Consequently when two bases have the same count in S and such a union, swapping their S-parts cannot separate the two post-transfer bits on a crossing link used in one base and in the pre-transfer position in the other. Neither recombination could use that link, contradicting recovery of the sum.

There is a second swap contradiction for the additional bases. Start with the same all-pre-transfer seeds. Compare using two crossing links separately or using both versus neither. After a swap neither recombination can use either link, and every other link still has its pre-transfer pair. Thus both must have zero imbalance. Their original sum of imbalances is nonzero, since the cycle has no directed cycle and the sum of activations is nonzero. This argument also applies when two bases are obtained by deactivating different links of the additional double transfer.

Here are the details ensuring these arguments cover the entire descent. Fixing baseline bases outside one block gives exactly the seed by recovery at zero. Baseline exchanges and the single transfers connect the matroid. Fixing outside two adjacent blocks leaves just baseline or the single connecting transfer. Indeed a flow between the endpoints could only follow that link or the complementary path, and the latter is not directed since both classes have at least two arcs. This minor is the 2-sum with a parallel attachment at the tail and a series attachment at the head, hence split-rigid by [JR §2](routing_REPORT.md#2-split-rigidity-and-the-example-construction-proved-apart-from-the-finite-seed).

For a product cut, one-block restrictions make membership constant per block with at most one exception in each. Two split blocks would permit baseline bases with opposite unit changes of cut count in them, so a swap gives nonzero imbalances in contradiction with recovery at zero. The majority colours for a nontrivial cut must vary, with at least two crossing links. With one exception choose a crossing link avoiding that symbol, compare baseline to a single transfer and vary the exception to cancel the count change. The two-bit property lets us keep the pre-transfer gate bits in both initial choices. This contradicts the first swap argument. With no exception take two crossing links from all-pre-transfer seeds. If the count changes have the same sign use the links separately, otherwise both versus neither. The second swap argument applies.

For a split x(S) = k, bases on the level may swap S-parts by the restriction-contraction description of the maximizing face in the lower half. A strict crossing on a coordinate face still splits that minor into SBO halves. Baseline values cannot lie strictly on both sides. If just one block varies this would split a seed. With several varying blocks, the block counts in S range over integer intervals, so an internal total admits two different allocations by moving a unit between blocks. Swapping at k would contradict recovery at zero.

Orient S by complementation so all baseline values are at most k. If H crosses strictly choose a witness above k with fewest transfers. Its activation can be reduced by any one link with the same initial seeds while remaining in H. Thus it is at k+1 and every active link raises the count. With two or more links, deactivate two different links in separate copies to obtain level-k bases. The first swap contradiction applies for a protected activation, the second for an additional double transfer.

A single raising transfer starts at baseline maximum k. Any variation of baseline count at its endpoints would give a strict crossing on the split-rigid two-block minor. A decrease by one elsewhere in the transferred base gives a level-k comparison with the original baseline and the first swap contradiction. Hence the baseline count is constant. By seed connectivity S is a union of blocks. A witness below k requires a decreasing link. Activate it with the raising link versus neither, using all-pre-transfer seeds. This gives the second swap contradiction. Thus H never crosses strictly, and retaining a closed half containing H strictly decreases the number of bases until split rigidity holds. ∎

## 4. A ring of two-path examples (COMPUTER-ASSISTED)

**Theorem JS+.** The family stated in the summary exists for every h ≥ 1.

Use h modules numbered modulo h, each with nine blocks numbered 0 through 8. Every block has the rank-four seeds A,B on nine symbols of [JC+](cycle_REPORT.md#seeds-and-local-cover-inputs). The two lists below give **combined directions**, indexed 0 through 8 from left to right. An entry ab means a to b. In both lists 56 goes from 5 in this module to 6 in the next. All other arcs are internal.
```
C    01  15  56  63  23  28  78  74  40
D    02  27  78  84  14  16  56  53  30
```
C is the first physical system and D is reversed for the second physical system. Distinguish even parallel occurrences.

Block 0 is the hub. Its outgoing gates to 1,2 are respectively 0,2 and its incoming gates from 3,4 are respectively 1,3. At other blocks order incidences within each direction by C before D and then by index in the list. At blocks 1,2,5,7 assign incoming gate 1 and outgoing gates 0,2,3. At 3,4,6,8 assign outgoing gate 0 and incoming gates 1,2,3.

Deleting the two returns 40 and 30 per module leaves a directed acyclic graph, in layers 0 / 1,2 / 5,7 / 6,8 / 3,4. The paths 0,1,6,3,0 and 0,2,8,4,0 use disjoint arcs in each module, so at least 2h arcs must be deleted to destroy all directed cycles. The turns below allow them all simultaneously.

### Matching tests

Each module has two branching trees rooted at gates 0 and 2, using blocks 1,5 and 2,7 respectively. Merging trees at gates 1 and 3 use blocks 6,3 and 8,4. The bridge table is as follows, using zero-based indices into C,D.

| Start gate | End gate | Local bridges | Bridges to next module |
|---:|---:|---|---|
| 0 | 1 | D5, D7 | C2, D6 |
| 0 | 3 | D4 | |
| 2 | 1 | C4 | |
| 2 | 3 | C5, C6, C7, D2 | |

Thus §2 redirects the two labelled links and pools the parallel edges. The local hub graph has nine diagonals and all four edges from 0,2 to 1,3. The other eight blocks use exactly the two [JR stars](routing_REPORT.md#4-exact-local-cover-proofs-computer-assisted). All three graphs have WUC by the finite checks below. JS and JS2 give WUC in the original intersection.

**Exact input and cover checks.** The [JR verification](../code/routing/README.md) was rerun for the seeds, including their two-bit, split, product, SBO and non-gammoid minor tests, and both twelve-edge stars. For the hub, [hub.py](../code/switch/hub.py) expands each seed symbol to parallel copies indexed by incident edges. The seed cyclic-flat bounds pulled back to these copies, unit port bounds, boxes and total four describe the two base polytopes by the parallel extension formula. Matroid intersection gives the common convex hull. Enumerating four edges with distinct endpoints forming seed bases gives the same vertex list as enumerating the binary solutions to the bounds. There are 26 nontrivial bounds beyond boxes and total.

The two hub edge matroids have 362 and 374 bases. [The logs](../code/switch/cover.txt) give zero SBO failures on 65,341 and 69,751 pairs. There are 206 common matchings, with 90 inactive, 25,22,27,26 for the four single turns in table order, and 8 for **each** double pairing. We used the [JA all-points criterion and arithmetic checks](adaptive_REPORT.md) on the thirteen edges. It recursively removes the mass of a varying literal on one or two terms with integral recovery, verifying exhaustion of the domains by integer infeasibility identities. The two orders in the same checker covered 508,490 minimum-bit domains each, in 3,792,607 and 3,875,890 nodes respectively, with zero failures. These are computer-assisted proofs of the local covers.

### Individual cuts, dimension and lift size

Ignoring the direction of individual arcs, C traverses 0,1,5,6,3,2,8,7,4,0 with the module increment at 56. D traverses 0,2,7,8,4,1,6,5,3,0 with the module decrement at 65. Each is one simple cycle through all 9h blocks. Relative to the combined directions indices 4 and 6 disagree with the traversal in each list and the other seven agree. Physical reversal only exchanges classes.

No binary circulation can use a whole class. In C the two disagreeing arcs 23 and 78 require incompatible branches after 2. Among the agreeing arcs 28 and 74 also require incompatible branches there. In D the disagreeing arcs 14 and 56 require incompatible branches after 1, as do the agreeing arcs 16 and 53. These statements use the unique entrances of 1,2,5,7. Thus all common bases are protected in both systems. The lemma of §3 descends independently in each partner, preserving **the entire common-base polytope** by matroid intersection. Both partners remain connected SBO with non-gammoid seed minors and no nontrivial product separation. This argument proves existence of split-rigid descendants, without assuming split rigidity of the initial systems.

The baseline product is an exposed face. Minimize block counts weighted by a strictly increasing topological numbering of physical C. Its mixed traversal directions make it acyclic. Any C transfer strictly increases this value, and zero imbalance also forces D inactive. This face has dimension 8·9h by the seed checks. [JX](routing_REPORT.md#6-a-lower-bound-for-single-matching-lifts-proved) gives cost at least 9h+1 for any single matching lift by individual edge bits and complements, including projections of faces.

Every arc is on a directed cycle. Local bridges yield cycles through their hub, and one link bridge in each successive module gives a cycle around the ring. These choices cover all tree arcs too. Every simple directed cycle is realizable since each required single turn has positive count and all blocks allow inactivity. The sum of the cycle vectors is a positive circulation, so their span contains every signed circulation by shifting to nonnegativity and decomposing into cycles. Each zero-sum block change is the incidence of a signed physical flow on each connected partner separately. Together those flows form a signed combined circulation since D is reversed. Hence realizable changes span all 9h−1 additional directions, giving dimension 81h−1. Rank and corank follow from the seed sizes. ∎

### Exact counts

[verify.py](../code/switch/verify.py) enumerates all subsets of each physical cycle for h = 1,2, groups by block changes and compares every compatible pair with the bridge description. For every state it checks the actual sets of local outputs obtained by physical transfers against the matching formulas. Protected recovery distinguishes states by block counts.

There are 18 bridge matchings per redirected module with link bit zero and 10 with bit one, giving 18^h + 10^h states. With bit zero there is one empty choice, eight singles and nine doubles. With bit one the two link choices can each be used alone or with any of four choices from 2 to 3. The common-base count is
```
414378765344250000^h + 1272655046875000^h.
```
The constants are the h = 1 sums of products of local counts by link bit. For bit zero the modules are independent. For bit one, block 6 necessarily receives a link and exits to 3. Its local count depends only on the incoming link label. Charge this count to the preceding module which chose that label. Block 3 then sees the fixed arrival from 6, and all other local counts depend only on choices in their own module. This proves the product formula. At h = 2 there are 424 states, and [the direct count](../code/switch/expected.txt) agrees.

## 5. Four forced turns at degree four (PROVED with EXACT checks)

At h = 1 choose the four single paths with bridges D5, D4, C4, C5 respectively. They use the four different pairs of hub gates. In every case choose hub diagonal mask 176 (symbols 4,5,7). It permits all four turns. Use the least local output mask in every other block for the prescribed arcs. Take one copy of each resulting common base and let w be their sum. The exact four masks, bit 9v+i for symbol i at block v, are in [expected.txt](../code/switch/expected.txt).

**Claim.** Every real representation of w of mass four uses all four hub patterns in the coordinates (d, incident y), with total weight one on each. Consequently no independent representation in just those local coordinates can be extended to this target, even by splitting its terms.

**Proof.** The sum of the four physical transfer vectors in each partner vanishes somewhere on each traversal class. In particular neither link is used, and the paths avoid both 5 and 7. The block counts of w fix the incidence of the sum in each partner. By the cycle kernel calculation these nonnegative aggregate transfers are unique, even for real representations with any choices of transfer witnesses. Every unused arc must stay unused. Subtracting the physical head totals from the real coordinates fixes the diagonal totals, so the hub diagonal is 176 in every positive term. Rank four now forces exactly one incoming and one outgoing arc there.

The only bridge choices left are precisely D5, D4, C4, C5. This follows also by inspecting the trees after deleting all zero arcs. Exactly one of these bridges occurs per term and each has total one. The four projected hub states have constant diagonal and independently choose one of two entrances and one of two exits. Opposite corners sum to the same vector, giving affine dimension two. In the graph of §2 the four different bridge coordinates recover the four masses separately. ∎

**EXACT.** [The independent replay](../code/switch/replay.py) works from the physical gate indices and the seed inequalities without importing the construction. It compares all 512² pairs of transfer subsets, reverses transfers on the four real masks, verifies the zeros and the four remaining patterns, and finds a unit minor of the homogenized real columns. [The main check](../code/switch/verify.py) also checks saturation by integer elimination. Thus the four-term representation is globally saturated. The obstruction is to prescribing independent hub supports before accounting for the path pairings.

**Scope.** A block admitting two visits cannot in general be discarded by the proof of JS. Turn masses there need not specify the weights on simultaneous turns. JS2 exploits the structure of the surrounding graph, and its remaining matching problem still requires proof. In fact unrestricted JS2 with two hubs contains the original question. Given rank-r SBO matroids M,N on n elements, take n arcs from u to v and r back, all physical in the first system. Use one symbol per incidence. At u put M on the outgoing gates on the left and the free matroid on the r incoming gates on the right. At v put the free matroid on the r outgoing gates on the left and N on the incoming gates on the right. Extend each by loops elsewhere. These seeds are SBO by the original bijections and the unique free base. No diagonal is possible. All return arcs are forced, and the forward arcs choose exactly a common base. The real output consists of the fixed return heads and that common base on the forward heads. This is an integral affine copy of the input. In particular removing all hypotheses on the remaining graph would solve the general problem.

**Controls.** The [graphic negative control](../code/adaptive/README.md) again exited 1 with twelve failed domains at six free coordinates. No argument here passes from integer decomposition alone to WUC, and no certified matching reduction is supplied for the ten-vertex IDP control. The general SBO question remains open.
