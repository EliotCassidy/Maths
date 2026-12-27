# Five labels on split-rigid common-base polytopes

## Summary

- **PROVED, Theorem JF.** The state-weight argument works without interchangeable sets in either matroid. Mark three or four elements. Test the edge changes of their total, and the basis exchange and rank tables of the common bases after fixing the marked bits. The tests in §§1–3 imply a weak unimodular cover (WUC), hence affine ICP in every degree. The theorem is solver-free in arbitrary rank and corank. It gives a different sufficient condition from [J5](fivelabel_REPORT.md).
- **EXACT.** Six connected pairs pass, all with both matroids split-rigid, SBO and non-gammoid, and **no nontrivial product separation in either partner**. The largest has rank six, corank seven and dimension twelve. Two examples require at least four marks to obtain matroid fibres. One has all three competing pairings of four labels in the rank tests.
- **PROVED obstruction with EXACT instance.** For another such pair any fixed family of simultaneously roundable integer affine labels leaving a matroid at every state needs at least **nine** labels, even if the labels can be arbitrary affine functions of the output. This obstructs one generalization of J5. [Theorem JA](adaptive_REPORT.md) subsequently proved WUC and affine ICP for G using adaptive coordinate choices.
- **OPEN.** The general SBO conjecture, including split-rigid pairs beyond the hypotheses, remains unresolved. [Data and reproduction](../code/marked/README.md) include all seven inputs.

## 1. Conditional families instead of interchanging elements (PROVED)

Let Q be the convex hull of a nonempty family of equicardinal subsets of a finite ground set. For common bases, matroid intersection gives this description. Mark a subset T of size three or four and write P for the other elements. For each S ⊆ T take the family
```
B_S = {B ∩ P : B a vertex of Q, B ∩ T = S}.
```
Here are the first two hypotheses of JF.

1. Every B_S is nonempty and is a matroid base family on P. Write r_S for its rank function. No compatibility of the matroids across S is assumed beyond the numerical tests below.
2. On each edge of Q the two values of the marked count differ by at most one.

**Theorem JF.** Under these two hypotheses, Q has WUC if it passes the three-mark test of §2 or the four-mark test of §3, as appropriate.

A useful way to find T is to list the edges exchanging more than one element, called long edges below. The support of an edge is the symmetric difference of its endpoints. The matroid requirement in 1, ignoring emptiness, is equivalent to T meeting every long edge support. Indeed fixing bits gives a face, with edges exactly the edges of Q contained there. A nonempty equicardinal family is a matroid base family precisely when every edge is an elementary exchange. For the reverse implication, express a displacement from B to another vertex B′ as a nonnegative combination of incident edge directions. Box bounds force all those used to agree with every bit common to the endpoints. Hence for each element of B−B′ some direction exchanges it for an element of B′−B. For the forward implication, any two bases differing by more than one exchange admit a symmetric exchange, giving another pair with the same midpoint. This prevents adjacency. The symmetric exchange follows by taking an element of the fundamental circuit in the second base outside the closure of the first base minus the outgoing element.

**Balancing the count.** Fix a target x in Q. We can restrict the marked count to the floor and ceiling of x(T). Indeed slicing by these parallel hyperplanes adds no vertices. A new vertex would have to be in the interior of an original edge crossing an integer level strictly, excluded by 2. This also handles a single level. Thus x has a representation by surviving bases. This step uses edges of the intersection, even when neither partner admits a level split.

When the count lies between zero and one the weights are already given by the marked bits and total. Near the upper extreme use complements of all bits. In the remaining case we can orient by complementation so the count is between one and two. The complementary conditional families are matroid duals with the states complemented. Use one extra label * of marginal 2−x(T). The state is the chosen pair in T, or the chosen singleton together with *. If the count is integral, degrees alone force the correct level. All label coordinates are integral affine in the output.

By [J §1](histogram_REPORT.md) the state weights λ on pairs are characterized by nonnegativity, the given degrees and total one, and
```
x(C) ≤ Σ_e λ_e r_{e ∩ T}(C)                 (C ⊆ P).
```
The private total is already forced by the state sizes. To recall why this works, the attainable private vectors with fixed weights form a Minkowski sum of scaled matroid base polytopes. The same greedy order maximizes any linear functional on every summand, so the summed rank bounds describe the sum exactly.

It suffices to find a feasible λ uniquely determined by the tight equations with **integral linear recovery** from the homogenized target. Indeed the [recovery lemma](histogram_REPORT.md) then splits the private target among states at a vertex of the sum fibre. On each minimal summand face the variations are generated by unit differences within blocks of a tight chain. Choosing a tree per block gives a forest across summands, since a cycle allows opposite perturbations in the fibre. Leaf subtraction with the known block totals recovers all private contributions integrally. Within each state use single-matroid WUC. Every tight equation used is valid on each supported vertex with its unit state vector, by positivity. Thus the same recovery works on arbitrary signed coefficients with integral homogenized image. Zero image gives zero coefficients, proving independence. Finally multiplication by the degree gives affine ICP.

## 2. Three marks (PROVED)

For every C ⊆ P form the three integers
```
h_i = r_{ {i} }(C) + r_{T−{i}}(C)            (i ∈ T).
```
**Test.** Their maximum minus minimum is at most one.

In the middle slab let u_i be the weight of the singleton i and v_i the weight of its complementary pair. Then
```
Σ u_i = 2−x(T),      Σ v_i = x(T)−1,      u_i−v_i = x_i−Σ v_j.
```
Eliminate u. The private bound has coefficients h_i on v. After subtracting the minimum times the fixed sum it involves zero, one or two of the three variables with coefficient one. Two can be replaced by the fixed sum minus the third. We therefore have a box with integral affine endpoints intersected by a fixed sum. At a vertex at most one variable is not at a bound and it is obtained by subtraction. This proves the required recovery. ∎

A stronger, sometimes simpler, test is that adding one mark to a singleton decreases the conditional rank of any private subset by zero or one. Indeed for distinct i,j,k the difference h_i−h_j is the difference of the two rank drops on adding k to i or j.

## 3. Four marks (PROVED)

Apply the following test both to Q and to its complement. For each C ⊆ P calculate the losses on the six pairs in T,
```
d_C(ij) = r_{ {i} }(C) + r_{ {j} }(C) − r_∅(C) − r_{ {i,j} }(C).
```
The right side of the private bound in §1 is
```
r_∅(C) + Σ_{i ∈ T} x_i (r_{ {i} }(C)−r_∅(C)) − Σ_{ij ⊆ T} d_C(ij) λ_ij .
```
Call the first two terms minus x(C) the cap c_C. The mass on all internal pairs of T is b = x(T)−1.

**Test.**

1. Each loss row is the indicator of all pairs within a subset of T (possibly empty), or the indicator of a perfect matching of T.
2. If C gives a matching and F gives just a single edge outside that matching, C and F are incomparable by inclusion.
3. At each target in the slab, strictly fewer than three matching types have a cap below b. A finite sufficient test when all three types occur is to find two different types such that **every** C,F giving those respective types satisfy c_C+c_F ≥ 2b on all vertices in the slab. By §1 and linearity this suffices throughout the slab.

Here is the selection argument. A clique on two labels gives an individual upper bound. A clique on three gives an upper bound on one edge using
```
λ(internal to K) = 1 − degree(D−K) + λ(internal to D−K),
```
where D consists of T and *. This edge is incident to *. Smaller and larger cliques give constants. A matching row with cap at least b is redundant. If tight, on the positive support its left side equals the internal total row, since all other internal edges then have zero weight.

Choose a matching L with no cap below b. Maximize its two-edge sum and take a vertex of the maximizing face. We claim that on the positive support the tight rows can be reduced to individual edge bounds, degrees and total **without losing rank**. Any tight matching containing a zero edge already reduces to one edge. Suppose some tight matching M with cap below b has both weights positive. Subtract a small equal amount from its two edges and add that amount to both edges of L. The degrees and total are unchanged, M decreases, and the third matching stays fixed. All edges are available by hypothesis 1 of §1. The move improves the objective, so some tight singleton loss row F on an edge of L must prevent it. Bounds on edges incident to * do not change.

Take a maximal chain of tight private subsets through F. By test 2 no matching other than L occurs on this chain. The tight rows on the chain span all tight private rows on the positive support. In detail the weighted conditional rank is submodular with modular lower bound x. Thus tight sets form a lattice and each positive state's rank is modular on it. For any tight set intersect it with successive chain members. Whenever the intersection grows, its union with the previous chain member equals the next chain member by maximality. Modularity gives the corresponding chain increment, and summing proves the span assertion. The rows for L are redundant as explained above. This proves the claim, also when there was no two-positive-edge matching to start with.

A vertex of a maximizing face is a vertex of the feasible system. Thus after fixing the zero edges and the individually determined edges, the remaining unsigned degree columns are independent, since the total row is half the sum of the degree rows. Each component is a tree or has just one cycle, of odd length. There can be only one such cycle on five labels. Subtract leaves first. The cycle total is now known by subtraction from the prescribed total. Alternating vertices starting at the second and ending at the penultimate count each edge except the closing edge once, so subtraction gives that edge and then all others. This is integral recovery throughout, completing JF. ∎

**Relation to J5.** The extra label here records the level of a single count. One conditional matroid describes all the unmarked coordinates together. The original J5 constructs two factors using opposite interchangeable sets and has a different rule for handling their two matching penalties. Both arguments recover state weights before selecting supports. Neither theorem is needed as a hypothesis of the other.

## 4. Split-rigid examples (EXACT)

The [seed file](../code/marked/seeds.json) is a complete definition. The rank bounds stored there and the base size specify the allowable subsets. The notation in the table gives the two base counts, the dimension of Q, the two counts of candidate level splits, and the number of long edges. The last column is the minimum number of elements meeting all their supports, with a successful choice in parentheses where applicable.

| Pair | n | rank | bases | common | dim | splits | long edges | minimum and marks |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| A | 13 | 6 | 1366,1366 | 1354 | 12 | 83,83 | 454 | 3 (0,2,5) |
| B | 9 | 4 | 108,108 | 103 | 8 | 0,0 | 100 | 3 (0,4,5) |
| C | 12 | 4 | 382,392 | 379 | 11 | 22,23 | 89 | 4 (0,1,3,5) |
| D | 12 | 4 | 431,432 | 427 | 11 | 19,30 | 101 | 4 (0,2,8,11) |
| E | 9 | 4 | 108,107 | 100 | 8 | 0,7 | 51 | 3 (5,6,7) |
| F | 12 | 4 | 382,392 | 379 | 11 | 22,21 | 129 | 3 (0,1,9) |
| G | 13 | 6 | 1366,1376 | 1086 | 12 | 83,118 | 8512 | 9 |

The checks give WUC and affine ICP for **A–F**. Each pair is full-dimensional in its base-size hyperplane. Each input matroid is connected, split-rigid, SBO, non-gammoid, and has no nontrivial product cut. In particular it has no pair of clones. The label sets of J5 cannot cover these examples. The different base counts in C–G certify that the two partners are non-isomorphic there.

For A, among 1,024 private sets, 861 give constant opposite sums in §2. The remaining 79,60,24 give respectively the three rows 011,101,110 after subtracting their minima. For C two matching types occur in each orientation. For D all three occur in both. The checker verifies the cap incompatibility of §3 in both orientations. For example in D before complementation the private sets {5,9} and {4,10} give different matching rows with caps 2−x({5,9}) and 2−x({4,10}). Their sum is at least x(T) by the total rank four and nonnegativity, and x(T) ≥ 2(x(T)−1) in this slab.

**Verification.** [Instructions and certificates](../code/marked/README.md) use the C++ exchange and strong ordering test on every pair of bases of all fourteen matroids, then a Python check of the remaining claims.

- Each matroid has a specified simple rank-three minor with sum of line excesses greater than the number of points minus three, giving the [Mason obstruction](peel_REPORT.md#1-the-refutation). The rank and simplicity tests use the contraction rank formula.
- For each cut in one orientation, compare each level cardinality with the product of the projection cardinalities. This rejects all nontrivial product cuts. By [the level split lemma](onesided_REPORT.md) a candidate split must occur at an internal level where the product test succeeds. For each of the 511 candidates over the fourteen inputs the file supplies two bases in one half. The checker rejects every possible strong ordering between those bases, independently of the program that found the witnesses. Thus no split has two SBO halves. Split rigidity allows nonzero candidate counts.
- The listed sets in each seed are verified cyclic flats of the indicated ranks. They suffice with the coordinate boxes and total for the base polytope. Indeed every actual cyclic flat is checked against the list, and an arbitrary rank bound follows by taking closure, dropping coloops of the restriction and using the upper coordinate bounds for them. Hence matroid intersection gives the common-base description. For a vertex pair the constraints tight at both determine the minimal face of the midpoint. The checker tests for any third vertex on that face, using also the fixed coordinates. With d differing positions fewer than d−2 common listed rows cannot define an edge, by the total equation and dimension. This gives the long edges and a direct test of the marked count on every edge.
- Conditional exchange is verified separately on every state. The conditional matroids need no SBO assumption. The rank rows are computed from the actual common bases. The graphic control with opposite pairs and the ten-vertex binary control (with complementary bits appended for constant size) both fail the full-state hypothesis for every three- or four-element choice.

The instances were selected in a search using split-rigid endpoints from the earlier descent construction, including transpositions of labels and pairs of distinct endpoints. G comes from the regenerated RR sample. No result here relies on identifying any input with an archived timeout. No frequency inference is intended.

## 5. A limitation of fixed affine labels (PROVED with EXACT input G)

Suppose a fixed list of affine functions on Q has integer values on every vertex. Assume that **for every target** a representation exists using only vertices at floor or ceiling of each target label simultaneously. Assume further that at each fixed label vector the family of original common bases is a matroid base family when nonempty. One can omit fixed coordinates or take independent products on disjoint private sets here, since restoring constants and taking direct sums preserves the condition.

On G every such list has at least nine entries. First, each label changes by at most one on every edge. Otherwise take an interior point of that edge at an intermediate integer level. Every representation lies on the edge, yet neither endpoint is at the required level.

Write a label as a constant plus the dot product with a real vector a. For every pair of positions i,j in G the checker finds a common base permitting the single exchange of i for j. Such a segment is an edge by fixing the other coordinates. Thus all differences a_i−a_j are integers of absolute value at most one. After subtracting a constant vector, which affects only the constant term on Q, the label is a subset count. The checker tests all nontrivial subsets up to complementation. Every one having both parts of size at least two changes by at least two on some long edge. Therefore every nonconstant label is a single coordinate or its complement up to an additive constant.

Fixing the resulting bits gives faces. Any untouched long edge survives in one of these faces, violating the matroid requirement of §1. At least nine bits are necessary by the exact minimum in the table. In fact nine suffice for these two requirements alone, by choosing a minimum hitting set and applying §1. This does **not** give recovery of the weights on nine bits.

This lower bound concerns a fixed list on the original coordinates and the entire family at each state. It leaves open adaptive choices, smaller covering cells, further lifts, and using nonmatroid conditional families. It does not show a failure of WUC, ICP, or even the existence of an individual target requiring nine labels. ∎
