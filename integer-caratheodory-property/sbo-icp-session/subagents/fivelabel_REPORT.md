# Choosing a recoverable vertex with five labels

## Summary

- **PROVED, Theorem J5.** Suppose X,Y,T partition the common ground set of two strongly base orderable matroids M,N. Every permutation of Y preserves M and every permutation of X preserves N. If |T| ≤ 3 the common bases have a weak unimodular cover and hence affine ICP in every degree. Ranks, coranks and private set sizes are arbitrary. More generally both partners need only exclude M(K₄) as a minor. This removes the parallel-class test in [Theorem J §3](histogram_REPORT.md) for SBO pairs.
- **PROVED.** A private matroid can give several bounds on sums of two disjoint edge weights. At fixed private data, two different pairings with bounds strictly below the mass on the four active labels would force an M(K₄) minor. This permits an objective that avoids every essential two-edge bound at an optimal vertex. No solver or finite classification enters the proof.
- **EXACT.** A connected rank-six, corank-seven non-gammoid SBO pair has no shared product cut and dimension 12. An arbitrary vertex of the state-weight polytope can give half-integral weights on an integral input. An explicit saturated support works at the same target.
- **OPEN.** This does not resolve the general SBO conjecture. The separation into conditional matroid bases and the small size of the label set matter.

## 1. The state system (PROVED)

Use the [recovery lemma and slice construction](histogram_REPORT.md). For |T| ≤ 2 use J. For three elements take the two upper count bits g,h and the three elements of T as labels. At fixed target each side has a matroid A without an M(K₄) minor on a private set E and four of the five labels, ignoring one. Indeed these are minors with a possible loop. For the SBO case recall that an ordering of bases completed by a common set fixes that set, and §2 exhibits the obstruction in M(K₄). The two sides ignore **different** labels. The number of selected labels is fixed. Dualizing both sides and complementing every bit if necessary, only states of size two need consideration. The other sizes zero and one determine the weights immediately. Complementation preserves exclusion of M(K₄), since the tetrahedral graph is planar self-dual and minors dualize.

We prove the result for this abstract system of two factors excluding this minor, including cases with fixed bits. Write λ for the weights on pairs of labels, with total 1 and prescribed degrees. An edge e is locally available when its active labels extend by private elements to a base. Use only edges available on both sides. For a side with rank function r, private target x, and active labels L, the remaining tests are
```
x(C) ≤ Σ_e λ_e [r(C ∪ (e ∩ L)) − |e ∩ L|]       (C ⊆ E).
```
The private total is already fixed by the degrees and total. Feasibility follows from the target representation. The same tests characterize the local distributions separately if one keeps every locally available state.

By [J §2](histogram_REPORT.md), after subtracting known degree and total terms, each row is constant or an upper bound on one edge, except when the restriction to L after contracting C has two parallel classes ab and cd, each a nonloop pair. Then the row is
```
λ_ab + λ_cd ≤ δ(C),         δ(C) = r(C) − x(C).
```
Let p be the degree of the ignored bit. Call such a row effective if δ(C) < 1−p. Otherwise it is redundant, since all edges internal to L together have mass 1−p. A one-edge bound is integral linear in the homogenized data. All statements about tight rows below concern the original private tests, including any redundant ones.

## 2. At most one effective pairing per side (PROVED)

Suppose contractions of C and F give ab|cd and ac|bd respectively. Write H = C ∩ F, U = C ∪ F and m = r(C)+r(F)−r(H)−r(U) ≥ 0. Then
```
δ(C)+δ(F) = m + δ(H)+δ(U).
```
All private slacks are nonnegative. Modulo U all four labels are loops or all are in one nonloop parallel class, since each of the four parallelisms persists or collapses to loops. The expected number of active labels in a state is at least one, but can be less than two because of the ignored bit.

For this reason we first record the precise slack bound. If p is the degree of the ignored bit, x(E) = r(A)−2+p. Submodularity or the rank inequality on U ∪ L gives
```
δ(U) ≥ 2−p−r(L modulo U).
```
Indeed the active label marginal sum is 2−p and the private and active marginals come from bases. If both pairings are effective then the left side in the previous slack identity is strictly less than 2−2p. This rules out the loop case and also rules out m ≥ 1, since either would give at least 2−p. Thus m = 0 and the four labels have rank one modulo U.

Contract H and take bases I,J of the remaining parts of C,F respectively. Their union is independent by m = 0. Keep just I,J and the four labels. Then I ∪ J ∪ {a} is a basis. In its fundamental circuit for b only I and a can occur besides b, since a,b are parallel modulo I. Some i in I occurs since a,b are independent modulo J. Likewise the circuit for c uses some j in J, and otherwise only J and a besides c.

Contract all of I ∪ J except i,j. The resulting rank-three matroid has triangles iab and jac by the fundamental circuits. Modulo i we have the two original classes ab and cd, still distinct and nonloop since a,c are independent modulo i by the basis i,j,a and triangle jac. Modulo j we similarly have ac and bd. Hence icd and jbd are also triangles. In detail the labels c,d are independent before contracting i by their independence modulo j, and likewise b,d before contracting j. There are no other dependent triples. Every triple of labels includes a pair from one of the indicated triangles and its third label is outside that line by the corresponding contraction. With one of i,j the contractions decide the triple, and each label is outside the span of i,j since it survives contraction of U.

This is M(K₄). For the complementary bases abc and dij both b and c can be matched only to d in a symmetric single exchange, so this minor is not SBO. Its exclusion proves uniqueness of the effective pairing. ∎

## 3. Selecting the vertex (PROVED)

For each side with an effective pairing add the sum of its two edge weights to the objective. Minimize this linear objective and choose a vertex λ of the minimizing face. We show that on the positive support of λ the fixed degrees, total and tight **one-edge** rows alone determine λ. This is the step needed for integral recovery.

First recall an uncrossing fact. For one side the tight private sets form a lattice under union and intersection, including the empty and full sets. Indeed the conditional ranks on the right in §1 are submodular and the left is modular. For two tight sets equality holds in submodularity for **each** conditional rank with positive weight. Thus on the support of λ the vector of their conditional ranks, as a function of a tight set, is modular on this lattice. Its values on any maximal chain span all its values. To see this, intersect a tight set with successive chain members. Whenever this intersection grows, its union with the preceding chain member is the current chain member by maximality. Hence the increment of the vector is the successive chain difference by modularity. The initial vector is zero.

Fix a side with a tight effective pairing ab|cd given by C. If one of its two edges has weight zero, the row becomes a one-edge bound on the support with integral recovery. Suppose both are positive. We examine the two possible switches subtracting a small common amount from ab and cd and adding it to ac and bd, or to ad and bc.

**Availability on this side.** Each new pair is independent since it is independent modulo C. It spans all labels modulo E. Indeed after contracting E the two original parallel classes can merge or become loops, and either ab or cd alone spans the label restriction there by availability of both. Thus both classes have become loops or they coincide as one nonloop class. Independence and spanning modulo E suffice to complete a pair by private elements.

**A tight bound that prevents a switch.** Only a tight one-edge bound on a cross edge (ac,bd,ad,bc) can prevent one of the switches on this side. The effective pair sum decreases, every other two-edge row is redundant by §2, and all other single edges are unchanged or decrease. A class of size three gives a bound on the complementary edge through the ignored label, which is unchanged. Therefore any such blocking row comes from a private set F giving a parallel class of exactly two cross labels. A second nontrivial class would be a different two-edge pairing, already accounted for as redundant.

In this case use a maximal tight chain through F. No member can give the effective pairing ab|cd. Below a set giving ab|cd a cross pair could not already be parallel, since the four labels survive there as nonloops in two different classes. Above such a set a surviving cross pair would bring all four labels into its class. This excludes both orders. By the uncrossing fact, on the positive support every tight row now lies in the span of chain rows subject only to one-edge bounds and the known totals and degrees. Indeed a redundant tight pair sum equals 1−p and on the support just counts all edges internal to L. Its row is already given by total and ignored degree.

**If neither switch is blocked on this side**, both are possible for sufficiently small amounts, by the finite system of tests. At least one switch is also possible on the other side. Take a base of each of the two states in a representation there, with positive coefficients. Three of the four labels a,b,c,d are active there. Suppose ab faces c, with d ignored, renaming within and between the two pairs if necessary. Symmetrically exchange a with an element of the second base. Such an element exists because the fundamental circuit of a in the second base must contain an element outside the closure of the first base minus a. If the element is c, leave d in the second state. If it is private, move the ignored d to the first state. Either operation gives a different opposite pair preserving the sum of the two private vectors. Replacing a small equal mass of the two bases realizes the switch on that side. The two sides can be coupled again by §1.

This switch reduces the chosen side's objective term by twice the amount. The other side's term increases by at most the amount, since one of the four labels is ignored there and at most one new edge can count. This contradicts minimality.

It follows for **each** side that we can discard all two-edge equations on the support except those reducing to one edge there, without losing any rank. Since λ is a vertex of the original polytope, the remaining equations determine it uniquely. Include the zero edges as fixed. Every fixed edge is now given by an integral linear formula in the homogenized data. On the other edges the unsigned degree columns are independent (their sum of rows is twice the total row). With five labels, leaf elimination and total on the possible single odd cycle recover all weights integrally by [J §2](histogram_REPORT.md). Only tight original equations and zero coordinates were used for recovery, so they persist on all linear combinations of the chosen support. The [recovery lemma](histogram_REPORT.md) gives a saturated simplex. This proves J5. ∎

## 4. A half-integral vertex and a saturated alternative (EXACT)

Use the [108-base seed C of J §4](histogram_REPORT.md) on both sides, in the new order
```
private     shared    glue
1 2 5 7 8    0 3 4      6
```
Use X = 0,…,4, Y = 5,…,9 and T = 10,11,12 in the global coordinates. As in J attach the uniform matroid of rank three on the opposite private set plus its glue point, by a 2-sum. Each partner has 1,080 bases and contains C as a minor. The same 2-sum arguments give connected non-gammoid SBO matroids. The [checker](../code/histogram/five.py) verifies the minor, connectivity, 717 common bases, affine dimension 12, and all product cuts. The only nontrivial cuts in either matroid isolate a subset of size at least two of its five uniform elements. There are 26 such cuts each and none shared. In particular neither matroid has a larger set of interchangeable elements, so the two-element remainder bound of J does not apply. The independent C++ SBO test also accepts all 582,660 unordered basis pairs of each partner.

Write 0,1,2 for the shared labels **in state notation**, 3 for the upper Y count g and 4 for the upper X count h. Both lower counts are two. All ten states occur. On the first side, using private positions 0 through 4, contracting 04 gives the two parallel classes 01 and 23 among the active labels. Contracting 13 instead gives classes 02 and 13. Thus the five-label sufficient test in J fails. The other side has the same contractions with label 4 replacing 3.

Take degree three with numerator
```
3 0 2 0 2   2 2 3 0 0   2 1 1.
```
In the following computation scale all weights to total three. The state degrees are (2,1,1,1,1). The first side's contraction of 04 imposes λ₀₁ + λ₂₃ ≤ 1 and the second side's imposes λ₀₁ + λ₂₄ ≤ 4 (rank two times three minus the corresponding private sum). Only the first bound of these two is effective, since the internal mass on either side is two.

Using bit masks as in J, take half a unit on each of 3269,4325,5329,2289 and one unit on 1205. These bases have states 01,23,02,13 and 04 respectively. This is feasible and gives a **vertex** in state weights. On these five edges the degrees force weight one on 04, equal weights t on 01 and 23, and weights 1−t on 02 and 13. The tight first bound forces 2t = 1. Thus arbitrary vertex selection would fail integral recovery.

Instead take one unit on each of 5329,2277,1205, of states 02,13,04. The first side's effective pairing has objective term zero. On the second side contracting 13 gives slack 6−(2+0) = 4, and contracting 04 gives slack 4. The checker inspects all 32 private subsets on each side. Only 04 and 13 give two nontrivial parallel classes. Thus the objective is minimized at zero, and the degree equations determine the weights uniquely on this three-edge support. The three global columns have a saturated homogenized span by exact integer elimination. The failure concerns vertex selection only.

## 5. Remaining obstruction

With four remaining elements one has six labels. A state may be a triple even after complementation. Even for pairs, two disjoint triangles support half a unit on each edge at unit degrees and integer total three. There is then no last odd cycle whose weight can be determined from the total alone before recovering the other cycle. This example only concerns the degree equations. A proof for larger interfaces would have to select the support more carefully or introduce further equations. For general pairs there is also no reason the families left at a fixed state are matroid bases. The graphic control violates the minor hypothesis. IDP by itself, as in the ten-vertex control, supplies neither the conditional matroid families nor the exchange argument.
