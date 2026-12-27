# Matching lifts along two trees of 2-sums

## Summary

- **PROVED, Theorem JR (§1).** Two different trees of 2-sums can be treated by one matching problem per block. The test requires balanced base sizes with all transfers off, and each transfer of the second tree must follow a directed path in the first. The local problems retain the matching edge values. WUC of these problems implies WUC of the original intersection. There is also a degree-by-degree affine ICP version. The reduction has no rank bound.
- **COMPUTER-ASSISTED, Theorem JR+ (§§2–4).** For every even t ≥ 4 we construct a pair on 9t elements of rank 4t, corank 5t and dimension 9t−1 with WUC, hence affine ICP in every degree. Both partners are connected split-rigid non-gammoid SBO matroids. They have individual 2-sum separations but no common nontrivial product separation. At t = 4 there are 68,906,250 common bases. The only cover computations use two fixed graphs on twelve edges, with rank-four port matroids.
- **PROVED with EXACT inputs, Theorem JX (§§5–6).** Any single matching lift by edge coordinates and their complements for JR+ needs at least t+1 non-gammoid summands if each such summand has rank or corank at most five. More generally we give a rank and corank bound on the port matroids. For [pair G](marked_REPORT.md#4-split-rigid-examples-exact) a single such summand with any number of gammoids is insufficient. The proof considers **every** two-matroid representation of the indicated common bases.
- **OPEN.** This does not preclude a lift with larger port summands, other projections or a cover by smaller cells. The general SBO question remains open, including split-rigid partners without individual product separations. There is no ICP counterexample here.

[Exact checks, source and logs](../code/routing/README.md). These are internal proofs and computations.

## 1. Routing the matching choices (PROVED)

Recall [JL](prefix_REPORT.md#4-a-lift-that-bypasses-the-obstruction). WUC means that every real point of the polytope belongs to a simplex of vertices whose homogenized columns are independent and span a saturated lattice. Equivalently a real combination with integral homogenized image has integral coefficients, and a combination with zero image has zero coefficients. For affine ICP alone we need independent support and nonnegative integer weights on a prescribed integral target of degree k.

**Setup.** There is an immediate matching representation for arbitrary equal-rank matroids. Use their elements as left and right ports and connect corresponding copies by identity edges. The sets of covered ports must be bases on each side. This simply restates the problem. We will replace the one graph by smaller matching problems and recover the compatibility data between them.

Let the real ground set be partitioned into blocks Eᵥ. For each of two directed trees T₁,T₂ on the same vertex set, take one matroid per vertex on Eᵥ and one additional element per incident tree edge. These additional elements are called virtual. Form the respective 2-sums along all tree edges. Use valid 2-sums, with neither glue element a loop or coloop. The definition of bases is to take local bases, choose exactly one virtual endpoint at each edge, and drop the virtual elements. Connected summands with at least two elements suffice. For a directed edge u→v let the bit be 1 if the tail virtual element is chosen, 0 if the head is chosen. A bit of 1 transfers one unit of real base size from u to v compared with 0.

Write rᵢᵥ for the rank at vertex v of tree i. Assume

1. r₁ᵥ − indeg₁(v) = r₂ᵥ − indeg₂(v) = bᵥ for every v.
2. Each edge e = u→v of T₂ has a directed path from u to v in T₁. Call that path followed by the reversed e a route. Arcs of the two trees are distinct even at common endpoints.

For either tree the local real size is bᵥ plus active incoming bits minus active outgoing bits. Thus all bit totals are recovered integrally from the output. For e = u→v delete the edge of its own tree, take the component D containing v and sum
```
x(E_w) − k b_w    over w in D
```
for the target of mass k. This gives the bit total, because internal contributions cancel. Write zₑ for these totals on T₂. For a common base, each T₁ bit is the sum of zₑ over routes traversing it. Indeed these sums have exactly the required imbalances, and the tree cut formula gives uniqueness. Consequently the selected routes are edge-disjoint in T₁. They can share vertices.

### Local graph at v

Orient the arcs for this graph by retaining T₁ and reversing T₂. Put the first local matroid on left ports and the second on right ports. Join the two copies of each real element by one edge.

- At a virtual element selected when its bit is 1, use the port itself as a socket. At an element selected when its bit is 0, add a required vertex on the opposite side joined to that port, and use this new vertex as the socket.
- The socket of an outgoing arc is now on the left, and that of an incoming arc on the right. For every incoming-outgoing pair used consecutively at v by some route, give the two sockets one edge, shared by all such routes. Call this a turn.

A full matching covers the required vertices and covers a base of each port matroid. An active arc uses its socket on a turn. Inactive complement sockets use their edges to their original ports. All these edge coordinates are retained. For SBO inputs the two matroids on matching edges are SBO by direct sums with required rank-one blocks and parallel copies. A bijection on port bases lifts by pairing representatives of corresponding ports, including different copies of a common port.

**Theorem JR.** If the local matching polytopes all have WUC, so does the common-base polytope. The implication also holds for affine ICP in any one fixed degree k.

**Proof.** From a common base use its edge-disjoint routes to make a local matching at each vertex. The real edges are its selected elements. At a given target the local edge totals now follow by integral homogeneous formulas. Use the real target coordinates, the complementary bit totals on the added edges and, on each turn, the sum of zₑ over routes using it. To see feasibility, lift any convex representation of the normalized target by common bases. Such a representation exists by matroid intersection. This step requires no integrality of the representation. On an integral degree-k target the formulas give integral local totals.

Take a positive saturated representation in each local graph, or an independent integral one for the degree-k assertion. We must identify the route on each used turn, even when several routes share that turn.

Use the following elementary coupling operation. Given two lists of positive masses of equal sum, repeatedly match two remaining entries with the smaller of their remaining masses, exhausting at least one entry. The support graph on the two lists is a forest, since its first edge on a putative cycle exhausted an endpoint. Given the two lists of incident sums, the edge masses are recovered by leaf subtraction. This works also for signed sums on that same support. Integer masses stay integral.

At one vertex process each turn in order. Couple the current local terms containing the turn to its possible route labels e with masses zₑ, omitting zeros. Split and label the terms accordingly. Unaffected terms remain unchanged. The sums agree by the turn formula. Labels on different turns of a term cannot give a repeated arc because the sockets are matched and each route visits a vertex only once. This step also works for several disjoint turns in a single matching.

Now assemble along T₁ one tree edge at a time, joining already assembled subtrees. The state across an edge is unused or a particular route traversing it. The two distributions agree, with mass zₑ for each such route and the remaining mass unused. Couple within each state by the forest operation. In every assembled term each appearing label propagates along its entire T₁ path, including the endpoints of its T₂ edge. Hence both trees agree on their virtual choices and the result is a common base.

For the lattice check, take any real coefficients on the final support with integral homogenized output. The tree cut formulas recover signed bit totals. The local edge formulas also hold separately on every assembled term, so recover integral local images. Local saturation gives integral sums for each original local term. Run the turn refinements in their original order, using the signed route totals and already recovered term sums. Leaf subtraction gives integral sums for all labelled terms. Then run the subtree couplings in order by the same argument. The final coefficients are integral. For zero output every recovered quantity is zero using just local independence. This also excludes duplicate final columns. For affine ICP the forward construction uses only integer couplings, and the zero argument proves independence. ∎

The argument permits arbitrarily many routes crossing an edge. A single bit total there would lose the distribution. Individual label totals come from cuts in the **other** tree.

## 2. Split rigidity and the example construction (PROVED apart from the finite seed)

We use the [project definition](onesided_REPORT.md#2-splitting-base-polytopes-any-partner) of split rigidity. A level split is a cut x(S) = h at an internal integer level whose two closed halves are matroid base polytopes. A matroid is split-rigid if no such split has both halves SBO.

**Lemma.** A 2-sum of connected split-rigid SBO matroids is connected, split-rigid and SBO.

**Proof.** Use the standard 2-sum base description above, writing the real sides as A and B. SBO follows by using the local bijections, fixing equal virtual choices, and splicing through the virtual element if choices differ. Taking the spliced pair in an exchange selects both incident arrows. This preserves complementary virtual choices. In a connected matroid every real element can exchange with the glue element in some base, by extending a circuit minus one of the two elements to a base. Combining such exchanges on opposite sides gives exchanges between every a in A and b in B, proving connectivity.

Suppose a split with two SBO halves exists. At level h, bases can swap their S-parts freely. Indeed the common section is a face of a base polytope maximizing a subset sum and is a product of the restriction and contraction bases. There are two states according to the count on A, differing by one. Within a state the two sides vary independently, and their counts on S each range over integer intervals because each side is a minor.

If some state has levels strictly below and above h, both intervals cannot have positive width. Otherwise there are two ways to sum to h with the A counts on S differing by one. Swapping the S-parts would give both adjacent A sizes around the fixed state size, impossible with just two sizes. So the strict crossing occurs in one summand with the other fixed. Extend the fixed local base to the opposite state by exchanging its glue with one real element. Fix all its real coordinates except that element. This leaves a copy of the varying summand with the free element renamed as glue. The restricted split still has points strictly on both sides, and its halves are SBO by taking coordinate faces, a contradiction.

If neither state crosses strictly, one lies at or below h and the other at or above h. Name the sides so that A gains an element in the transition from the lower to the upper state. If both sides meet S and its complement, choose a outside S in A and b inside S in B. The simultaneous glue exchange gaining a and losing b decreases the level, impossible. Thus one whole side is inside or outside S. Its contribution depends only on the glue state. Fixing all but one real coordinate there at a pair of bases exchanging the glue again displays the entire split on the other summand. This proves the lemma. ∎

### A path construction

The seed matroids A and B on 0,...,8 have rank four. Use the first partner of record B in [seeds.json](../code/marked/seeds.json) for A. Relabel its elements by the successive images
```
5, 8, 4, 3, 0, 7, 1, 2, 6
```
to obtain B. This is a new pairing of the seed. [Finite checks](../code/routing/README.md) show that each is connected and SBO, has no product cut or internal product level, and realizes all four assignments on any two positions. They have 108 bases each and 90 in common, of affine dimension eight. Both have a non-gammoid minor as verified in §5.

Take t = 2h blocks, h ≥ 2. Use T₁ the path 1,...,t and T₂ any path alternating between the low half 1,...,h and the high half h+1,...,t, with no common edge cut as an unordered partition of the blocks. Orient both paths from smaller to larger across each edge. One explicit order for T₂ is
```
2, t, 1, h+1, 3, h+2, 4, h+3, ..., h, t−1
```
where after 2,t,1,h+1 append j,h+j−1 for j = 3,...,h. For h = 2 use 2,4,1,3. No proper prefix is an initial or final interval of the natural order. The first entry is internal, the first two are not an end pair and subsequent prefixes contain both extremes.

In T₁ place A in each block. Attach each tail virtual element in parallel with symbol 0, each head virtual element in series with symbol 1. In T₂ use B. At each block assign symbols 2 and 3 to its incident edges by increasing neighbour, using just 2 for a single edge. Attach each tail in parallel with its assigned symbol and each head in series with its assigned symbol. These are all 2-sums with three-element uniform matroids of rank one or two. Those have no internal level split, so the lemma applies throughout.

Concretely, starting from a seed base, an active edge removes the assigned symbol from its tail and adds the assigned symbol at its head. The tail symbol must have been present and the head symbol absent. Inactive edges leave the block unchanged. This follows from the parallel and series base rules, and distinct attachments at a block allow simultaneous changes. Baseline size is four in both trees. Thus ranks are 4t and the hypotheses of JR hold. Each partner has the original seed as a minor by fixing seed bases in all other blocks. Indeed every block count is then four by total size, forcing all transfers off.

### The two local graphs

The graphs in §1 simplify here. Use A on the left, B on the right and the nine diagonal edges. The remaining possible edges are subsets of the following lists.

| Block | Transit on T₁ | Start or end using T₂ |
|---|---|---|
| Low | (0,1) | (0,2), (0,3) |
| High | (0,1) | (2,1), (3,1) |

A turn uses the indicated edge. Every route crosses the central T₁ edge, so in any global base at most one route is active. Locally every low turn uses the outgoing T₁ arc and every high turn uses the incoming T₁ arc, so at most one turn is possible at each vertex. Each displayed graph also permits at most one off-diagonal edge. With no turn the output is the set of selected diagonal symbols. At transit add 1 to that set, at a start keep the set, and at an end using symbol c add both 1 and c. For example, at a low start the left base loses 0 and the right base loses c. At a high end the left base gains 1 and the right base gains c. The matching condition forces the required absences as well as presences. This gives exactly the two modified bases on the same real set. The inverse takes the real set and turn bit values and subtracts the indicated added coordinates to recover the diagonal indicators.

Equivalently this is an integral affine isomorphism to the local matching choices of §1. Given the real set and the turns, the virtual bit choices fix the remaining socket edges, and the parallel and series rules recover the original seed bases. Unused turns are removed by setting edges to zero, a face. WUC of the two displayed graphs therefore suffices.

## 3. Dimension and absence of common product cuts (PROVED with the seed checks)

The intersection has an exposed copy of the product of t seed intersections. Maximize the negative sum of the block indices times their real counts. Every transfer goes to a strictly larger index, so equality at the baseline value means all transfers are off. This face has dimension 8t. In addition every single T₂ edge can be active with its path on T₁. The two local graphs have a matching for every listed turn, checked below. Block size changes for these t−1 choices are independent by leaf subtraction on T₂. Thus the dimension is 9t−1.

Recall that a product cut U allows arbitrary swaps of the U-parts between bases at the same U count. We exclude cuts with both parts of size at least two.

First consider a product cut in one partner. Restricting to one block by fixing seed bases elsewhere shows that within each block U is constant except possibly at one symbol. Two different blocks cannot both be split. Otherwise take two no-transfer bases with opposite unit changes of U count in those blocks only. They exist since each exceptional symbol varies. Swapping the U-parts gives two bases with opposite, nonzero deviations of block sizes from baseline. By the tree formulas their transfer vectors must be negatives of each other and nonnegative, impossible.

Suppose exactly one block is split. Give it its majority colour, where colour means membership in U. Let a be the exceptional symbol. In a common cut choose the partner for which a is not an attachment symbol in this block. This is possible because the two sets of attachment labels are disjoint. The majority colouring cannot be constant, since the cut is nontrivial. Choose an edge across colours. Compare a no-transfer base to a base transferring along just this edge. Arrange that the change in membership of a cancels the unit change of U count due to the transfer. This is possible even at an incident edge, since a and its attachment symbol can be prescribed independently. Keep the two endpoint attachment bits in the no-transfer base at their pre-transfer values. All other blocks may be kept the same apart from the change at the exceptional block.

Swap U-parts. In each recombination one endpoint of the transfer has its post-transfer bit and the other its pre-transfer bit. Neither recombination can use that edge. The two block sizes at the endpoint **outside** the exceptional block (choose either if disjoint) differ by one between the recombinations. More precisely, the two block deviation vectors sum to the original single-edge deviation. By linear recovery their transfer vectors sum to the single-edge vector. This contradicts zero usage in both.

Finally suppose U is a union of blocks. If two tree edges cross the cut, prescribe seed bases with every tail symbol present and every head symbol absent, possible since each block has at most two attachments. If the two transfers have the same effect on U count, use them separately in two bases. If opposite, use both in one base and neither in the other. The bases agree in U count. Swapping U-parts separates the post-transfer endpoint bits of each edge. Neither edge can be active in either recombination, again contradicting the sum of recovered transfers. Thus U is a single tree edge cut in each partner, excluded by construction. ∎

## 4. Exact local cover proofs (COMPUTER-ASSISTED)

**Theorem JR+.** All the pairs of §2 have WUC and affine ICP. Both matroids are connected split-rigid non-gammoid SBO, with no common nontrivial product cut.

For each local graph the edge matroids are obtained by replacing seed symbols by parallel copies, one per incident edge. Use the complete cyclic-flat bounds of each seed pulled back to these copies, together with the vertex degree upper bounds, edge boxes and total four. These suffice by the parallel extension formula and matroid intersection. The seed checks compute every cyclic flat by its rank tests. As a second description, enumerate edge sets and check both sets of distinct endpoints against the seed base lists. Both descriptions give the same lists. There are 26 nontrivial rows beyond the boxes and total in each input.

Use the [adaptive criterion and exhaustive proof of JA §§1,3](adaptive_REPORT.md) in the twelve edge coordinates. Briefly, on each coordinate face one represents the entire mass of a varying literal by a single vertex or two with a slack difference one, with that slack tight on the residual. The literal and slack recover the weights integrally. Each success fixes a new bit, giving a saturated simplex by induction. The tests for each move are homogeneous linear inequalities. The proof branches at the first failed inequality and verifies each infeasibility by an integer linear combination in the original node variables. The check covers all real targets, including boundary ties. [Source and logs](../code/routing/README.md) include a rerun with reversed edge indices using the same program.

| Local graph | Matchings | Order | Minimum-bit domains | Nodes | Uncovered |
|---|---:|---|---:|---:|---:|
| Low | 162 | normal | 245944 | 1347198 | 0 |
| Low | 162 | reversed | 245944 | 1522989 | 0 |
| High | 167 | normal | 251712 | 1397867 | 0 |
| High | 167 | reversed | 251712 | 1510304 | 0 |

All turns occur. In both graphs there are 90 no-turn matchings and 25 transit matchings. The two low start counts are 25 and 22 in order of symbols 2 and 3. The corresponding high end counts are 27 and 25. For t = 4 direct local enumeration by the transfer rules agrees with the matching images for all four possible states. The products of the four block counts sum to 68,906,250. The theorem follows from §§1–3 and these local checks. ∎

## 5. Which matroids could represent the same common bases? (PROVED with EXACT inputs)

Let Q be a common-base polytope of rank r. Among the missing r-sets connect U,V if a common base contains their intersection of size r−1 and a common base is contained in their union of size r+1. If U and V are both nonbases of one rank-r factor, submodularity gives
```
2r−2 ≥ rank(U)+rank(V) ≥ rank(U ∩ V)+rank(U ∪ V) = 2r−1.
```
This is impossible. Each missing set is absent from at least one factor. Hence on each nontrivial connected component the bipartition specifies the forbidden factor exactly, up to swapping the two colours throughout the component. Each such set must be a base on the other side. This applies to every pair of matroids with exactly the same common bases, even without SBO.

[verify.py](../code/routing/verify.py) uses the common bases and the largest component only. For the seed the 36 missing sets form one component with 53 edges and 18 vertices of each colour. Thus the representation by A,B is unique up to order. For G there are 630 missing sets and the largest component has 492 vertices, 1,021 edges and colour sizes 242 and 250. We do not need uniqueness there.

Here are minors forced in the two factors, oriented by the input ordering. Contract the mask C and retain only mask D in the remaining ground set. For each triple in D, its union with C is a common base or belongs to the indicated connected component. Thus the minor is completely specified. The checker verifies rank three, simplicity and the long lines.

| Input | C | D | Long lines as masks | Sum of line sizes minus two per line | Number of points minus three |
|---|---:|---:|---|---:|---:|
| Seed first | 2 | 505 | 49, 168, 193, 265, 336 | 5 | 4 |
| Seed second | 256 | 239 | 38, 67, 104, 140, 161 | 5 | 4 |
| G first | 162 | 4893 | 268, 521, 532, 4120, 4353 | 5 | 4 |
| G second | 6400 | 1786 | 152, 224, 522, 1058, 1616 | 6 | 5 |

A rank-three gammoid is a strict gammoid by Ingleton–Piff, and Mason's alpha function must be nonnegative for a strict gammoid. See [Oxley, Matroid Theory, §15.6](https://www.math.ens.psl.eu/~benoist/refs/Oxley.pdf#page=611). In a simple rank-three matroid the alpha of the whole set is the last column minus the preceding one, since singleton flats contribute zero and a line contributes its size minus two. Each minor therefore excludes gammoid status. Gammoids are minor closed. Both factors are forced to be non-gammoids in each example.

## 6. A lower bound for single matching lifts (PROVED)

Allow a bipartite graph of any size with required vertices and optional ports on both sides. Specify a direct sum of port matroids on each side. The output consists of individual edge bits, possibly complemented. Allow also restricting to a face before projecting. For every non-gammoid port summand N define
```
c(N) = min( floor(rank(N)/3), floor(corank(N)/3) ).
```
Set c(N) = 0 for gammoids. Count summands on both sides.

**Theorem JX.** If the output has an exposed face which, after dropping constant bits, is a product of t ≥ 1 seed or G polytopes on disjoint coordinates, then
```
sum of c(N) ≥ t+1.
```
In particular JR+ cannot be proved by representing the whole polytope as a single such projection with a bounded number of bounded-rank or bounded-corank exceptional summands. G alone requires at least two if each has rank or corank at most five. No rank or corank bound on the gammoid parts is involved.

**Proof.** Pull the exposed face back to the lift. A face of a face is a face. Replace each complemented visible edge by a path of length three with new required internal vertices and read the middle edge. The outer bits equal the old bit and the middle one its complement, an affine isomorphism preserving the port conditions. The nonconstant product coordinates must be distinct edge variables because each block has only its total equation and dimension at least two. Drop constant outputs.

**Tight blocks.** The edge polytope is a two-matroid intersection, using parallel port copies and required rank-one blocks. Work at a relative interior point of the chosen face. Delete zero edges. Within each matroid summand take a maximal chain of tight rank sets including empty and full. Write one node for each difference block, keeping the two sides separate. Put the corresponding minor on its incident edges, restricting to the upper set and contracting the lower one.

The face is exactly the system requiring a base at every node. Indeed tight rank sets are closed under union and intersection, so each tight set is a union of blocks by maximality of the chain. For a matroid the bases tight on a chain are obtained by choosing the successive minor bases independently. This follows by successively extending a basis of a lower set to the upper one. The face is specified by the tight equations and the deleted zeros. In particular any sufficiently small perturbation preserving the node totals on the positive support is feasible in both directions. Each edge now joins one left and one right node.

**Counting nodes.** Contract every connected component of the graph of hidden edges to one vertex, keeping isolated nodes. View visible edges in this quotient as directed from left to right, using their original ends. The space of visible directions is exactly the kernel of its signed incidence matrix. Necessity follows by summing signed node equations in a component. For sufficiency, any imbalance of total zero in a component can be corrected on a hidden spanning tree by leaf elimination. Scale the resulting direction down and use the relative interior observation.

The visible directions are also exactly the vectors with sum zero on each product block. Therefore all columns of the incidence matrix in a given block coincide, by taking differences of unit vectors. The t representative columns are linearly independent, since no other visible directions are possible. They are nonzero and the representative edges form a forest. Thus at least t+1 quotient vertices are incident to visible edges.

**What an endpoint must supply.** Fix one product block and fix all other visible blocks to arbitrary vertices of their respective factors. This leaves the entire chosen block available by the product hypothesis. Fixing those bits in each node matroid just contracts chosen elements and deletes the others. All remaining visible edges X run from a single quotient vertex to a different one. Each endpoint can impose its own condition on X, independently of the other endpoint, and the feasible output is exactly their intersection.

At one endpoint write H for its internal hidden edges. On the node side containing the visible ends let U be the direct sum of the current matroids, on H ∪ X. On the opposite side let V be the corresponding direct sum on H. An allowed subset S of X requires some base I of V with I ∪ S a base of U. This is exactly the base family of
```
(U ∨ V*) / H,
```
where ∨ denotes matroid union and V* has loops added on X. Indeed the existing feasible choice witnesses independence of H and attainment of the sum of the two ranks before contraction, using the disjoint bases I ∪ S and H−I. Conversely any basis containing H must partition into two such bases. Its size after contraction equals the required block rank.

If all node matroids at this endpoint were gammoids the resulting factor would be a gammoid. Here we use closure under minors, direct sums and duality (see [Oxley, §3.2](https://www.math.ens.psl.eu/~benoist/refs/Oxley.pdf#page=122) and [Ingleton–Piff](https://doi.org/10.1016/0095-8956(73)90031-2)). Union preserves gammoids by using disjoint linkage presentations with one new source per common element pointing to its copies. Linkable sources partition into two independent sets and conversely. This contradicts §5. Thus every incident quotient vertex already contained a non-gammoid node before fixing the other outputs.

**Charging the port summands.** Each required-vertex node is a gammoid. For a given port summand delete unused elements and consider its parallel expansion on the positive edges. All positive copies of a port occur in the same chain block. If a tight set contained some but omitted another, adding the omitted parallel copy would not raise rank but would raise the sum. Hence the node matroids are parallel expansions of successive minors on disjoint sets of original ports. Ranks of the unexpanded minors sum to the retained rank and their coranks sum to the retained corank. Parallel expansion preserves gammoids by using new sources feeding one common vertex. Every matroid of rank at most two is a gammoid by routing through its parallel classes to a common set of sinks, and the dual statement holds by duality. A non-gammoid node therefore costs at least three units of both rank and corank before expansion. A summand can supply at most c(N) such nodes. Summing proves the bound. ∎

**Scope and controls.** The lower bound concerns a single lift by individual edge bits and complements. It does not rule out general affine maps or a family of cells with different lifts. JR keeps the route labels when passing between separate local matchings. Applying the same reasoning to unrestricted SBO pairs would still require new local cover proofs or other decompositions. In a rerun of the [graphic negative control](../code/adaptive/README.md), the same checker rejected all twelve full-support minimum-bit domains for M(K₄) against opposite pairs. The ten-vertex IDP control has no supplied routing and local WUC certificates. The reduction never infers WUC from IDP.
