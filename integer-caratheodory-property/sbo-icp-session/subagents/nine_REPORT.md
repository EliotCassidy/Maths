# A nine-element census and a barrier to single-base removal

## Summary

- **COMPUTER-ASSISTED, Theorem KF.** Let both matroids be 3-connected, split-rigid and strongly base orderable on nine elements, each without a nontrivial product separation. In rank four their common-base polytope has a weak unimodular cover (WUC), hence affine ICP in every degree, if **each partner has at most 91 bases or there are at most 55 common bases**. Simultaneous duality gives the same statement in rank five. There is no assumption on a presentation of either matroid.
- **COMPUTER-ASSISTED census.** In rank four there are 52,092 3-connected SBO types on nine elements. Of these, 2,714 pass the two further rigidity tests. The smallest has 82 bases. There are twelve types through 91 bases. Across the two ranges of KF the verification covers 6,827,857 representatives. In particular it covers **all relative labellings** for three types with certified non-gammoid minors, including 998,640 representatives with both partners in that triple. All tested intersections have dimension eight.
- **PROVED with EXACT instance, KF-P.** For a pair of copies of type 7 from that triple there is an open set on which **no** single vertex can be removed to the boundary with an integral affine recovery equation. Every full-dimensional saturated simplex meeting this open set has at least two vertices outside each facet of the polytope. At a degree-24 point two bases together admit integral recovery. An explicit saturated simplex of eight bases contains the point.
- **OPEN.** The general Gijswijt–Regts question remains unresolved. Even in this nine-element class KF leaves pairs with more than 55 common bases and a partner with at least 92 bases. The obstruction concerns a method and gives no failure of WUC or ICP.

[Reproduction](../code/nine/README.md) · [twelve types](../code/nine/small.txt) · [orbit counts](../code/nine/results.txt). The computations are internal checks. No external review is claimed.

## 1. Scope and census

**PROVED reduction.** The [eight-element result](../../matroids/eight_elements.md) motivates starting with nine. It is not a premise of KF. With rank and corank at least four only ranks four and five occur there. Complementing every base is an integral affine involution on the intersection. It preserves 3-connectivity, products of levels, the existence of an SBO split and saturation. Thus work in rank four. By [Theorem 7](onesided_REPORT.md#4-what-a-smallest-counterexample-looks-like-proved), within the 3-connected case a smallest failure in the sense of that theorem must pass the two rigidity tests. We make no claim that a smallest failure has to be 3-connected.

**COMPUTER-ASSISTED enumeration.** Use bit i for element i. The [eight-element generator](../../matroids/eight/enumerate.cpp) starts with the free four-element matroid and extends without raising rank. This suffices by ordering a basis first. Every prefix is SBO by restriction. Strong bijections for pairs of bases fix their intersection since exchanging all but a shared element must preserve size. The backtracking tests therefore match only the differences, checking every subset of each partial matching. Testing all subsets on one side also checks the other by complements.

Here are details justifying the extension search. Record the old hyperplanes that span the new element. If two selected hyperplanes contain the same rank-two flat, their intersection is that flat, and submodularity with the new element adjoined implies that it too spans the new element. Thus select every hyperplane in this pencil. For an old set X the new element raises rank precisely when some unselected hyperplane contains X. Indeed, if rank goes up, extend a basis of X together with the new element to a basis and omit the new element to obtain such a hyperplane. This also handles spanning sets. Each recursive call tries each still allowed hyperplane and closes under the pencil rule, skipping forced violations of earlier exclusions. Every possible closed choice occurs by taking its first available member at each stage. The all-selected choice gives a loop.

For clarity, the rule also suffices. Call a flat marked if all hyperplanes over it are selected. Marks are upward closed. If two distinct marked flats cover the same flat I, then I is marked. Prove this by descending induction on the rank of I. At rank two this is the pencil rule. Otherwise let J be the join of the covers, of rank two above I. For each element e outside J, adjoining e and closing the two covers gives distinct marked covers of the closure of I plus e. By induction this closure is marked. Any hyperplane over I either contains such an e or is contained in J, in which case it must equal J and is marked. This proves the assertion. Consequently the rank table obtained by increasing rank by one exactly on adjoining the new element to unmarked closures is a matroid rank table. Indeed the increments are zero or one and never increase after adding a second element. For an old increment in the presence of the new element, the only possible new violation would be two different old extensions raising an unmarked flat to marked covers while still giving two independent increments together in the old matroid. The covers would be distinct, which was just excluded. Old zero increments remain zero. These local conditions give rank submodularity.

The [ninth extension](../code/nine/generate.cpp) needs only simple deletions of rank four. Take the new point to have maximum base incidence. For old point i, compare bases using just one of these two points. Old bases containing i are fixed. New bases avoiding i correspond precisely to independent old triples missing i whose spanning hyperplane is unselected. The latter count can only decrease as more hyperplanes are selected. Prune as soon as it drops below the former count. This loses no isomorphism class. Test connectivity directly, requiring
```
r(S) + r(E−S) − 4 ≥ min(2, |S|, |E−S|)
```
on one side of every proper cut. The generator groups points by isomorphism invariants computed from incident bases, lines and hyperplanes and a pair-incidence refinement. It maximizes the full base string over permutations inside the sorted classes. A collision of the preliminary invariants only adds permutations. The final string is complete. There are at most 56 hyperplanes before the final extension, since each has an independent triple. The 126 base positions fit in 128 bits.

| Step | Count |
|---|---:|
| Eight-element loopless SBO types of rank four | 543 |
| Simple deletions used | 344 |
| Ninth extensions passing the incidence bound, with repeats | 449,990 |
| Passing connectivity, with repeats | 448,360 |
| Distinct before final SBO test | 103,638 |
| 3-connected SBO types | 52,092 |
| Removed by an individual product separation | 1,748 |
| Further removed by a level split with two SBO parts | 47,630 |
| Remaining | 2,714 |

[rigid.cpp](../code/nine/rigid.cpp) enumerates all cuts with both sides of size at least two. At level j compare the number of bases with the product of the two projection cardinalities. Equality at every level is exactly a product separation. Equality at an interior level is exactly the criterion for both halves to be matroids by [Lemma 1](onesided_REPORT.md#2-splitting-base-polytopes-any-partner-m2). Briefly, matroid edges change the level by at most one. Inside the slice a product of the two minor base families has only exchange edges. Thus the halves have only exchange edges and are matroid polytopes. Conversely the maximizing face of the lower half would have to be a product. Check strong orderability on both halves at every candidate until finding a reduction.

[audit.py](../code/nine/audit.py) separately checks exchange and SBO over all 52,092 lists using [sbo.cpp](../code/ngam/sbo.cpp). For the twelve smallest it also repeats the cut tests and tries every stressed-hyperplane tightening of [Theorem 3](onesided_REPORT.md). None has an SBO tightening. Sort by increasing base count, then lexicographically by the string with positions in increasing mask order. The first twelve counts, starting at index zero, are
```
82 83 86 86 87 88 89 90 90 91 91 91
```
The thresholds in KF are finite search limits. They are not claimed to be sharp.

## 2. Two genuinely non-gammoid partners

**EXACT.** In each of the following three types contract element 6 and delete element 0. The remaining seven points have rank three, every pair has rank two and the complete lists of lines of size at least three, as masks in the original labels, are

| Type | Bases | Lines |
|---|---:|---|
| 7 | 90 | 14, 148, 162, 304, 392 |
| 9 | 91 | 26, 52, 134, 290, 392 |
| 10 | 91 | 26, 38, 140, 304, 386 |

**PROVED.** Here is a direct proof of the line obstruction used in [JF](marked_REPORT.md). A simple rank-three gammoid on m points satisfies
```
Σ over long lines L of (|L|−2) ≤ m−3.
```
Take a linkage presentation with terminal vertices made sinks (here “sink” always means a designated terminal), and consider its matroid on all vertices. Close each long line there and let S consist of the original points and all these closures. A closure X of rank two has a two-vertex separator from the sinks by the vertex form of Menger's theorem, allowing endpoints. Every vertex of X outside that separator is a nonsink and has all successors in X. Indeed any vertex outside X augments X to rank three, so it has a path to the sinks avoiding the separator, and an arc to it would contradict separation.

Ignore loops and choose one representative of each parallel class in S. Choose a sink or a vertex with a successor outside S whenever possible. Otherwise choose a vertex with a nonloop successor outside its own class. Such a choice exists by following a path to a sink. At least three representatives are of the first kind, since three disjoint paths from the original points give three independent last vertices in S. If S has m+t classes, each additional class belongs to some line closure. In each closure X charge all representatives there except the at most two on its separator. No representative of the first kind is charged. None is charged twice, since then two different line closures would contain both that representative and a nonparallel nonloop successor and hence coincide. Thus the sum of the line excesses plus t is at most m+t−3. This proves the bound.

For the use of contraction, one can move a sink v backwards along an arc u to v by making u the sink, placing the reverse arc from v to u and transferring the other outgoing arcs of u to v. This preserves linkable source sets. A path using u can stop at u if v is unused or later on that path. If v is used separately, the path to u stops there and the path to v continues with the old suffix from u. When only v was used, extend its path to u. The operation is reversible. Move a sink back along a path from the contracted nonloop, then delete that new sink and its terminal status. This realizes contraction, and restriction just forgets sources. The five triples above have excess five, greater than four. Hence none of the three types is a gammoid.

## 3. Coverage of the search space

**PROVED.** For base counts a and b the intersection has at least a+b−126 vertices. Hence an intersection of size at most 55 requires a+b ≤ 181. Since a,b ≥ 82, only types with at most 99 bases enter this extra search. There are 97 such types. The [driver](../code/nine/run.py) uses the 78 unordered type pairs from the first twelve, then 203 additional type pairs satisfying the sum bound. For the latter, retain only intersections of size at most 55.

Fix the first type and apply all 9! permutations to the second. After handling a labelled second side, mark every image of that side under any automorphism of the first. The code finds these automorphisms by trying all permutations and comparing full base sets. This quotient preserves the common-base count and the entire geometry up to coordinate permutation. The count convention orders the types by index and does not quotient by swapping partners of equal type. Distinct representatives can give isomorphic intersections. The second side is encoded by permuting bases for the first twelve or nonbases for the additional types. The 3 × 3 run is partitioned by zero-based orbit number modulo four, with the same enumeration in all four runs.

## 4. Proof of the finite cover test

**PROVED algorithm.** Write Q for the intersection. Its vertices are the common bases by matroid intersection. Each side is given by the total, boxes and cyclic-flat bounds. Indeed take closure in any rank inequality, then remove coloops of that restriction, paying for them with upper boxes. [cover.cpp](../code/nine/cover.cpp) computes all ranks by maximum intersection with a base. It recognizes cyclic flats by testing every single deletion inside and every single addition outside. It checks strict slack of the vector with every coordinate 4/9, so Q has dimension eight. The low-dimensional base case is [Theorem D6](alln_REPORT.md#1-theorem-d6) for dimensions at most six. It applies to every face here because SBO gives IDP and IDP passes to faces. We reran the independent certificate checker in dimensions two through five and the exhaustive prover in dimension six, which closed all 3,913 classes. Dimension six was not independently rechecked a second time in this investigation.

It therefore suffices to work on Q and each of its facets, proving that every relative interior point admits a step to a proper face with integral recovery. The proof may choose a different step for each point.

**Facet lists.** Among the tight vertex sets of the defining rows retain the maximal nonempty proper sets, once each. These are precisely the facets. Indeed each facet must be supported by a defining row, and every proper face lies in a facet. Repeat inside each facet by restricting the top rows. The affine hull there has just the total equation and the facet equation. In a shortcut for the seven-dimensional domains we may discard rows with fewer than seven tight vertices in the domain, since a six-dimensional ridge needs at least seven. This leaves every needed inequality, possibly with extras.

**One-base step.** For the current domain write g for a nonnegative facet slack and v for a vertex. Slacks are homogenized, so for mass k and sum w the slack of a subset A is
```
g(k,w) = r(A) k − w(A).
```
The maximum removable amount is the least g(k,w)/g(1,v) over positive denominators. When a minimizer has denominator one, the positive remainder, after normalization, lies in a proper face. Indeed a relative interior target in a positive-dimensional domain cannot be that vertex. The slack itself recovers the coefficient of v on any signed combination of v and the remaining support. This gives independence and saturation as soon as the remainder has them. In particular a vertex with all facet heights at most one works for the entire domain.

**Exact branching.** Otherwise the verifier uses rational linear feasibility. Let f range over slacks of height one at the candidate vertex v. For a feasible sample choose v where a height-one row attains the minimum. Such a choice can fail, in which case switch to the next test below. For v to fail somewhere else, a row h of height d ≥ 2 must satisfy
```
d f(k,w) − h(k,w) > 0     for every height-one f at v.
```
Recurse once for each h with all these strict inequalities added. Ties need no branch. The children cover every possible failure, even when they overlap. A feasible child eliminates v from future choices. No branch is discarded on the basis of its sample alone.

All constraints are homogeneous in w, substituting 4k = Σw. The program uses four times the slack to avoid division. Nonnegative w is implicit in the feasibility oracle. A finite list of strict positive conditions can be imposed with right side one by a common rescaling. This includes all interior facet conditions. Equalities are imposed in both orientations. The integer dictionary of [JA](adaptive_REPORT.md#3-covering-all-real-targets-of-g-computer-assisted) checks an explicit separating combination in original coordinates at every infeasible leaf. The pivot divisions are checked, stored entries are bounded in magnitude by 2^50, and products and accumulated substitutions are computed in signed 128-bit integers. Facet forms here have entries at most four in magnitude and denominators at vertices are at most four. Each added comparison uses only two original forms. A failed assertion, recursion limit or unresolved case does not count as a proof.

**Two-base fallback.** On any unresolved representative the code starts again on the whole Q with [JA's coordinate verifier](../code/adaptive/cover.cpp). It checks every coordinate face with eight or nine varying positions, including targets on rank boundaries. Seven or fewer varying positions give dimension at most six by the fixed total. For clarity, with a chosen coordinate or its complement z, remove its entire positive mass a on one vertex or two vertices u,v with z=1. In the latter case use a slack h with h(u)−h(v)=1 and weights
```
t = h(k,w) − a h(v),     a−t.
```
Check both weights nonnegative and all residual inequalities. The remainder vanishes on z and in the two-base case on h. Thus z and h recover both coefficients integrally on every signed combination, and the remainder has at least one fewer varying coordinate. This proves WUC inductively. The verifier tries all regions according to a minimum varying literal. Within a region it may use another literal. It branches on failure of the first violated test in a proposed removal, with infeasibility checked by the same dictionary. The omitted automatic tests and the sector parametrization are justified in JA §3. Only this local removal algorithm and its arithmetic are used from JA.

**COMPUTER-ASSISTED results.** Counts in the third row are included in the first. A direct domain has a vertex with all needed heights at most one, as detected by the two shortcut tests. The last column counts entire pairs passed to JA. A fallback can be caused by a facet even if the top domain was direct.

| Range | Representatives | Direct top domains | Facets tested | Direct facets | Fallback |
|---|---:|---:|---:|---:|---:|
| Both counts ≤ 91 | 6,781,045 | 6,748,701 | 219,456,784 | 219,447,583 | 1,254 |
| Additional intersections of size ≤ 55 | 46,812 | 46,383 | 1,489,965 | 1,489,580 | 4 |
| Both types from 7, 9, 10 | 998,640 | 975,385 | 33,337,278 | 33,330,272 | 218 |
| Union | 6,827,857 | 6,795,084 | 220,946,749 | 220,937,163 | 1,258 |

All failures are zero after fallback. There are 494,687 representatives with at most 55 common bases. The minimum over the whole class is 42, since any smaller intersection was included in the exhaustive second criterion. The certified triple has minimum 55. Multiplying any saturated representation by an integral degree yielding an integral target gives integral coefficients. This proves KF.

## 5. An obstruction for every integral affine recovery equation

**PROVED, KF-P.** Let p be an interior point relative to a lattice polytope Q. For a vertex v let y be the first boundary point reached by continuing the ray from v through p, and G the minimal face containing y. Suppose the affine hull of G contains a lattice point
```
z = v + d u,       u integral,     d ≥ 2.
```
Then every integral affine functional vanishing on G takes a multiple of d at v. This is immediate by evaluation at z. In particular even allowing arbitrary valid integral slacks gives no unit recovery from that vertex, since a valid slack vanishing at y vanishes on G. If the condition holds for every v, it continues to hold on a relative neighborhood of p. For fixed v the rows attaining first contact nearby form a subset of those at p, by the strict gap to all other ratios. The same z therefore lies in the new affine hull. Intersect these finitely many neighborhoods.

In that neighborhood no full-dimensional saturated simplex containing the target has a facet lying in the boundary of Q. Indeed if all its vertices except v lie in a facet F of Q, the residual on removing v is in F at first contact. The barycentric coordinate of v is integral affine on the affine lattice of Q by full-dimensional saturation, zero on the affine hull of F and one at v, a contradiction. Equivalently a full-dimensional saturated simplex covering any such point needs at least two vertices off every facet. This excludes a WUC built solely by coning from single vertices to the boundary, even with adaptive choice of the vertex. It places no such requirement on lower-dimensional simplices.

**EXACT example.** Use type 7 and another copy relabelled by the old-to-new list 0,1,3,4,5,8,2,6,7. There are 67 common bases. Put
```
k = 24,   w = (10,10,11,10,10,11,12,11,11),    p = w/k.
```
[point.py](../code/nine/point.py) independently examines all 510 nonempty proper subset bounds, using the smaller of the two ranks. This includes the boxes. All slacks at the target are positive. On 50 vertices one row first binds at height two, on eight vertices two rows tie at height two, and on nine vertices one row binds at height three. For every v the binding sets have an element i in common and omit a common element j. With d their shared height, v+d(e_i−e_j) satisfies every first-contact equality and the total equation. These equations give the affine hull of G since all remaining inequalities are strict at contact. Thus KF-P applies.

Instead use the following decomposition, with integers denoting incidence masks.
```
w = 8·75 + 2·113 + 2·166 + 172 + 300 + 2·356 + 3·432 + 5·404.
```
The slacks on masks 510 and 420 are 10 and 28. Their columns on the first two bases are (1,3) and (1,2), and both vanish on the six others. Their determinant is −1. This recovers weights eight and two together, and direct integer elimination gives index one on the whole independent support. This example separates a failure of one-base removal from a failure of ICP in the requested class.

## 6. Controls and limits

**EXACT.** The exchange checker rejects strong base orderability of the graphic K4 control. Its four common bases with the opposite-pair partition lack a complementary pair, blocking the degree-two all-ones sum. For the five-bit C10P control the primitive normal (1,1,−2,−1,−2) supports a facet at zero by direct evaluation and affine rank four. It has full support and violates the necessary projected-face condition of D6. Neither control can invoke the lower-dimensional argument. No approach here uses a decomposition into hubs or networks.

**OPEN.** The 91-base and 55-common-base bounds have only been verified in the stated class. A general proof needs to explain why an appropriate simultaneous removal, or a different saturated representation, must exist when all first contacts fail. The census gives explicit larger test cases but imposes no upper bound on the number of vertices needed in an initial removal.
