# Small integral slacks on the unrestricted zero-cost face

## Summary

- **PROVED, Theorem 65.** For any binary IDP polytope, slacks one and two transfer independence modulo two from a common zero face. This is a target-dependent reduction and allows arbitrarily many slacks. It does not require either partner to split.
- **PROVED, Theorem 66.** Use any nonnegative integral affine slacks of total value at most three at the target. On the homogeneous span of its minimal face let h be the dimension left in their common kernel. Independence modulo two, hence affine ICP at this target, holds if h ≤ 1, or if h = 2 and some vertex of that face makes all the slacks zero. This uses IDP and a graph on the distinct vertices of a decomposition. No rank, ground size, gammoid or local cover hypothesis enters.
- **PROVED, Corollary 67.** In every degree this includes all targets where each coordinate takes its less frequent value at most three times. In particular every binary IDP polytope has the stronger modulo-two conclusion through degree seven. The [earlier degree-eleven theorem](../../higher/README.md) concerns rational independence. The [earlier saturation theorem](convt_REPORT.md#4-saturated-simplices-for-n--6-task-e) gives more through degree six.
- **EXACT.** On KF-P, eight rank masks of slack three suffice for a two-parameter family beginning at degree twelve. The degree-24 point of [KF-P](nine_REPORT.md) is outside this rank-slack test. [Replay](../code/seven/README.md) and [output](../code/seven/results.txt).
- **OPEN.** The general SBO conjecture, even on the zero-cost face of one unrestricted block, remains open. In particular the proof gives neither a saturated simplex in degree seven nor WUC. The new independence condition excludes even lattice index. It does not exclude odd index greater than one.

## 1. Setting

Let P be a 0–1 polytope with IDP, b = (k,w) integral, k positive and w in kP. Write v for a homogenized vertex (1,x), and work in the cone over the minimal face F at w/k. IDP passes to faces by nonnegativity of the defining slacks, and every integral degree-one point is a vertex by binarity. Thus every integral point of this cone is a sum of vertices, including the empty sum at zero.

Say b passes if b = Σ m_v v with positive integer multiplicities on a support independent over the field of two elements. An odd maximal minor proves independence over the rationals. A saturated support always passes the independence test since it has no nonempty subset summing to an even vector. In the other direction an odd minor need not have absolute value one.

A slack g is an **integral linear form in homogeneous coordinates**, nonnegative on the cone. More generally it can be integral on the ambient lattice intersected with the span of that cone. This condition matters when halving. We use coordinates, their complements and rank slacks, for example g(k,w) = k r(S) − w(S). Write L for the real linear span of the cone, and for a finite collection G put

    K = {x in L : g(x) = 0 for all g in G},       h = dim K.
    Z = {vertices of F in K}.

All zeros in G can be taken simultaneously on a face when Z is nonempty. The dimension h concerns the linear equations, even when the zero face has smaller homogeneous span.

**Parity replacement.** Given a nonempty subset T of distinct support vertices with even sum, remove one copy of each. Decompose the integral half-sum by IDP and use this decomposition twice. This preserves b. For g in G with g(b) ≤ 3 the sum on T is zero or two. In the latter case the half-sum uses exactly one vertex with g = 1, once, and all its other vertices have g = 0. The replacement therefore covers this row with a repeated vertex. This is the basic [parity move](../../higher/README.md#1-parity-and-a-strictly-increasing-distance) with a different choice of extremum.

## 2. Transfer to a proper face

**Theorem 65.** Suppose g(b) ≤ 2 for every g in G. Call a vertex outside Z active. Among decompositions of b maximize the number of rows g positive on some repeated vertex. Fix the active part of such a decomposition. If the remaining sum on Z passes, b passes. In particular if b fails, there is a failing target supported on Z, of smaller degree whenever some g(b) is positive.

**Proof.** Any repeated active vertex has g = 1 on some row and uses its entire budget of two. It cannot occur in a parity relation, since then the sum of that row over the distinct vertices in the relation would be one. If a parity relation uses an active singleton, some row sums to two on the relation. This row had no repeated vertex and now acquires one by parity replacement. No row already covered by a repeated vertex loses it, a contradiction. Replacing the inactive part with any decomposition of its sum retains the maximum since no active multiplicity changes. Choose one independent modulo two. This rules out the remaining relations. ∎

One may thus apply the test again at the actual residual target, with new slacks. For example, on an SBO pair it suffices if the simultaneous zero face is empty or has dimension at most six, by [D6](alln_REPORT.md). This last application uses the earlier computer-assisted result. The transfer itself is a hand proof. The active part must be chosen at the stated maximum.

## 3. Slacks up to three

**Theorem 66.** Suppose g(b) ≤ 3 for all g in G. If h ≤ 1, or h = 2 and Z is nonempty, b passes.

**Extrema.** First maximize the number of rows positive on a vertex of multiplicity at least three. Subject to this, maximize the number positive on a vertex of multiplicity at least two. Call such decompositions optimal. A row counted at the first maximum spends all three units on one vertex with g = 1. This vertex cannot be in a parity relation, and none of these rows can be affected by parity replacement. At the second maximum, every row meeting a parity relation positively must already be covered by a repeated vertex, since the replacement covers every row it touches. Here and below a row meets a set positively when it is positive on at least one member.

If a row meets a parity relation positively, its sum on that relation is two. A repeated vertex outside the relation would cost at least two more. A repeated one inside it must have value one, and another member must contribute one. Thus the row has precisely a double and a singleton, each of value one, and both are selected. This argument also handles slacks that are not binary on the vertices.

**Graph.** Use the distinct active support vertices. Draw an edge for each row whose positive support consists exactly of a double and a singleton, both of value one. Mark every vertex positive on any other row. Call a component closed if none of its vertices is marked. Every active vertex meets some row, so a closed component has an edge. In a parity relation the active part is a union of whole closed components. Each such component C has sides A of doubles and B of singletons. Write A and B also for their respective sums, one copy per vertex. Then

    component contribution = 2A + B,       D_C = A − B in K.

On every row meeting C both sums have value one, and both vanish on the other rows. Different closed components meet disjoint sets of rows.

**Real independence claim.** The vectors D_C are independent over the reals. Their span meets the nonnegative cone generated by Z only at zero.

Indeed, suppose Σ t_C D_C = z with z in that cone and some t_C nonzero. Vary the coefficients of the vertices of each C to 2 − λ t_C on A and 1 + λ t_C on B, adding λz on Z. Increase λ from zero until the first coefficient on a component becomes zero. This occurs in finite time, and the other side of that component then has coefficient three. The new representation is real, but the original triples have been retained and one can reserve three copies of each vertex on the newly tripled side as well. After subtracting the reserved copies the remainder is an integral cone point. IDP completes it. This strictly increases the first maximum, which proves the claim. In particular a zero difference is impossible.

**Consequences.** Under the stated hypotheses there is at most one closed component. This follows by independence for h ≤ 1. For h = 2 with Z nonempty, two independent differences would span a vertex in Z. Also Z has at most two vertices, since all its vertices have degree one and a line contains at most two distinct binary points. Any two distinct vertices are independent modulo two. Thus if an optimal decomposition fails the independence test, there is exactly one closed component and every parity relation uses it. No such component is possible when h = 0 or when h = 1 with Z nonempty.

**Effect of one replacement.** Assume toward a contradiction that b fails. Use a parity relation in an optimal decomposition. Write D = A − B and let E be the sum of the selected vertices in Z. Write an IDP decomposition of (A+B+E)/2 as C + U, where U is the full sum of its vertices in Z and C contains only active vertices. It covers each row of the old component once, and no other row. Thus C has distinct vertices. After replacement the old A remains once and C occurs twice. They cannot overlap, since that would increase the triple maximum. No outside active vertex occurs in C, since it meets a row outside the component. All affected rows remain covered by doubles and no other row is changed. The new decomposition is optimal.

The new rows on A and C form one or more closed components, since each has just one vertex from each side. The real independence claim and the bound above force exactly one, even if the new partition initially seemed able to split. Its difference is

    D' = C − A = (−D + E)/2 − U.                              (1)

Both E and U can be nonzero. In particular one cannot simply assume the difference halves on a zero face with two vertices.

**Zero or one vertex in Z.** For Z empty, (1) halves the nonzero integral vector up to sign, impossible indefinitely. For Z = {p}, apply the integral map x ↦ x − deg(x)p. It kills E and U but cannot kill D by the real independence claim. Again the nonzero integral image halves up to sign. Equivalently minimize its positive integer norm among optimal decompositions.

**Two vertices in Z.** Write them as p,q. They span K and are a lattice basis there. The degree and a coordinate distinguishing p,q recover both coefficients integrally. By the real independence claim, after naming the endpoints suitably,

    D = m p − n q,          m,n positive integers.

Let r,s be their current multiplicities, allowing zero. The two integers

    X = m − r,              Y = 2n − s

are strictly positive. Indeed using three copies of A instead of 2A+B costs D, and three copies of B cost −2D. If either deficit were nonpositive the corresponding replacement could be paid from r p + s q with a nonnegative integral remainder on the endpoints, increasing the triple maximum.

Minimize X+Y among optimal decompositions. Modulo two the active sum A+B is congruent to D. Thus E = e p + f q with e = m mod 2 and f = n mod 2, and r ≥ e, s ≥ f. If n = s = 1, switch 2A+B to A+2B and change the endpoint counts to r+m, s−n. This is optimal and has no q left. The active difference has changed sign, with odd q coefficient, so there is no parity relation. This contradicts failure.

Otherwise write U = a p + b' q. We have m ≥ 2 since m = 1 would give r ≥ e = 1 and X ≤ 0. Thus (1) gives a strictly negative p coefficient. Its q coefficient must then be strictly positive by the real independence claim. With the new positive endpoint first, the parameters become

    m' = (n+f)/2 − b',        n' = (m−e)/2 + a,
    r' = s−f + 2b',           s' = r−e + 2a.

Consequently Y' = X and

    X' = (n+3f)/2 − s − 3b' < 2n − s = Y.

For the strict inequality use n > f. Equality n = f could only be n = 1, which forces s = 1 by s ≥ f and Y > 0 and was handled by the switch. This contradicts minimality and proves Theorem 66. ∎

## 4. Consequences on one block and on arbitrary pairs

**Corollary 67.** For any binary IDP polytope, b passes if min(w_i,k−w_i) ≤ 3 at each coordinate. This includes every k ≤ 7. The conclusion applies to arbitrary SBO common bases, to the paired zero-cost face for any SBO block, and to all cells (5) of [Theorem 60](defects_REPORT.md#2-a-necessary-and-sufficient-test-for-paired-padding) for SBO blocks.

**Proof.** Take one of x_i and degree minus x_i of smaller total per coordinate. Their common kernel on the homogeneous span has dimension at most one since every spatial coordinate there is either zero or the degree. Apply Theorem 66. For SBO pairs use the Davies–McDiarmid IDP consequence recalled in the [degree proof](../../higher/README.md). For an arbitrary SBO block A on 2n elements, intersect its bases with one choice per pair. Keeping one bit per pair is an integral affine isomorphism with integral inverse. This is the zero-cost problem, including the construction A = M ⊕ N* of [Theorem 15](nodecube_REPORT.md). For the other cells, the necessity proof of Theorem 60 realizes each as an integral affine copy of a face of the SBO padded intersection. Hence each is binary with IDP. ∎

Theorem 60 also transfers the modulo-two conclusion from each local degree-k target to the combined target when the local hypotheses hold. In its sufficiency proof, choose the count simplex saturated, use integral multiplicities, and couple along the temporary bits by forests as there. A dependence modulo two projects to zero on the two marginal lists because the temporary bit is integrally recoverable. Their independence makes all marginal coefficients zero. Leaf removal gives zero on every coupled column, also modulo two. Repeat through the blocks. No bound on the number of blocks is needed.

**Unrestricted reduction.** If the SBO conjecture fails, first pass to a failure of independence modulo two and minimize the degree for this stronger property over all targets of the pair. It has degree at least eight and all positive integral slacks on the minimal face are at least three, by Theorem 65. In particular every varying coordinate occurs on each side at least three times. For the rows of value three, h must be at least three, or equal to two with no simultaneous zero vertex. One can use the full collection since a finite basis of the span of the forms defines the same kernel. The face may change during reduction. The resulting target need not itself fail affine ICP. In particular this does not lower the existing degree-twelve lower bound for an actual affine failure.

**Where the argument stops.** With h = 2 and no zero vertex, two independent closed components are possible in the linear argument. When both enter a parity relation, (1) controls the sum of the new differences, which does not force either individual difference to decrease. With budgets of four the obstruction starts earlier. A parity move on two doubles can leave two singles and a new double on the same row. The closed-component description need not hold. The graph and the real independence claim in §3 still hold in arbitrary h for budgets up to three.

## 5. Examples and controls

**A switch that actually occurs.** In three binary coordinates take

    p = 000, q = 001, A = {100,010}, B = {111}.

Use just the first two coordinates as slacks. The polytope on these five vertices has IDP. In homogeneous notation q + A = 2p + B. In any nonnegative real representation subtract as much as possible from the left side and add the corresponding right side. This eliminates q or one of the two vertices of A. Each resulting four-column system has absolute determinant one, by expanding at p and using the other two unit vectors and 111. Thus integral points have integral representations. At (7,3,3,2) the two multiplicity lists in the displayed order are (1,1,2,2,1) and (3,0,1,1,2), by the same relation and independence of four columns. Both are optimal. The first has D = 2p−q and n = s = 1. The second executes exactly the endpoint switch. This is a binary IDP illustration with no assertion that the five vertices form a matroid pair.

**KF-P (EXACT).** Use type 7 and permutation 013458267 as in [the nine-element checks](../code/nine/point.py). The verifier reconstructs 67 common bases, and checks matroid exchange and strong orderability for all 4,005 pairs per partner (one successful bijection per unordered pair, testing both directions on every subset). At

    b = (12, 4,3,3,3,3,6,8,9,9)

the minimum proper nonempty rank slack is three. The rows attaining it have masks 128, 193, 256, 457, 495, 503, 507, 509, using the smaller rank of the two partners. Their evaluations on the common vertices have rank seven in the homogeneous dimension nine. All coordinate boxes are strict, as are all proper nonempty rank bounds, so this is the full face. The simultaneous zero vertices are p = 417 and q = 480. The same test applies to b + i p + j q for all nonnegative integers i,j. At the starting target three coordinates already have minority count greater than three.

A decomposition with support rank eight over the rationals but seven modulo two is

    424 + 228 + 389 + 450 + 360 + 464 + 210 + 353 + 210 + 424 + 389 + 353.

Here addition is of homogeneous columns indexed by masks. A certificate with independence modulo two for the whole family is

    3(75 + 432 + 452) + (1+i)417 + (2+j)480.

This pair already has WUC by KF. The example tests the new sufficient condition. At the former degree-24 point the minimum rank slack on a proper nonempty set is ten, so the small rank rows give no reduction there.

**Negative controls (EXACT).** For M(K₄) and opposite pairs, M(K₄) fails SBO. The four common columns give the all-ones vector in degree two by halving their sum, with no complementary pair available. IDP fails at the very step used for parity replacement. The binary IDP example C10P has a degree-ten failure at (6,5,4,4,4). The target is the sum of its ten vertices. The verifier appends every nonnegative integral evaluation vector of total one, two or three to the matrix of homogeneous vertices. Each raises the rank. Thus even allowing arbitrary affine rows there is no such positive integral slack, and the kernel has dimension six. The verifier also checks the primitive facet normal with a coefficient of magnitude two, excluded for the matroid chart by [Lemma H](alln_REPORT.md). Neither control contradicts the results.
