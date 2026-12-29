# Transfers in the paired reduction and two nodes with compatible bounds

## Summary

- **PROVED, Lemma 53.** In the paired reduction one can transfer to the other literal value along a single cycle of tight blocks, preserving the common tight rows of two prescribed vertices. The transfer changes at most two exchanges at each node with compatible bounds, even with arbitrary matroids elsewhere.
- **COMPUTER-ASSISTED, Theorem 54.** There is no constant bound on the dimension of a face carrying the mass of the smallest literal. This holds at interior targets of Theorem 15 and also for **two highly connected non-gammoid SBO partners**, with indecomposable common polytope and smallest literal **above 5/12**. In particular restricting the removed vertices to an edge cannot work in general. This is a limitation on a proof strategy.
- **PROVED, Lemma 55.** A reciprocal weight argument eliminates any cover of the failed single-vertex steps by just two rank rows, without a paving assumption.
- **PROVED conditional on minors, Theorem 56.** Two exceptional SBO nodes with compatible bounds, including rows deep on **both** sides, work among gammoid-covered partners under a test on minors. For fixed bounds on the rank deficits and size excesses the test concerns only bounded sizes. A version with one stronger minor hypothesis allows all Proposition 17 partners. Both give WUC and affine ICP. The one-node result used in the induction has computer-assisted base cases.
- **EXACT.** [Replay](../code/transfer/README.md) includes KF-P and all eight paired targets of Rule 1′. Every one admits a two-vertex step on an edge at the minimum literal.
- **OPEN.** Removing the minor hypothesis, unrestricted paired WUC and the general SBO question about ICP. No explicit new matroid outside Proposition 17 passing the bounded test is claimed. These are internal checks.

## 1. Which transfer survives pairing?

For a pair M,L take N = M ⊕ L* against one per pair as in [Theorem 15](nodecube_REPORT.md#1-theorem-15). The map v ↦ (v,1−v) is an affine lattice isomorphism onto the common polytope, with integral homogenized inverse on its image. If we drop N, the relaxed traces at g = 1 just fix the corresponding pair. The coloop and loop of [Theorem 52 §5](multistar_REPORT.md#5-columns-and-a-transfer-lemma) force a flip of **that pair alone**. In this direct sum the flip changes the size on M and cannot restore N. Even the simultaneous tight-set test there sees just the same exceptional pair. Instead keep both matroids throughout the transfer.

**Lemma 53.** Let u,v be vertices of any common-base polytope with g(u) = 0, g(v) = 1 for a coordinate or its complement. There is a neighbor w of u with g(w) = 1 in the smallest face containing u,v. Thus w agrees wherever they agree and satisfies every rank equality tight at both. On the edge uw the changed coordinates make a single alternating cycle between the component blocks of the two minimal matroid faces at its midpoint. For a paired partner, contracting its degree-two blocks gives the corresponding cycle through the specified pair, possibly a loop.

*Proof.* The edge directions at u in this face generate its tangent cone, which contains v−u. An increasing edge exists, and integrality gives value one at its other end. At the midpoint the directions of the common face are the intersection of the two spaces of matroid face directions, since these are precisely the two sets of active equations. Each matroid face is a matroid base polytope, with directions given by zero sums on its components (equivalently, take the blocks of a maximal tight chain). Coordinates unchanged on uw are fixed by box equations. Draw each changing coordinate as an edge between its two blocks, oriented according to its sign of change. This gives balanced degrees. Its circulation space has dimension one, since uw is an edge. With every edge used, there is just one simple cycle, including the possibility of two parallel edges. ∎

Here and below a **compatible** node of rank r on E has the description from [Theorem 21](mixedgap_REPORT.md#1-statement), the rank slice of the box and integral rows

    y(K) ≤ a_K,     j = a_K + a_L − r − |K ∩ L| ≥ 0     (K ≠ L).

Write f_K(y) = a_K − y(K). With I = K ∩ L and O = E − (K ∪ L),

    f_K(y) + f_L(y) = j + (1−y)(I) + y(O).                       (1)

**Local bound.** Every common edge changes at most two exchanges at such a node. Indeed, on the varying coordinates there is just the total equation if no row is tight at the midpoint. If K is tight, every further tight L is complementary to K there by (1). Thus one can use at most two blocks, K and its complement, in the cycle proof. Each visited block loses and gains exactly one point. This bound applies simultaneously at all compatible nodes. In particular given any distribution of mean x, one can send its whole g = 0 part into g = 1, increasing the expectation of any subset count or slack on such a node by at most 2(1−g(x)). No SBO assumption is needed here.

## 2. Exact paired tests and an obstruction in arbitrary connectivity

The replay constructs both matroids in each case and checks ordinary exchange and strong orderings on every base pair. It computes ranks on all subsets, tests Lemma 53 at every ordered pair of common vertices and every differing coordinate, and checks a removal at each of the nine targets. Edge recognition uses the two partitions at the midpoint, grouping changing coordinates by identical membership in every jointly tight set on that side. These give the same equations as a maximal tight chain, since tight sets are closed under union and intersection and cannot split a chain block.

For a target x = z/k and minimum literal g of value s, the two vertices v,w have g = 1. In numerator units the weights α,β are positive integers adding to ks. For every subset row with capacity a the script checks

    α f(v) + β f(w) ≤ ka − z(K).

It checks the box separately and finds a tight row whose two heights differ by one. The residual face is tight on this row and on g = 0. The two equations recover both weights integrally on homogenized columns. Hence adjoining the two vertices to a saturated residual simplex preserves independence and saturation. KF-P has dimension at most eight, the paired 14-element cases at most seven. The two independent cuts lower the dimension by at least two, so [Theorem D6](alln_REPORT.md) applies by SBO and IDP. This certifies these points only.

**Theorem 54.** For every positive integer T and arbitrarily high connectivity of the non-gammoid SBO node there is a paired example with the all-halves point and the target interior in its base polytope. The smallest literal s of the target exceeds 5/12. In **every** representation of the target by common vertices, every face of dimension less than T carries total weight strictly less than s. The common polytope can be required to have no nontrivial affine product decomposition. The same mass bound and indecomposability hold for an interior target with **both** partners non-gammoid and of arbitrarily high connectivity (without the all-halves requirement).

*Proof.* For the nine-element [KF-P point](../code/nine/point.py) p = (10,10,11,10,10,11,12,11,11)/24 the maximum removable weight of one vertex is 7/18. Specifically for each of the 67 common vertices v there is a subset slack f with

    f(v) ≥ 1,     f(p) ≤ (7/18) f(v).

The replay verifies these inequalities and the maximum by all subset ratios. Already in a T-fold product, vertices carrying 5/12 must vary in every factor. We give the interior version because adding the usual padding of Theorem 15 would introduce small literals.

Use the paired encoding of T copies of KF-P. Write A for the resulting SBO sum of rank n = 9T on 2n old elements. Set m = n+1 and choose b ≥ 7m as large as desired. As in Theorem 15 take b free coextensions C and then b free extensions D. Enlarge C to size 2(b−m) by principal extensions on its span. In the dual enlarge D to this same size on its dual span, then dualize back. Each operation preserves SBO by [Lemma 4a](onesided_REPORT.md). C originally has rank b and D has dual rank b even after enlarging C, since the non-D elements still span.

For a set of the final rank n+2(b−m), with old part X and counts c,d in C,D, the basis test is exactly

    c ≤ b,     |D|−d ≤ b,     |X| − r_A(X) ≤ b−c.                 (2)

Indeed before enlargement the rank formula in Theorem 15 gives the last condition for sets of size n+b. The original C elements are interchangeable, as are the original D elements. A principal extension on the span of C lets a new element take the place of any unused old C element, up to b slots. More formally, the bases using the new element are precisely those obtained by replacing a selected C element in an old basis. This preserves the count test by induction. The dual operation does the same for unselected D elements, increasing the total rank by the number added. This gives (2).

The initial construction has connectivity function at least min(b,|S|,|Sᶜ|) by Theorem 15. This persists under each extension. For the side receiving the new element there is nothing to prove if its old size was at least b. Otherwise its rank increases by one since the extension span has rank b, and the opposite rank is unchanged. Connectivity is dual invariant.

The all-halves point is interior. Average all sets with |X| = n and c = d = b−m independently and uniformly. They satisfy (2). Any supporting linear functional tight at the average must be constant on these bases, hence constant within each of the three coordinate groups. All single exchanges between groups from these bases are feasible too, since the new old part has size at most n+1 and if c increases it has size at most n. The three constants must therefore coincide.

Keep the old pairs. Put b−7m internal pairs in each of C and D and make 12m cross pairs. Define y on the face c = b by taking the old paired product target, half on internal pairs, and 7/12 on C against 5/12 on D on each cross pair. This is feasible by choosing exactly 7m cross pairs toward C uniformly and independently of the old representation. Indeed on c = b the pairing gives |X| = n and (2) requires X to be an A-base. Thus this common face is a product of the T KF-P polytopes and the padding choices.

Take x = (1−ε)y + ε·1/2 with ε = 1/(1000m), so x is interior in the SBO polytope and has smallest literal s = (1−ε)5/12 + ε/2. In any representation the mass off c = b is at most εm by the mean deficit. For any face of dimension less than T, its intersection with c = b is empty or a product face fixing some KF-P factor at a vertex v. Apply the displayed certificate for v to the first copy of that factor. Its slack f is nonnegative throughout c = b, at least −9 elsewhere, and its mean differs from f(p) by at most 9ε. The mass in the intersection is at most 7/18 + 9ε + 9εm. Including all off-face mass still gives at most 7/18 + 19/1000 < 5/12.

This bound concerns simultaneous removal of total at least s. Smaller removals are possible. Even the total s is attainable with two vertices here if their common face can be large. Use the same KF-P certificate (75,113 with masses 8,2 out of 24) diagonally on the old factors. On the padding choose an arbitrary internal orientation and 7m cross pairs toward C for both vertices. This choice can carry 5/12 in the padding distribution since after subtraction the remaining cross marginals are between zero and one after normalization and sum to 7m, a uniform base polytope. Couple the remaining marginals independently. For the all-halves part use the first vertex and its complement with equal weights, feasible by (2) since c of the complement is b−2m. This observation asserts feasibility only.

**Indecomposability.** Take b = 7m, increasing T first if needed for any desired connectivity lower bound. Now all padding pairs are cross pairs. Any affine product decomposition of a zero-one polytope separates its nonconstant coordinates between factors. Indeed a coordinate is a sum of affine functions on the factors and cannot take only two values at product vertices if two summands vary. Paired coordinates must belong together. All C bits must belong to one factor, since at c = b we have all b-subsets and the face maximizing their sum would fix the count in each factor separately. No old bit can belong to another factor. Start with an old paired vertex at c = b. Flip just that old pair and lower c by one by flipping one padding pair. The nullity of X increases by at most one, so (2) holds. If the old bit belonged to another factor, recombination would permit the isolated old flip at c = b. This contradicts the fixed size on its first summand. Hence no product exists.

**Two non-gammoid partners.** Instead start with the two T-fold sums on the same N = 9T points, of rank r = 4T. Apply the same construction to each on identical padding with m = N+1, b = 7m, with **no** pair constraints. The count test (2) is unchanged, using the respective old matroid and final rank r+2(b−m). To check connectivity before enlargement in this rectangular case, the rank of S with old part X is the minimum of r+b, |S| and r_A(X)+b+|S ∩ D|. A spanning side gives the claimed cut bound. If neither side spans, two rank terms add to at least r+2b by subadditivity, two sizes do also, and in the mixed case use |X| + r_A(E_old−X) ≥ r and all b free extensions counted across the cut. The extension proof above applies verbatim.

On the simultaneous face c = b, d = |D|−b the old part is the product of T KF-P polytopes. The padding choices are independent uniform bases on the two sets. In either construction contracting fixed selections of these sizes and deleting the remaining padding recovers the old matroid by (2). Both KF-P partners have the type 7 minor certified to be non-gammoid in [the nine-element report §2](nine_REPORT.md#2-two-genuinely-non-gammoid-partners), up to relabelling. The replay checks its five long lines after contracting 6 and deleting 0. Gammoids are minor closed.

Let y have the original product target on the old points and constant 7/12 on C and 5/12 on D. It is on the simultaneous face. Let z have constant 4/9 on the old points and 1/2 on all padding. The averaging and single-exchange proof for all halves above now uses |X| = r. It proves z interior in the common polytope of full dimension relative to the **single total equation**, since every indicated set and every single exchange is feasible on both sides. A product would fix the total separately on two nonempty coordinate groups, impossible by that dimension.

Take x = (1−ε)y + εz with ε = 1/(2000m). Again s > 5/12. The two mean deficits together bound the off-face mass by 2εm. The same argument as before bounds the mass of any face of dimension less than T by

    7/18 + 9ε + 20εm < 5/12.

This completes both versions. ∎

**Consequence for reductions.** The same two-partner construction works with any old pair of equal rank with nonempty intersection. First append a KF-P factor if necessary so the old rank is strictly between zero and the old size. Use the old rank divided by the old size in place of 4/9 for the interior argument. Its common polytope is a face after fixing the padding selections. Thus even restricting to pairs of arbitrarily high connectivity with indecomposable common polytope preserves the general WUC and ICP questions, since both properties descend to faces. To insist on two non-gammoids one may first append a fixed KF-P factor and take a vertex there on the recovering face. This reduction by itself gives no minimum-literal bound at a general target.

## 3. Two ways to use two rows

Let x be in the relative interior of its minimal common face F of positive dimension. Take s to be the smallest positive literal (coordinate or complement), g a literal attaining it, and G the vertices of F with g = 1. Thus 0 < s ≤ 1/2. For v a vertex of F let t(v) be the smallest value at x among literals equal to one at v. For any nonnegative integral affine height f write δ_f = f(x).

**Lemma 55.** Give each height f the set of vertices where δ_f < t(v) f(v). If these sets cover all vertices, every fractional cover has weight **strictly greater than two**.

*Proof.* Take a distribution of mean x on the vertices. A set of positive probability for f has δ_f > 0. On this set 1/t(v) < f(v)/δ_f, so its integral of 1/t is strictly less than one. The same strict bound holds for null sets. But

    E[1/t(v)] ≥ E[g(v)/s + (1−g(v))/(1−s)] = 2.

Multiply the individual bounds by the cover weights and add. ∎

In particular, two rank rows cannot explain failure of every single-vertex step. This argument also applies if membership requires height at least two or comparison with the first height-one event. The replay gives minimum **integral** cover sizes 8 to 10 on the nine targets, using the stronger first-event tests and the tighter of the two rank bounds on each subset.

**Relation to [Lemma 46](widepaving_REPORT.md#2-the-two-heights-add-up).** There is also a weighted transfer substitute when only G is covered. Suppose every vertex of G has f ≥ a or h ≥ b, with δ_f < as and δ_h < bs, for positive integers a,b. Suppose the changes of both heights along any edge of conv G where they move oppositely are at most two in absolute value. This follows from Lemma 53 for subset slacks at two compatible nodes. Then some vertex with g = 0 has f+h ≤ 1.

Indeed some vertex of G has f < a and some has h < b by averaging. Minimize λf+μh on conv G while moving the weights from (1,0) to (0,1). At some positive weights there are adjacent minimizers on opposite sides of f = a, by finiteness and connectivity of each minimizing face. Their common cost is strictly below λa+μb by the conditional mean bound, so the endpoint with f ≥ a has h < b. The two opposite jumps cost the same. Hence the minimum is at least λa+μb−2 min(λ,μ), using f ≥ a at one end and h ≥ b at the other. The unconditional mean then gives

    E[f+h | g = 0] < 2s/(1−s) ≤ 2.

This recovers the small-height conclusion needed for a two-row contradiction without asserting the pointwise sum inequality of Lemma 46. We use Lemma 55 below because it also works for unrestricted jumps.

## 4. A bounded reduction for two compatible nodes

For each compatible node let q be the corank, n = r+q and M = max(r,q). Discard vacuous rows. Write

    d_K = r−a_K,       e_K = |K|−a_K,       m_K = min(r−d_K,q−e_K),
    c_KL = n−d_K−e_K−d_L−e_L = 2j + |I| + |O|.

Here d_K,e_K are positive and m_K is the maximum of f_K on the rank slice. Use the same definitions in every coordinate minor, restricting each row, lowering its capacity by the number of contracted points it contains and discarding vacuous rows. A coordinate minor means fixing some coordinates to zero and others to one on a nonempty face, then dropping them. Neither d nor e increases, and gaps never decrease. Rows of maximum zero force coordinates on any feasible point and can be dealt with by fixing them.

Fix D ≥ 1 integral bounding **both** d and e for every row of both nodes. Put

    H = 4D−2,    p = 12H+1,    C = 32H+9,    R = 4C+3D+2.

Call a minor **narrow** if some two distinct retained rows have c_KL < m_K + m_L. Only |r−q| < 2D can be narrow. For instance if r ≥ q then c_KL−m_K−m_L ≥ r−q−d_K−d_L, and the other case is symmetric.

**Theorem 56.** In the [presentations of Theorem C](coning_REPORT.md#2-presentations) allow at most two exceptional compatible SBO nodes, on either side, with the bounds above. Require every narrow coordinate minor of either, including the node itself, with M < R to be a [Proposition 17](nodecube_REPORT.md#7-a-sufficient-condition-for-more-general-partner-nodes) partner. With all remaining nodes gammoid-covered, WUC holds, hence affine ICP in every degree and labelling. If on one exceptional node **all** narrow coordinate minors are Proposition 17 partners, all remaining nodes may be Proposition 17 partners too.

Thus fixed D leaves a condition only on sizes at most 2(R−1) in the first version. This is a sufficient test, with no assertion that all small minors pass. At D = 1 use the sharper [Theorem 45](bothband_REPORT.md). The point of the bound here is to allow several different row sizes and capacities, even d,e > 1 together.

**Induction.** Use the presentation and fibre argument of [Theorem C, Lemmas 1–3](coning_REPORT.md#2-presentations) and Proposition 17. To recall the details, lift the target to a vertex of its fibre. A saturated simplex there projects to one downstairs after restricting to positive support, by injectivity on the minimal face and integrality of box-fixed fibres. At level zero choose a gammoid cell containing the target and expand it to rank-one nodes and loops. This can only restrict the original polytope, and another fibre lift is allowed. At positive partner levels induct first on the multiset of levels, then on total exceptional size and then on common face dimension after expansion. A cell replacement strictly lowers the multiset. If one exceptional node is a Proposition 17 partner, apply Theorem 21 directly to the other. In particular this terminates the small narrow cases. A fixed exceptional coordinate permits a coordinate minor, keeping the fixed bit by a singleton node. At a tight exceptional row (1) makes all other rows automatic, giving two uniform nodes, so Theorem 21 again applies. These reductions preserve all required minor conditions. We may assume all exceptional coordinates and rows are interior. Vertex targets are immediate.

Work now with x,F,s,g,G as in §3 on the expanded ground set. Removing vertices v_i with weights α_i of sum t < 1 means using the residual

    (x − Σ α_i v_i)/(1−t).

A height f stays feasible exactly when Σ α_i f(v_i) ≤ δ_f. Originally tight equations stay tight. When tight residual equations give an integral left inverse on the removed columns, a saturated residual simplex extends to one containing x. Indeed apply these homogenized equations to recover the removed coefficients of any integral combination in the span, then subtract and use residual saturation. The same argument with zero proves independence. A new tight original inequality decreases face dimension. For an added cell inequality we use the lower partner level instead.

On a single ray a literal stops removal by t(v). Any earlier first event of height one suffices. For an earlier partner facet of larger height, Proposition 17 with the same trace twice gives a lower-level cell at the stopping point. Its added rows give lower bounds on the removed amount with coefficient zero or one, so enter at zero or at a tight unit bound. Thus if no single ray works, at **every** vertex v some exceptional row K is a possible cause, meaning

    f_K(v) ≥ 2,      δ_K < t(v) f_K(v).                          (3)

Here δ_K = f_K(x). On G call such a row a blocker (t(v) = s). Use the same blocker test with s on any allowed local trace. A row is critical if δ_K < s m_K. All blockers on G are critical. By (1), for distinct rows of one node,

    δ_K + δ_L ≥ s c_KL,      δ_K + δ_L ≥ s(f_K(z)+f_L(z))       (4)

for every rank-sized trace z, since each exceptional literal is at least s at x and 2s ≤ 1. Thus each allowed trace has at most one blocker per node. A forbidden trace violates exactly one row. Adjacent forbidden traces violate the same row, since each height changes by at most one and (1) holds on the rank slice.

## 5. When several rows matter

Call a node active in this section and below if it has a critical row and either has two critical rows or has another row satisfying (3) somewhere besides the unique critical row. For **each** critical K of an active node we claim

    δ_K/s ≥ c_KL − m_L ≥ M − d_K − e_K − D                      (5)

for some L ≠ K. If another row is critical use (4). Otherwise let L be noncritical and satisfy (3) at v. Write f = f_L(v) and t = δ_L/f, so s ≤ t < t(v) ≤ 1−s. Among the literals in (1), exactly u = f_K(v)+f−j are one at v. At x these have value at least t, and all others have value at least s. Subtracting tf gives

    δ_K ≥ j(1−t+s) + (t−s)f_K(v) + s(|I|+|O|−f) ≥ s(c_KL−m_L).

The second inequality in (5) follows from the formula for m_L by using q−e_L if r ≥ q and r−d_L otherwise. This extends [Lemma 47](widepaving_REPORT.md#3-at-most-one-critical-row).

In particular an active node is narrow by criticality, so M ≥ R after the induction reductions. Every row on it has δ_K ≥ s by (5) or by noncriticality and m_K ≥ 1. Every blocker of height h satisfies

    h > M−d_K−e_K−D ≥ M−3D ≥ 4C+2.                              (6)

A blocked trace differs from E−K in at most H bits. Indeed its selected points inside K number r−d_K−h < e_K+D and its absent points outside K number q−e_K−h < d_K+D. A forbidden trace violating K differs from K itself in at most d_K+e_K−2 bits. These are Hamming distances. Between two equal-size traces use **exchange distance**, half their Hamming distance.

If neither node is active and there is at most one critical row in total, averaging over G gives a vertex without blockers. If each has one critical row, the only possible causes (3) are those two rows, contradicting Lemma 55. Hence at least one node is active. The stronger partner version permits at most one active node.

## 6. Removal steps

A vertex in G without blockers works by §4. Suppose instead two vertices v,w in G have disjoint nonempty blocker sets, all on active nodes. On each node with a blocker assume the two traces are equal or adjacent. For K blocking v write P_K = s f_K(v)−δ_K, and similarly for w. Write P_v,P_w for the respective maxima. The step works if

    P_v + P_w ≤ s.                                               (7)

Indeed a blocker of v of height h has height h−1 at w since δ_K ≥ s and it does not block w. Its bound is hα+(h−1)β ≤ δ_K, and similarly in reverse. At total s the choice (s−P_v,P_v) works. Every row safe through weight s at both endpoints holds on the whole triangle. If two adjacent traces are blocked by different rows of the **same** node their deficits sum to at most s by (4) at the first trace and the unit change of the second height.

Here are details about other constraints for this use of [Lemma 42](bothband_REPORT.md#2-two-bases-blocked-on-both-nodes). Include nonnegativity, the total cap s and all blocker bounds in a polygon. Its sections at totals from zero to s are intervals with endpoints given by an axis or a blocker. If an earlier single-ray step works we are done. Otherwise each axis is feasible through its first blocker bound λ = δ_K/h. An inequality of heights a > b with b ≤ 1 cannot cut the polygon, since b/a ≤ 1/2 ≤ (h−1)/h and aα+bβ ≤ aλ on the side in question. Use the other axis in reverse. Heights (1,1) cap the total. This handles even an inactive node with a small height-one slack, since it has no blocker at either vertex. Literals hold throughout.

Include those total caps, obtaining maximum total d ≤ s. If feasible for all partners choose an endpoint at d, using the sum and, if necessary, one blocker, a determinant of absolute value one. Otherwise let c be the largest total through which the entire polygon is feasible. It is positive by minimality of F and finiteness. Some partner facet of both heights at least two is tight there, by taking a limit from infeasible points. Proposition 17 gives a cell there whose extra conditions reduce to α ≥ A, β ≥ B, α+β ≥ U with nonnegative lower bounds, allowing zero for absent bounds. If A+B ≥ U use (A,B), dominated by the feasible point. Otherwise decrease to total U and take an interval endpoint subject to A,B. Existence follows by decreasing the two coordinates without passing their lower bounds. The whole original section at U is feasible. The tight equations used are individual cell bounds, or a cell sum and an individual bound or blocker. With zero weights omitted they recover integrally, and the lower level applies. This proves (7).

**Two independent pairs.** Suppose both nodes are active and all other nodes have been expanded to rank-one nodes and loops. If on each node we have two adjacent allowed traces with different blockers, and all four combinations occur in G, use the preceding weights at total s independently on each node. On each one a blocker is tight at this choice, with heights differing by one. Couple the two choices by cutting [0,s] at the two first weights, using the first trace before its cut and the second afterwards. There are two or three positive pieces. Choose a realizing vertex for each. All constraints hold by the marginals, the rank equations and the literal bounds. Recover the total by g and each cut by its tight blocker after subtracting a multiple of the total. Successive differences give the weights integrally, even for coincident cuts. The residual is on g = 0. This is the only step where ordinary partner facets at positive levels have not been treated.

## 7. A cube at one active node

In a cube of p or more independent disjoint single exchanges on an active node, one finds either an allowed trace without a blocker on that node or two adjacent allowed traces with different blockers. We need only the local rank slice.

Suppose otherwise. Give each corner a tag consisting of its status (forbidden or blocked) and its row. Every edge between corners of the same status has identical tags. Every three-dimensional subcube has such an edge. Otherwise its allowed corners form one parity class. Contract the common part of these four bases and delete the unused elements. The four allowed transversals average to all halves in the intersection of this SBO minor and the partition matroid on the three pairs, but no complementary pair is allowed. This contradicts IDP for two SBO matroids, exactly as in [Theorem 21 §2](mixedgap_REPORT.md#2-reduction-to-a-colored-square).

In dimension l ≥ p, double counting over three-subcubes now gives a fraction at least 1/12 of edges with identical tags. Each tag has a fixed reference set from §5, at distance at most H bits from every corner with that tag. An edge carrying that tag at both ends has at least two errors in total on its two changed bits, measured against this set. Incident edges at a corner use disjoint bits. Thus at most H·2^l/2 edges share a tag, a fraction at most H/l < 1/12. This proves the claim.

## 8. Only A is active

Suppose no step applies. On B there is at most one critical row L. If present let b ≥ 2 be least integral with δ_L < bs. Choose v in G minimizing f_L, with value a < b by averaging. If absent take any v in G and ignore the cost f_L. In either case v has a blocker K on A of height h satisfying (6).

Take any distribution of mean x. For each vertex u in it use w = u if g(u) = 1 and otherwise transfer u to w in G by Lemma 53. Write l for the exchange distance on A from v to w. We show E[l] ≤ 3p.

Cut the changes between v and w at A only, keeping B as an SBO node. In detail take strong orderings on the opposite side and on the remaining nodes of this side, in their faces at x. These faces are sums of SBO minors. On the symmetric difference, joining matched elements produces paths with ends on A and cycles off A. Each path exchanges one selected and one absent point of A. All components can be switched independently while A is relaxed to its rank slice, since each switch takes whole matched pairs. No switch changes g. This is the one-node version of [Lemma 33](twopaving_REPORT.md#2-cutting-at-both-nodes). Any allowed trace on A restores a vertex of F, since no other condition there was relaxed.

Without L this gives l < p by §7 and §6. With L the cost is additive on the switches, including the cycles, and nonnegative throughout because B stays feasible. Let z be its minimum on this cube. The sum of absolute changes over all components equals a+f_L(w)−2z, since the two original corners are opposite. If l ≥ 2p, fix all but the p cheapest paths at their minimizing choices, including fixing all cycles. The maximum cost on the resulting p-cube is at most

    z + (p/l)(a+f_L(w)−2z) ≤ a + (p/l)(f_L(w)−a),

using z ≤ a. This must be at least b, since otherwise B never blocks and §7 gives a step. Thus in all cases

    l ≤ 2p + p(f_L(w)−a)/(b−a).

Lemma 53 gives E[f_L(w)] ≤ δ_L + 2(1−s) ≤ b since b ≥ 2. Hence E[l] ≤ 3p. On the other hand, using that same transfer at A,

    h(1−s) < h−δ_K ≤ E[l] + 2(1−s).

It follows that h < 6p+2, contradicting (6) since 6p ≤ 4C. This finishes the version with one stronger minor hypothesis.

## 9. Two active nodes

Take arbitrary v,w in G. Apply Lemma 33, relaxing both nodes. In its notation let P,Q be the numbers of pure A and B switches and k the number of halves of **each** kind. Each pure switch changes two distinct bits of its node. Each half changes one bit on each node. Bits on the same node are disjoint between components. All choices of pure switches and equally many halves of either kind give relaxed vertices with g = 1. This follows by the same path proof as in §8, now cutting at both nodes. When the nodes are opposite, an element belonging to both is itself a half. Distances on A and B are P+k and Q+k.

If P,Q ≥ p we have the product of two cubes from §7. Two unblocked choices give a single step, one unblocked choice and one pair give (7), and two pairs give the coupled step of §6. Hence P or Q is at most 12H. If v is unblocked on B then P ≤ 12H independently of Q, by fixing B.

**Bounding k.** Put t = 10H+5. Suppose k ≥ 2t. Switch t fixed halves of the first kind and any t of 2t specified halves of the second kind. View these choices as the vertices of the Johnson graph on t-subsets of 2t points, adjacent under one replacement. Each edge changes exactly two bits on each node. Each vertex receives up to two tags, one per node, recording the node, status and row from §7 when forbidden or blocked there. At least one tag occurs, since otherwise the vertex is good.

Partition the edges into cliques of size t+1 by fixing the common t−1 elements. On each clique all vertices can be covered by at most **five** tags.

1. For each node all forbidden traces on the clique have the same tag by adjacency. Remove the vertices forbidden anywhere, using at most two tags.
2. On each node at most one blocking row has a deficit greater than s/2 somewhere on the remaining clique, since for two different rows the deficits sum to at most s by §6. Remove vertices with such large deficits using at most two more tags.
3. The remaining nonempty blocker sets intersect pairwise, since otherwise (7) applies. They have a common tag. Indeed a singleton forces it, and two-element sets are edges between the two node classes. Two different intersecting edges share an endpoint, and an edge missing that endpoint cannot meet both in a bipartite graph.

Assign each vertex one of the covering tags it carries. By the sum of squares bound at least a fraction (t−4)/(5t) of clique edges share a tag. Thus this holds globally, even though the assignment can vary by clique.

Conversely, an edge sharing a tag costs at least two errors on the changed bits of its node, as in §7. Each vertex has at most 2H errors over its two tags, and any varying bit belongs to just t incident edges. With degree t², the fraction sharing a tag is at most 2H/t. This contradicts t−4 > 10H. Hence k ≤ 20H+9.

**Finish.** Every pair in G has distance at most C on A or B. If v is unblocked on B it has distance at most C on A to every w in G. Transfer a distribution of mean x into G as in §8. The A blocker at v satisfies h(1−s) < C+2(1−s), contradicting (6). The same holds with A,B exchanged. Thus every vertex in G is blocked on both nodes.

If the diameter on A is at most 2C, take any v and use A. Otherwise take v,w at distance greater than 2C on A, so their B distance is at most C. Each member of G is farther than C on A from at least one of them, hence within C on B of that one, thus within 2C on B of v. In either case the same averaging at v gives h < 4C+2, the final contradiction. This proves Theorem 56. ∎

## 10. Scope and controls

The cycle step alone uses matroid intersection and cannot distinguish the K₄ control. SBO enters in the independent switches and in §7. The K₄ graphic matroid against opposite pairs actually realizes the excluded parity pattern and fails the exact strong-ordering test. C10P has a primitive facet normal (1,1,−2,−1,−2) of full support and violates [Lemma H](alln_REPORT.md), so the matroid face argument does not apply. Both controls are checked in the replay.

The proof bounds the number of exchanges **at a compatible node**, even when a transfer changes many other coordinates. A general paired node need not admit two blocks at an edge midpoint. Theorem 54 also rules out insisting that the vertices carrying s be close in the sense of lying in a low-dimensional common face. A remaining direction is to use several simultaneous transfers with weights determined by independent tight equations, allowing a high-dimensional face between the chosen vertices. Neither the negative result nor the successful point certificates decide the general conjecture.
