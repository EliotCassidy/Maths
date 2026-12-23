# Gijswijt–Regts Question 1: report of the proof agent

Status: **Question 1 is not resolved here.** This report contains:

* **Theorem A** (hand proof): the "local gammoid" reduction (line (c) of the brief) is **false**.
  For the SBO matroid AG(2,3), the target w = 1 at k = 3 lies in no 3B(N) with N a gammoid, or
  even an R-representable matroid, such that B(N) ⊆ B(AG(2,3)). A computer-verified companion
  result (exact real-algebraic decision with z3) shows the same for AG(2,3) minus a point, w = 3·1, k = 8.
* **Proposition B** (proof): a *block split* criterion that generalises the Gijswijt–Regts coordinate
  split. On the seven-element example of the repository it succeeds at the block {e,p,q}, where the
  coordinate split at e fails.
* **Theorem C** (proof): ICP in every degree for Cayley polytopes of matroid base polytopes. In
  particular, for **every** matroid M (SBO is not needed) and every S ⊆ E, the pair
  (M, U_{1,S} ⊕ U_{r-1,E∖S}) has ICP, and so does (M, U_{|S|-1,S} ⊕ U_{r-|S|+1,E∖S}).
  This is the one-block case of line (b) (M2 a partition-type matroid) in all ranks. It is elementary
  and may already be known; I did not find it in the sources cited in the repository.
* **Proposition D** (proof): a sufficient "forest support" condition for the *two-block* case
  (M SBO, M2 = U_{1,S1} ⊕ U_{1,S2} ⊕ U_{r-2,R}). Its natural conjecture (Conjecture D) is
  **refuted**. A 6-element example on the whirl W³, a gammoid pair with a unique decomposition, has a
  4-cycle of labels.
* A weaker **pair form** of the gammoid reduction (Conjecture G2) that survives every test I ran, and
  computational data on approach (a).

Conventions. For a matroid M, B(M) is its base polytope. P = B(M1) ∩ B(M2). "ICP" means the affine
integer Carathéodory property in every degree, as in the brief. "Vertex" means a vertex of a polytope.
For a point p of a polytope Q, the minimal face of Q containing p is the face with p in its
relative interior, and L(·) denotes the linear space parallel to a face. Standard fact used
repeatedly: if p = Σ μ_i v_i with all μ_i > 0 and v_i ∈ Q, then all v_i lie in the minimal face of p.

All scripts are in `/private/tmp/claude-501/s/818939804822/scratchpad/proof_agent`. The proofs
below rely on no computation, except where something is explicitly labelled as computer-verified.

---------------------------------------------------------------------------------------------------

## 1. The local gammoid reduction fails (Theorem A)

**Background (correct, and the reason (c) would suffice).** Suppose gammoids N1, N2 have
B(N_i) ⊆ B(M_i) and w ∈ kB(N1) ∩ kB(N2) = k(B(N1) ∩ B(N2)). Then ICP for two gammoids
(Gijswijt–Regts, Theorem 11) gives an affinely independent decomposition of w into common bases of
N1 and N2. These are common bases of M1 and M2. Since w ∈ kB(N_i) is a separate condition for each
i, (c) asks: *for every SBO M and every integral w ∈ kB(M), is there a gammoid N with
B(N) ⊆ B(M) and w ∈ kB(N)?* (Equivalently, B(M) is covered by the base polytopes of gammoids N with
B(N) ⊆ B(M). Call such an M *gammoid-coverable*.) The repository's `cover/transversal.py`
already refutes this when N is required to be transversal. The case of arbitrary gammoids was open.

Let E = F_3^2 and let AG = AG(2,3) be the rank-3 matroid on E whose non-bases are the 12 lines
{x,y,z} with x+y+z = 0 (x,y,z distinct). AG is SBO (`check_ag_sbo.py` verifies this by brute force
over all pairs of bases; the repository's `cover/README.md` also states it). E partitions
into three bases of AG (for example {(0,0),(1,0),(1,2)}, {(0,1),(0,2),(2,2)}, {(1,1),(2,0),(2,1)}),
so 1 ∈ 3B(AG).

**Theorem A.** Let N be a matroid on E with B(N) ⊆ B(AG) and 1 ∈ 3B(N). Then N is a simple rank-3
matroid in which every two points span a line containing at least three points. Consequently N is not
representable over R. In particular **N is not a gammoid**, since gammoids are representable over
every infinite field (Piff–Welsh, Lindström, Mason; gammoids are contractions of transversal matroids,
by Ingleton–Piff).

*Proof.* (i) N has rank 3 and all AG-lines are dependent. The bases of N are 3-sets, because they
are bases of AG. An AG-line L is a 3-set that is not a base of AG, hence not a base of N. Since
|L| = 3 = r(N), L is dependent in N.

(ii) Size bounds. For x ∈ B(N) and X ⊆ E, x(X) ≤ r_N(X). Applying this to x = 1/3 gives
|X| ≤ 3 r_N(X). So N has no loops, every rank-1 flat has at most 3 elements, and every rank-2 flat
has at most 6 elements.

(iii) **N has no parallel pair.** Suppose a ≠ b are parallel in N. Translations of F_3^2 preserve the
lines, so we may assume a = 0. Put d = b. The line through 0 and d is ℓ0 = {0, d, −d}. Let
V = E ∖ ℓ0, the union of the other two lines parallel to ℓ0. For y ∈ V, both {0, y, −y} and
{d, y, −y−d} are AG-lines (their elements are distinct and sum to 0). Join y to −y and to −y−d. Both
maps preserve V, and starting from y the walk alternating the two maps visits
y, −y, y−d, −y+d, y+d, −y−d and returns to y. These six elements are distinct, so the graph is a
single 6-cycle on V. Call y ∈ V *ordinary* if y ∉ cl_N(a). For ordinary y, put λ_y = cl_N{a,y},
a rank-2 flat. The set {a, y, −y} is dependent and r({a,y}) = 2, so −y ∈ λ_y. Likewise {b, y, −y−d}
is dependent, and cl{b,y} = cl{a,y} because b ∈ cl(a), so −y−d ∈ λ_y. So both cycle-neighbours of an
ordinary y lie in λ_y. If y' is an ordinary neighbour of y, then λ_{y'} = cl{a,y'} ⊆ λ_y, and both are
rank-2 flats, so λ_{y'} = λ_y. The flat cl_N(a) contains a and b and has at most 3 elements, so at
most one vertex of the 6-cycle is not ordinary. Removing at most one vertex from a 6-cycle leaves a
path, so all ordinary vertices share a single flat λ. A non-ordinary vertex lies in cl(a) ⊆ λ. Hence
λ ⊇ V ∪ {a, b}, so |λ| ≥ 8. This contradicts (ii).

(iv) N is simple by (ii) and (iii). For any two distinct points x, y, let z be the third point of
their AG-line. Then x, y, z are pairwise non-parallel and {x,y,z} is dependent, so z ∈ cl_N{x,y}.
Every line spanned by two points therefore contains at least three points.

(v) Suppose N were represented by vectors in R^3. By (iv) they give 9 distinct points of the real
projective plane, not all collinear because the rank is 3, such that every line through two of them
contains a third. This contradicts the Sylvester–Gallai theorem. (For the projective form, apply a
projective map that sends a line avoiding all the points to infinity.) ∎

**Corollary A1.** The SBO pair (M1, M2) = (AG(2,3), U_{3,9}), with k = 3 and w = 1 ∈ 3P, admits
no gammoid N1 with B(N1) ⊆ B(M1) and w ∈ 3B(N1). So the reduction (c) fails already when one side is
uniform. Any proof of Question 1 that passes through gammoid weak-map images of the individual
matroids must fail here. ICP itself holds trivially for this pair, since P = B(AG) is a single matroid
base polytope. Only the method is refuted. The class of gammoid-coverable matroids is closed under minors, duality and
direct sums: restrict a cover to the face x_e = 0 or x_e = 1, apply x ↦ 1 − x, or take products.
It contains all gammoids and excludes AG(2,3), so it is a proper minor-closed subclass of SBO.

*Remark.* Such an N exists over C: AG itself is the Hesse configuration. The obstruction is real
geometry, not combinatorics.

**Computer-verified companion (AG minus a point).** Let AG⁻ = AG \ (2,2) (8 elements, a minor of AG,
hence SBO), with k = 8 and w = 3·1. If N has B(N) ⊆ B(AG⁻) and 3/8·1 ∈ B(N), then N has rank 3, its
rank-1 flats have at most 2 elements and its rank-2 flats at most 5. `agp_gammoid.py` asks z3's
complete nonlinear real arithmetic procedure (nlsat) whether such an N is real-representable, with
every AG⁻-line dependent. It splits into the 48 cases given by which non-line triple is normalised to
the standard basis. **All 48 cases are unsat.** As a check of the encoding, the same constraints with
a realisable 8-point configuration (Böröczky's square plus four points at infinity) are sat
(`agp_sanity.py`). The parallel-pair argument (iii) above adapts to AG⁻: after deleting the missing
point, the cycle becomes a path on at least 5 vertices, giving a flat of size at least 7 > 5. So N is
again simple. I do not have a hand proof of the remaining real-realisability step for AG⁻.

## 2. A weaker reduction that survives: the pair form

The failure in Theorem A comes from asking each N_i to satisfy B(N_i) ⊆ B(M_i) separately. The
following is enough, and it is strictly weaker.

**(G2)** For every SBO pair and every integral w ∈ kP, there are gammoids N1, N2 such that every
common base of N1 and N2 is a common base of M1 and M2, and w ∈ k(B(N1) ∩ B(N2)).

By ICP for gammoid pairs, (G2) implies an ICP decomposition of w. For a fixed pair, (G2) for all w
is equivalent to covering P by finitely many polytopes B(N1) ∩ B(N2). Such a cover therefore gives
a finite certificate of ICP in all degrees for that pair. For k = 2 the SBO bijections σ1, σ2 give
partition matroids N_i with blocks {a, σ_i(a)}, so (G2) holds with N1, N2 partition matroids.

Computational status. Certificates are found with z3 (`grid.py`, `trgrid.py`) and checked independently
(`verify_certs.py`, `verify_tr.py`).

| Instance | Two partition matroids | Two transversal matroids |
|---|---|---|
| (AG, U_{3,9}), w = 1, k = 3. Here (c) fails by Theorem A | **found**: rows {0,3,4},{5,6,7},{1,2,8}, columns {0,3,6},{2,4,7},{1,5,8}. None of the 8 common transversals is an AG-line | – |
| (AG, σAG) for all 9 overlap classes found by random sampling, including σ = id, w = 1, k = 3 | found in all 9 | – |
| (AG⁻, U_{3,8}), w = 3·1, k = 8 | **none exists** (z3 unsat) | **found** and verified |
| (AG⁻, σAG⁻), 8 random relabellings, w = 3·1, k = 8 | – | found in all 8 |
| repository's 7-element pair (sparse paving, partition ac\|bd\|epq), w = (11,11,11,11,8,7,7), k = 22 | none exists. None exists with N2 = M2 either | **found**, including one with N2 = M2 itself: N1 = transversal(dep, ab, ceq) |

So partition matroids are not enough in general, but every tested instance has a transversal-pair
certificate. I have no proof of (G2). Note that (G2) is about pairs and cannot be refuted by an
argument on one matroid alone, as Theorem A is.

## 3. Block splits (Proposition B)

Let P ⊆ R^E be a 0/1 polytope and S ⊆ E. For U ⊆ S, let F_U = P ∩ {x_s = [s∈U] for s ∈ S}, a
face, and C_U = cone(F_U × {1}) ⊆ R^E × R. For integral w ∈ kP define the **S-split polytope**
$$\Phi_S(w)=\{(z_U)_{U\subseteq S}:\ z_U\in C_U,\ \textstyle\sum_U z_U=(w,k)\}.$$

**Proposition B.** Suppose Φ_S(w) has an integral vertex (z_U), with z_U = (y^U, m_U), such that
m_U < k for all U, and each face F_U with m_U > 0 has ICP in degree m_U. Then w has an affinely
independent decomposition into vertices of P with positive integer multiplicities summing to k.

*Proof.* y^U ∈ m_U F_U is integral. By ICP in F_U, y^U = Σ_j n_{U,j} x_{U,j} with distinct,
affinely independent vertices x_{U,j} of F_U and positive integer n_{U,j} summing to m_U. All x_{U,j}
lie in the minimal face A_U of F_U containing y^U/m_U. Let V_U be the linear span of A_U × {1}. This
is the span of the minimal face cone(A_U × 1) of C_U containing z_U.

*Claim: the spaces V_U with z_U ≠ 0 are linearly independent.* If g_U ∈ V_U, Σ g_U = 0 and not all
g_U = 0, then z_U ± εg_U ∈ C_U for small ε > 0, because z_U lies in the relative interior of
cone(A_U × 1). The sum is unchanged, so (z_U) is the midpoint of two distinct points of Φ_S(w),
contradicting that it is a vertex.

Now suppose Σ λ_{U,j}(x_{U,j}, 1) = 0. The group sums G_U = Σ_j λ_{U,j}(x_{U,j}, 1) lie in V_U and
add up to 0, so each G_U = 0 by the claim. Within a group the vectors (x_{U,j}, 1) are linearly
independent, so all λ = 0. The multiplicities n_{U,j} sum to Σ m_U = k. ∎

* S = {e} is exactly the Gijswijt–Regts split D_e. The multiplicities m_∅ = k − w_e and
  m_{e} = w_e are forced.
* If x(S) = 1 on P (for example, S a block of a partition matroid M2), only singletons occur, the
  m_s = w_s are forced, and Φ_S(w) ≅ {(y^s)_s : y^s ∈ w_s F_s, Σ_s y^s = w}.
* S = E is a tautology: Φ_E(w) has an integral vertex iff w has an ICP decomposition. Small S gives
  a genuine reduction.

**Example: the block split is strictly stronger than coordinate splits.** In the repository's
7-element pair (M1 sparse paving with non-bases eab, ecd, pad, qbc; M2 partition ac|bd|epq;
w = (11,11,11,11,8,7,7), k = 22), D_e has no integral vertex. The repository shows this, and
`test7split.py` confirms it by exhaustive enumeration of the integer points of D_e. The block split at
S = {e,p,q} has the integral vertex y^e = 4·ead + 4·ebc, y^p = 7·pcd, y^q = 7·qab (`test7multi.py`).
This can be checked by hand. F_e has exactly the two vertices ead and ebc, so A_e is that edge;
A_p = {pcd}; A_q = {qab}. The four vectors (ead,1), (ebc,1), (pcd,1), (qab,1) are linearly
independent (look at the rows p, q, a, b), so the V's are independent. The coordinate split at e
fails because it puts pcd and qab in one group: their midpoint's minimal face in F0 is large, and its
direction space meets that of the edge [ead, ebc]. The block split keeps them apart with the labels
p and q.

## 4. One block: Cayley polytopes of matroids (Theorem C)

**Theorem C.** Let M_s (s ∈ S) be matroids on a finite set E', all of rank r'. Let
$$\mathrm{Cay}=\operatorname{conv}\{(\chi_B,e_s): s\in S,\ B\in\mathcal B(M_s)\}\subseteq\mathbb R^{E'}\times\mathbb R^{S}.$$
Then Cay has IDP and ICP in every degree.

*Proof.* Let (w', ω) ∈ k·Cay be integral, so ω ≥ 0 and Σ_s ω_s = k. Let S' = {s : ω_s > 0}. Define
$$\Phi=\{(y^s)_{s\in S'}:\ y^s\in\omega_s B(M_s),\ \textstyle\sum_s y^s=w'\}.$$
*Nonempty:* (w',ω)/k = Σ_s (ω_s/k)(p_s, e_s) with p_s ∈ B(M_s), so y^s = ω_s p_s ∈ Φ.
*Integral:* on the ground set G = E' × S', let f1(Z) = Σ_s ω_s r_{M_s}(Z_s), where
Z_s = {e : (e,s) ∈ Z}. Let f2(Z) = Σ_{e∈E'} w'_e·[Z ∩ ({e}×S') ≠ ∅]. Both are integral, monotone
and submodular with f(∅) = 0, and f1(G) = k r' = w'(E') = f2(G). Their base polytopes are
∏_s ω_s B(M_s) and {z ≥ 0 : Σ_s z_{e,s} = w'_e for all e}. So Φ = B(f1) ∩ B(f2). This is a face of
P(f1) ∩ P(f2), which is integral by Edmonds' polymatroid intersection theorem. So Φ has an integral
vertex (y^s). By ICP for matroid base polytopes (Gijswijt–Regts, polymatroid theorem), each
y^s = Σ_j n_{s,j} χ_{B_{s,j}}, with affinely independent bases in the minimal face A_s of B(M_s)
containing y^s/ω_s and with Σ_j n_{s,j} = ω_s.

*Independence.* Suppose Σ λ_{s,j}(χ_{B_{s,j}}, e_s) = 0 and Σ λ = 0. The coordinate s gives
Λ_s := Σ_j λ_{s,j} = 0. Hence Σ_j λ_{s,j} χ_{B_{s,j}} ∈ L(A_s), and these vectors sum to 0 over s.
Since (y^s) is a vertex of Φ, the spaces L(A_s) are independent. Indeed, otherwise y^s ± εg^s with
Σ g^s = 0 stays in Φ. So each group sum vanishes, and affine independence within a group gives
λ = 0. IDP is the existence part of the same argument. ∎

**Corollary C1.** For every matroid M on E of rank r and every S ⊆ E, the polytope
B(M) ∩ {x(S) = 1} has ICP and IDP. In other words, (M, U_{1,S} ⊕ U_{r−1,E∖S}) has ICP for every M.
Strong base orderability is not needed.

*Proof.* By Edmonds the polytope is the hull of the bases B with |B ∩ S| = 1. Those with
B ∩ S = {s} are {s} ∪ B' with B' a base of M_s = M/s \ (S−s) on E' = E ∖ S. Only s with
r(M_s) = r − 1 occur. The coordinate map x ↦ (x|_{E'}, x|_S) identifies the polytope with Cay. ∎

**Corollary C2.** By x ↦ 1 − x, which sends B(M) to B(M*) and a decomposition of (k, w) to one of
(k, k·1 − w), the same holds for B(M) ∩ {x(S) = |S| − 1}, i.e. for (M, U_{|S|−1,S} ⊕ U_{r−|S|+1,E∖S}).

These are partition-type gammoids M2 with one capacity-one block and a free remainder, for arbitrary
M1 and arbitrary rank. Two blocks already fail without SBO: for M(K4) with two opposite pairs as
blocks and rank r − 2 = 1 on the third pair, the common bases are the four stars and IDP fails at
w = 1, k = 2. So the next step must use SBO.

## 5. Two blocks: a reduction and a conjecture

Let M be a matroid on E = S1 ⊔ S2 ⊔ R of rank r ≥ 2, and let P = B(M) ∩ {x(S1) = 1, x(S2) = 1}. For
s ∈ S1 and t ∈ S2 with {s,t} independent, put M_{st} = M/{s,t} \ (S ∖ {s,t}) on R, where
S = S1 ∪ S2. For integral w ∈ kP, let T(w) be the transportation polytope of nonnegative S1 × S2
matrices m with row sums w|_{S1} and column sums w|_{S2}, with m_{st} = 0 whenever {s,t} is
dependent.

**Proposition D.** If some integral m ∈ T(w) has **forest support** (as a bipartite graph on S1 ⊔ S2)
and satisfies w|_R ∈ Σ_{s,t} m_{st} B(M_{st}), then w has an ICP decomposition in P.

*Proof.* The fibre {(y^{st}) : y^{st} ∈ m_{st} B(M_{st}), Σ y^{st} = w|_R} is nonempty by hypothesis.
It is integral by the polymatroid intersection argument of Theorem C, with groups indexed by the
pairs (s,t) where m_{st} > 0. Take an integral vertex and decompose each y^{st} by ICP in B(M_{st}).
Each basis of group (s,t) is lifted by adding s and t. In an affine dependence, the S-coordinates give
Σ_{st} Λ_{st}(e_s + e_t) = 0. The incidence vectors of the edges of a forest are linearly independent,
so Λ = 0. The rest is as in Theorem C. ∎

Davies–McDiarmid (IDP) always gives some integral m with w|_R ∈ Σ m_{st}B(M_{st}) when M is SBO. The
question is whether the support can be made a forest.

**Conjecture D (forest version) is FALSE, even for a pair of gammoids.** I had conjectured that for
SBO M the hypothesis of Proposition D always holds. The exact search `d2search.py` (2 × 2 blocks: T(w)
is a segment, and the hypothesis says Ω contains an endpoint) found about 200 failures in 20 minutes,
for AG(2,3) and for SBO rank-3 paving matroids. The smallest is checked by exhaustive enumeration in
`d2check.py`:

> AG(2,3) with points indexed n = 3i + j ↔ (i,j). S1 = {1,5}, S2 = {3,7}, R = the rest, and
> w = (w0,…,w8) = (3,2,0,2,1,2,0,2,0), k = 4. The **unique** decomposition of w into common bases is
> {0,1,3} + {0,1,7} + {0,3,5} + {4,5,7}. Its labels (1,3), (1,7), (5,3), (5,7) form a 4-cycle.

On supp(w) = {0,1,3,4,5,7} the matroid is the rank-3 whirl W³, with lines {3,4,5}, {1,4,7}, {0,5,7}.
M2 restricted there is the partition matroid {1,5} | {3,7} | {0,4}. Both are transversal, so the
forest condition can fail even where ICP is known through total unimodularity. The four bases are
affinely independent: 4 is the only one containing coordinate 4, 7 only in the second of the
other three, 5 only in the third. So Φ_S(w) of Proposition B still has an integral vertex. Only the
forest-support shortcut fails, not the block-split criterion. For M(K4) with opposite pairs, the
forest condition failed in 39 of 108 random targets (`biblock.py`). That instance is not even IDP.
Random tests with |S_i| ≥ 2, which mostly had larger blocks and easier targets (`biblock.py`,
`biblock2.py`, 263 SBO targets), all satisfied the forest condition. This shows that random targets
are misleading.

What remains plausible is the exact statement: *for SBO M, the bi-block split polytope Φ_{S1∪S2}(w)
has an integral vertex.* `bisplit_exact.py` tests Proposition B's criterion by enumerating every
decomposition, grouping by label and testing independence of the V_U. It found an integral vertex in
**all 38** forest-failures with k ≤ 9 from `d2search.py` (AG(2,3) and SBO rank-3 paving matroids on
8–9 elements). This is evidence only.

The p-block version (labels are transversals of S1, …, Sp, and affinely independent support is
required) interpolates between Theorem C (p = 1) and Question 1 for a partition matroid M2 (p = r,
where it is equivalent to ICP).

## 6. Approach (a): computational findings on coordinate splits

`split.py`, `search_split.py` and `search_split2.py` decide exactly whether D_e has an integral vertex.
They enumerate all integer points of D_e and test whether the tight constraints at both ends have
full rank. Tested: random SBO pairs (sparse paving, rank-3 paving and partition matroids, on 7–8
elements of rank 3–4), and targets w that are sums of 4–9 random common bases with minimal face of
dimension 3–7.
* 13,199 targets (first run, three seeds): **no target where every coordinate split fails.**
* 11,718 targets and 76,848 individual (target, coordinate) tests (second run, three seeds): **every
  coordinate split succeeded**. This includes 28,677 coordinates with min(w_e, k − w_e) = 2 and 28,381
  with min(w_e, k − w_e) ∈ {3, 4}.

So failures of coordinate splits, like the one at e in the 7-element example, are rare and need
special structure. Random targets are no evidence for approach (a) on hard instances. Adversarial
search: see §7.

## 7. Adversarial searches (results)

* **Coordinate splits, adversarial** (`hard/hard.cpp`, `hard/hard9.cpp`, C++). M1 is a random SBO
  sparse paving matroid and M2 a random partition matroid of the same rank. The local search moves
  over decompositions of w, with degree 6–24, and minimises the number of coordinates e for which D_e
  has an integral vertex. Only targets whose minimal face has dimension ≥ 4 are scored. A coordinate
  whose enumeration exceeded the leaf budget (2·10^5) is counted as *good*, so this is a conservative
  search for all-fail instances. Runs: 4 × 1200 s on 7–8 elements (about 314,000 pairs) and
  4 × 900 s on 9 elements of rank 3–4 (about 96,000 pairs, 14.3 million scored targets). **No target
  was found at which every coordinate split fails.**
* **Two-block forest property**: refuted (§5), with about 200 failures in `d2_1.txt` and `d2_2.txt`.
* **Exact bi-block split** (Proposition B with S = S1 ∪ S2) on the 38 forest-failures with k ≤ 9:
  an integral vertex exists in all 38.
* **Pair form (G2)**: transversal-pair certificates exist in every tested instance (§2).

## 8. What failed, and what remains

* (c), the local gammoid reduction for individual matroids: **refuted** (Theorem A).
* (G2), the pair form: open. Every tested instance has a transversal-pair certificate, but partition
  pairs are not enough (AG⁻ with U_{3,8}; the 7-element pair).
* (a), coordinate splits: no counterexample found among random instances. Block splits are strictly
  stronger (§3). Proposition B is the natural general tool, but I could not prove that some block
  always has an integral vertex.
* (b), a partition matroid M2: one block is proved for every M1 (Theorem C). The forest shortcut for
  two blocks is refuted (§5). The full partition case remains open. The exact block-split criterion
  (Proposition B) is the remaining tool.
