# Choosing state weights before independent supports

## Summary

- **PROVED, Theorem J.** Let M,N be matroids of equal rank on a partition X,Y,T of the ground set. Suppose every permutation of Y preserves M and every permutation of X preserves N. If |T| ≤ 2 the common bases have a weak unimodular cover (WUC), hence affine ICP in every degree. Ranks, coranks and the two private set sizes are arbitrary. No orderability, representability or common separation is required.
- **PROVED, mechanism.** Choose weights on interface states by projecting the representation fibre onto these weights. The local feasibility tests are rank inequalities for sums of minors. An integral affine recovery at a vertex of the weight polytope lets us use independent supports only **after** conditioning on the states. Section 3 gives an arbitrary-rank criterion with up to five labels, including some |T| = 3 pairs.
- **EXACT.** Two connected non-gammoid SBO matroids of rank six and corank eight have 1,349 common bases, dimension 13, and no common product separation. At degree six they reproduce the [independent-support mismatch of 89f965d](oct_REPORT.md#1-a-failure-of-equal-weights). Theorem J covers every point. A construction preserves these features with unbounded rank, corank and dimension.
- **OPEN.** The state-weight argument does not prove the conjecture for unrestricted connected SBO pairs. In particular it uses matroid base polytopes after conditioning. The rank tests change when a local problem is itself a general intersection.

A simplex of binary vectors is saturated if an integral homogenized image of real coefficients forces all coefficients integral. We also check independence by applying the recovery to the zero image. WUC means that such simplices cover the polytope. Multiplying a representation of w/k by k then gives the required independent integer decomposition. Empty polytopes are immaterial.

## 1. Conditional bases and state weights (PROVED)

Use a finite set of states s. A vertex consists of its state vector v_s and one base on each of several disjoint private ground sets E_i. At fixed s the choices are independent and each family is the base family of a matroid P_{is} on E_i. Delete states lacking any required family. Include the state coordinates if necessary, provided they are recovered by integer affine functions of the output. Denote the desired mean state vector by b and private targets by x_i. Write r_{is} for rank in P_{is}. The possible state weights are precisely
```
λ ≥ 0,    Σ λ_s = 1,     Σ λ_s v_s = b,
x_i(E_i) = Σ λ_s r_{is}(E_i),
x_i(C) ≤ Σ λ_s r_{is}(C)                 (C ⊆ E_i).
```
Indeed the last two lines characterize membership in the sum of the scaled base polytopes. For a direct proof maximize any linear objective by ordering elements from largest to smallest. Write it as a constant times the total plus a nonnegative combination of prefix sums. The same order greedily attains every prefix rank in each matroid. Hence the displayed bounds give exactly the support function of the sum. Decompositions in these sums can be coupled independently within each state.

**Recovery lemma.** Suppose some feasible λ is determined from the given margins, private coordinates and total by integral linear formulas that hold for every combination using a specified supporting face of the displayed system containing the target. Then there is a saturated simplex through the target.

First fix λ and split each x_i into contributions y_{is} in λ_s B(P_{is}), choosing a vertex of the fibre of this sum map. Ignore zero weights. The minimal faces of the summands have direction spaces with zero total and zero sum on each block of a partition. Indeed the tight rank sets are closed under intersections and unions. The successive differences in a maximal tight chain are blocks and every tight set is a union of blocks, by intersecting with an upper chain member and uniting with its predecessor to rule out a partial block. Tight zero coordinates can also be fixed separately. The block totals are integer rank differences times λ_s. Thus the directions are spanned within each block by differences of unit vectors. There are no nonzero cancelling directions between summands at a fibre vertex, since small perturbations of both signs would be feasible. Choose a tree of differences in each block. Their union on E_i is a forest, since a cycle gives a cancellation. Subtract the block totals at one root per block. Leaf elimination recovers every contribution by integral formulas from x_i and λ on these faces.

For clarity, the single-matroid WUC used next follows by the same argument. Induct on the ground size, splitting on a varying element with state its inclusion bit. Its two weights are fixed by the bit and total, and the two conditional polytopes are minors on the remaining elements. Use the preceding fibre argument, recurse on each summand, and recover the coefficients within each state by saturation after recovering the two contributions. Constant bits are simply dropped. This proves WUC for each P_{is} without assuming the general recovery lemma.

Represent y_{is}/λ_s in a saturated simplex of that matroid, discarding zero weights. All vertices used are in the indicated face. Couple the resulting representations of mass λ_s for each s, two factors at a time. Pair positive entries and exhaust at least one endpoint at every step. This makes a forest on the two lists, since the first edge placed on a putative cycle exhausted one endpoint. Repeat for further factors.

To verify recovery, take **any** coefficients on the resulting support with integral homogenized image. Every tight inequality of the state-weight system at the target is tight on every used vertex with its unit state weight vector, by linearity and positivity of the original coefficients. Hence λ is recovered integrally for the new combination. The forest formulas give the private contribution images integrally, including their masses. Local saturation gives integral totals on the individual bases. Leaf elimination through each coupling forest gives integral pair coefficients, working back up through all factors. At a zero image the same formulas give zero, using local independence. This proves the lemma. It allows linearly dependent supports in either projection before conditioning.

## 2. A small interface of arbitrary-rank matroids (PROVED)

Let the states be subsets S of fixed size d in a set D, with v_S their characteristic vectors. Private factor i comes from a matroid A_i on E_i plus a subset D_i of the labels. Require
```
B_i ∪ (S ∩ D_i) is a base of A_i,      B_i ⊆ E_i.
```
Delete infeasible states. For an available state its private family is obtained by contracting S ∩ D_i and deleting the other labels. In particular the private rank on C is
```
r_i(C ∪ (S ∩ D_i)) − |S ∩ D_i|,
```
with r_i the rank in A_i. The total is r_i(A_i)−|S ∩ D_i|, so its weighted sum is fixed by the margins. Simultaneous duality replaces S by its complement and all private choices by complements, preserving the hypotheses and saturation.

**Interface theorem.** If |D| ≤ 4 and each |D_i| ≤ 3, the joint configuration has WUC. This holds for any number of factors.

By complementation the only nontrivial case is d = 2. Otherwise the state weights are fixed integrally by the margins and total. Write λ_{ab} on the edges of the complete graph on D, giving forbidden edges weight zero. Degrees are b and the edge total is one. For each i,C, contract C in A_i, restrict to D_i and add all other labels as loops. In this matroid rank on a pair is the number of nonloops selected minus one if the pair lies inside a nonloop parallel class. Thus the private rank inequality has, besides integral expressions in the margins and total, just the term
```
Σ_K λ(E(K)),
```
with K running over nontrivial parallel classes and E(K) the edges internal to K. This term gets an **upper** bound. With at most three active labels there is at most one such K. An internal edge sum for a two-set is one coordinate. An internal edge sum of a set whose complement has size at most two is also an integral expression in at most one coordinate, by
```
λ(E(K)) = total − b(D−K) + λ(E(D−K)).
```
Consequently the system consists of fixed degrees, total, and individual bounds integral affine in the data. Constant tests do not affect the fibre.

Take a vertex. Fix the edge coordinates at their tight bounds. On the remaining edges the unsigned incidence columns are independent, since a kernel vector also has zero total and would give perturbations of both signs. Each connected component is a tree or a unicyclic graph with odd cycle. Indeed a component with more edges than vertices gives a kernel, as does an even cycle. Leaf subtraction is integral. On at most five labels there is at most one odd cycle. Its total is recovered from the prescribed total after all other edges have been recovered. On an odd cycle in cyclic order, the sum of degrees at alternate vertices starting with the second and ending with the penultimate counts each edge except the closing edge once. Subtraction gives the closing edge, then the rest by leaf elimination. Thus every state weight is integral linear in the homogenized data using just the tight equations. Section 1 applies.

### Why independent local supports can disagree

With four labels in the pair case, every two opposite edges have a prescribed weight difference, given by the sum of the two degrees at one edge minus the total. After subtracting the forced excess on each opposite pair, the three equal remainders are nonnegative and have fixed sum. The bounds above cut this triangle by coordinate upper bounds. The choice at a vertex uses private rank equalities as well as degrees. A coordinate can therefore be recovered from **one** side even if the other side cannot recover it at all.

There is also a more general statement about the triangle. Suppose two local objects in opposite states always admit replacement by two objects at a different opposite pair preserving the sum of all private coordinates. This holds, for example, for bases of an SBO matroid selecting two of four terminals. In a strong ordering there are two outgoing and two incoming differing terminals. If a terminal is paired to a terminal, exchange that pair. Otherwise exchange one outgoing and one incoming arrow together. The same proof works with compatible strong orderings joined into paths through internal matching constraints, provided the four terminal differences are the only open ends. The exchange preserves the sum.

Under this hypothesis alone the possible state distributions at fixed private data form a triangle clipped by individual upper bounds. To see it, maximize a linear objective on the three remainders with strictly ordered coefficients. The lowest coordinate must vanish, since otherwise the exchange of positive opposite masses improves the objective. For a fixed ordering one thus maximizes the highest coordinate on the edge where the lowest vanishes. Letting the two lower coefficients approach equality shows this also attains the unrestricted maximum of the highest coordinate. These support functions are exactly those of the triangle with each coordinate capped at its individual maximum, first for strictly ordered objectives and then by continuity. In particular the sum of any two caps is at least the fixed sum. For two such sides, take the smaller cap in each coordinate. Two of these three minima come from one side, so their sum is sufficient. There is a common distribution with the third coordinate zero. This last result is real feasibility on a common edge. Integral recovery needs further information such as the private ranks above.

## 3. Application to common bases (PROVED)

A set of interchangeable elements is often called a clone class. Take X,Y,T as in Theorem J, with |T| ≤ 2. For a point x of the common-base polytope put a = floor x(X), b = floor x(Y). In M restrict the Y count to b,b+1, in N the X count to a,a+1. If a count is integral keep only that level. We justify simultaneous feasibility of these restrictions.

For M this is a product separation at Y because Y is interchangeable. The two-level slice is a matroid base polytope by [U1–U2](ngam_REPORT.md). Explicitly contract b elements of Y and delete all other Y elements except a marker g for the upper level, or use a loop marker if only the lower level is kept. The remaining matroid A on X,T,g has bases with g exactly for the higher Y count. Restore Y by a 2-sum with a uniform matroid of rank b+1 on Y plus its glue, taking a direct sum for a single level. In the two-level case both levels exist by basis exchange. The point remains in the slice since a matroid base edge changes the count by at most one, so cutting at integer counts creates no new vertices. Similarly obtain B on Y,T,h for N, with h indicating the higher X count. Matroid intersection for the two sliced matroids gives a common representation of x respecting both restrictions.

Each common base of the slices has state S on D = T ∪ {g,h}. Include the selected T elements and the two upper count bits. Thus |S| = r−a−b, where r is the common rank. Markers at a single level are fixed to zero. Conversely an A-base on X and S−h and a B-base on Y and S−g give a common base. Indeed the fixed state size and local ranks r−b and r−a force the two private counts to be a plus the h bit and b plus the g bit. The marker coordinates have integral affine recovery from the output. Apply §2, since each factor uses at most three labels. This proves J. ∎

**Five labels.** More generally the proof of §2 works for |D| ≤ 5 if in the pair orientation, for each private contraction, the resulting label restriction has at most one parallel class of size at least two among nonloops. This condition is only needed for d = 2 or its complement, taking the dual local matroids in the latter orientation. Indeed a single class or its complement has size at most two. This gives a sufficient criterion for |T| = 3 whenever the indicated tests hold in each slice. At two disjoint nontrivial parallel classes the proof can instead encounter a bound on a sum of two edges. Even a single such row can have slope two along an alternating four-cycle. For six labels two disjoint odd cycles also defeat the elementary degree recovery. These are limitations of the proof.

## 4. A connected pair with incompatible local weights (EXACT)

Use the rank-four matroid C on 0 through 8 with all four-sets except those containing 038 or contained in any of
```
0145  2345  0247  1357  0167  2367  4567  01238  1468  2568.
```
[core.py](../code/histogram/core.py) tests all pairs among its 108 bases, finding a bijection for which every transversal is a base. This includes the exchange axiom. C is connected, has no product separation with both sides of size at least two, and has no free or cofree point. Contracting 1 and deleting 2 gives the seven-point simple minor with five triples 045,067,038,357,468. This certifies a non-gammoid by the [Mason count](peel_REPORT.md#1-the-refutation). The sum of line excesses is 5 > 7−3. Explicitly in a same-rank strict gammoid extension take the union of the five closed lines. Each additional simple point contributes one to the cardinality and at least one to the sum of line excesses. Loops and extra copies in a parallel class cancel against the contributions of flats of ranks zero and one in the alpha recursion. The negative alpha bound persists, contradicting nonnegativity for strict gammoids.

Use X = 0,…,5, Y = 6,…,11, T = {12,13}. Take two relabellings of C, with the old labels listed in the following new order.
```
A   X, T, g    0 1 3 5 7 8   2 4   6
B   Y, T, h    0 6 4 5 7 8   1 2   3
```
Form M by joining A at g to a uniform rank-three matroid on Y plus its glue point, and N by joining B at h to the same uniform type on X plus glue. These are 2-sums. Uniform matroids are SBO by any bijection fixing common elements. In a 2-sum use local strong orderings. If different glue copies are used, splice the arrow into one with the arrow out of the other, so exchanging the spliced arrow exchanges both original arrows. When the same copy is used it is fixed. This proves SBO. Both partners retain C as a minor, verified by contracting two visible points of the uniform factor, retaining one and deleting the rest.

The base counts are 1,870 and 1,845. Their intersection has 1,349 bases and affine dimension 13. Both are connected by the fundamental exchange graph. Testing every nontrivial cut in one orientation, each matroid has 57 product separations and none is shared. A missing recombination at equal level rejects a cut. Otherwise the checker compares each level size with the product of its projection sizes. All six states occur and joining the two lists of local choices by equal state recovers the intersection exactly.

At degree six take the numerator
```
w = (6,6,1,1,1,0, 6,6,3,0,0,0, 3,3).
```
The labels in order are 12,13,h,g with h = |X selected|−2 and g = |Y selected|−2. Each has mass one half. On the right every state has a unique representative on this face. It uses 6,7 and also 8 exactly for g. In particular two complete opposite pairs of states give a dependence on the right, since each pair has the same sum. Thus an independent support uses only one opposite pair, by equality of the weights at opposite states. On the left h requires an extra representative among 2,3,4. These cannot occur with 12,13,g respectively, by the excluded bases of C. No single opposite pair permits all three representatives, which have positive mass. This reproduces the obstruction of [89f965d](oct_REPORT.md). Enumeration of six-term multisets, with exact saturation tests, gives seven and three possible local distributions respectively and no common one. Saturation forces the coefficients at this target to be multiples of 1/6.

**Interior witness (EXACT).** Encode each set as the sum of 2 to the power of each label. A global witness for w is
```
455  459  4307  8643  12483  12483.
```
Use this list 149 times and add once each
```
461  462  483  711  839  903  1223  2439  4547.
```
This gives the following degree-903 numerator.
```
902 902 156 151 149 1   901 902 454 3 1 1   448 447
```
The fourteen distinct vertices form a saturated simplex of dimension 13 by exact integer elimination. All coefficients are positive, so this is a relative interior point.

Even at this interior point **no two independent local supports have matching weights**. Write ε = 9/903 < 1/100 for the added mass. Call a local choice clean when it respects the fixed private bits of the degree-six face. At most 5ε of any right representation and 3ε of any left representation can be unclean by the respective sums of deviations of those fixed bits. For each opposite pair the difference of the state weights has absolute value at most ε since it is linear in the margins and zero at w/6. On the right at most one opposite pair can have both clean representatives present. Designate such a pair, or any pair if there is none. For each other opposite pair one state has only unclean mass. These two states together have weight at most 5ε. Their opposites together have weight at most 5ε+2ε, giving at most 12ε outside the designated pair. But on the left one of 2,3,4 is excluded from all clean choices in the designated pair. Its marginal is at least (1−ε)/6 > 15ε. Even counting all unclean choices this is impossible.

## 5. Unbounded ranks and coranks (PROVED from the checked seed)

Start with A and B* in their local orders from §4 (labels 0 through 5 private, 6 and 7 shared, 8 the glue). In each matroid use the three private anchors 0,1,2. The following cyclic flats contain exactly the respective anchor among the three.
```
         0       1       2
A       0467    1578    2367
B*      03478   13568   23578
```
Indeed in each listed set removing any member preserves the rank, while adding any outside point raises it. In both matroids {0,1} is a two-point flat of rank two. These checks use only the displayed seed, see [growth.py](../code/histogram/growth.py).

Starting with z₀ = 0, place a new private point zⱼ by principal extension on the line through zⱼ₋₁ and anchor 1 for odd j, anchor 2 for even j. Before each extension this line consists of exactly its endpoints. This holds initially. After placing a point freely on such a line the only long line through it is that line itself, since an old pair spans the new point precisely when its closure contains both endpoints. The other anchor is outside that line. Each original cyclic flat listed above remains a cyclic flat, since it never contains both endpoints and the old circuits persist.

At every step the new point is a clone of no old point. Exchanging it with a point outside the two endpoints would give an old triangle on the formerly two-point line. For each endpoint there is a cyclic flat containing it and missing the other endpoint, hence also missing the new point. For an anchor use the table, and for a previously added point use its triangle from the preceding step. A circuit in that flat through the endpoint ceases to be a circuit on substitution of the new point.

The two cores stay connected by the new triangles. They have no nontrivial product cut. Indeed such a cut restricts to a product cut on deletion of the new point, since recombining two bases avoiding that point still avoids it. Thus the cut would isolate the new point with just one old point. A two-point side in a connected matroid forces clones, since bases using each of the two singly exist and can exchange them at that level. This proves the induction. Duality preserves product cuts by complementation.

Take t steps on each side, dualizing the second result back. The two cores now have ranks 4 and 4+t. They are SBO by [Lemma 4a](onesided_REPORT.md) on principal extension and duality (reverse the ordering on the differences). Each contains C as a minor. Attach the uniform matroid of rank 3+t on the enlarged Y plus glue to the first, and the uniform matroid of rank 3 on the enlarged X plus glue to the second. Both private sets have size 6+t. As in §4 each core is a minor, by retaining an arbitrary point of the opposite private set as glue, contracting uniform rank minus one other points there and deleting the rest. The two partners are connected since a 2-sum of connected matroids here joins circuits through the glue. They are non-gammoid SBO matroids of rank 6+t and corank 8+t. Theorem J applies.

A product cut restricts to a product cut in every minor. The bases of a minor can be completed by the same fixed set of removed elements (one deletion or contraction at a time), and recombination preserves this completion. Therefore any common cut must be trivial on X ∪ T ∪ {y} for **each** y in Y, and on Y ∪ T ∪ {x} for **each** x in X. If T lies together, the opposite side has at most one element of each private set and cannot have both. If T is split, all of X must lie together and each y must join X. Again a side is a singleton.

The old intersection is a face with every new X bit zero and every new Y bit one. These conditions undo the extensions on the two cores and return the uniform counts to the old ones. Thus the distribution mismatch persists on this face with the same four labels (subtract 2+t from the Y count). To see dimension at least 13+t, take the base 455 of §4 with the new Y points included. Replace its X anchor 0 by any one of the t new X points. This is feasible by repeatedly replacing the previous endpoint by its principal extension, then leaving that base unchanged through subsequent extensions. The other partner only counts X. The t new differences are independent modulo the old face by the new X coordinates.

## 6. Checks and limits

**EXACT.** [Reproduction](../code/histogram/README.md) includes the private rank patterns, degree matrices, seed, witnesses and first three growth steps. A separate C++ check of the exchange and SBO axioms gave zero bad pairs among 5,778, 1,747,515 and 1,701,090 basis pairs of C,M,N respectively.

**OPEN.** The partners have individual separations. This family makes no claim of split rigidity. A trial regeneration of the earlier RR sample from 73 starts with 12 descents gave 769 endpoints here versus 431 in the archived report. The seed above is fully specified independently of the generator. No identification or reclassification of the seven archived RR timeouts is used.

**Discarded argument.** Alternating free extensions and free coextensions would require ruling out old free or cofree points at subsequent steps to exclude clone pairs. The attempted induction did not establish that condition. The cyclic flats above give explicit witnesses instead.
