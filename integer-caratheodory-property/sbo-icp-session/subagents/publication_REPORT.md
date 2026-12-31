# Proof audit of the main branching preprint

[Paper](../../papers/branchings.pdf) · [LaTeX](../../theory/completion.tex) · [Reproduction](../../VERIFICATION.md) · [Earlier manuscript](https://github.com/EliotCassidy/Maths/blob/617a77b/integer-caratheodory-property/theory/completion.tex)

**Assessment.** I rederived the main implications, checked the scope of the statements and wrote a separate enumerator starting from the sparsity definition. I found no unresolved proof gap in the revised manuscript. This is an internal AI-assisted review. It gives neither independent human refereeing nor a guarantee of priority. The central claim to assess is regular unimodular triangulability across all demands. The support-bound route to rooted ICP in §1.2 provides context and is independent of the triangulation proof.

## PROVED — arguments checked

| Earlier number | Revised number | Point to verify |
|---|---|---|
| 1, 2 | A, B | Variable and prescribed indegrees, including repeated profiles |
| 3, 4 | 2.1, 2.2 | A single height vector and the layer decomposition |
| 5, 6 | 3.1, 3.2 | Preservation of every feasible witness distribution |
| 7 | 4.1 | One fixed order of forest objectives |
| 8 | 5.1 | Simultaneous capacity feasibility and integral optimal aggregates |
| New | 6.1 | Strongly polynomial selection at a given aggregate |
| 9 | 7.1 | Direct sums and spanning constraints of local rank at most one |

### Regularity and the lattice

A choice made independently in each fibre would leave regularity unproved. In Lemma 2.1 compactness follows from degree one. There are finitely many optimal supports. At one representative per support the lexicographic optimum strictly beats each competing vertex after a common sufficiently small perturbation. Any non-worsening alternative at another point with that support would give a kernel direction nonnegative off the support, hence a small feasible move at the representative. This contradiction proves global uniqueness for one cost vector.

On any lower face a dependence would perturb a strictly positive combination in both directions. To check the ambient lattice, translate an arbitrary integral vector in the span by a large integral multiple of the column sum. The translated vector lies in the cone and has integral coefficients by optimality. Subtract the translation. A best decoration can be fixed independently for each projected column only because the total column is unchanged. The dummy projection in §6 needs the extra fibre calculation.

In Lemma 2.2 the differences of a maximal tight chain span the tight rows, including for zero masses. The layer differences partition the variables. Aggregate equalities or tight capacities supply a second partial partition. After sign reversal, the determinant expansion with unit rows and zero column sums gives integral vertices. A split on an element has prescribed masses even for a loop or coloop. Recursing on the nonempty minors therefore implements fixed objectives.

### Completion and forests

For a single designated nonloop, rank loss on a subset is exactly membership of that element in the common closure. The other layers have unchanged rank on passing to that closure by the quotient assumption. Subtracting forced mass there bounds the nonnegative residual on the original subset, with equality on each entire block. Greedy prefix optima certify membership in the sum of residual base polytopes. This permits optimisation of the witness distribution before completion, even if a completed set contains several witnesses.

In Lemma 4.1, sending mass to an enlarged reached set never increases any cut slack. A tight cut meeting the current reached set still meets every descendant reached set. A positive no branch therefore precludes later use of that arc on the path, either through tightness or zero residual capacity. Once its head has been reached the arc is ineligible. This is a restriction on the designated forest. The completed branching may use the arc.

A minimal tight set crossing the reached set exists because the whole vertex set is tight. The demand difference forces positive internal capacity toward its unreached part. A blocking tight set would intersect it tightly, and strictness of the missing-root indicator forces that intersection to meet the reached set. It contains the head and omits the tail, contradicting minimality. Thus a positive untested arc exists. Earlier yes totals fix all current class masses and residual capacities. Competitors tying those totals must reserve cut capacity for all classes missing each cut. This proves the claimed upper bound on the next yes mass, attained by the execution. The tree and row order are fixed before the input masses are known.

Empty root sets and impossible local degrees force zero label mass by the full cut or full head bounds. Local loops have zero aggregate use. At other nonroots the required degree equals the full local rank, exactly the hypothesis needed for contraction in Lemma 3.1.

### Capacities, forgetting indegrees and common bases

The cover argument in §5 must keep multiplicities during uncrossing. An arc covered twice is still covered twice after union and intersection. A single copy of each maximal set covers the union, leaving a cover of the intersection. For one cover, nonnegative costs permit discarding every nested copy. On a disjoint minimum cover the entering arcs of each member survive in the complement of the covered arc set. Their head blocks are disjoint, which allows the capacity lower bounds to be summed. The total optimum saturates every head. Integrality is inherited from the intersection of two integral polymatroids on its maximum face. Any linear cost on total incidence admits an optimal vertex there, including costs of mixed sign. Theorem B lifts it. Costs depending on the label are outside the claim.

In §6 all dummy totals with the required sums and boxes give identical cut capacities on old vertex sets. At a head the two truncated bounds follow separately from the whole head total and the sum of the old rank bound and dummy boxes. Thus a greedy choice of dummy totals is safe before optimising decorated representations.

For Theorem 7.1 every point of the elongation base polytope dominates a convex combination of contained witness bases. On intersection with the direct sum, completion applies. In the example the 28 contracted elements extend to a basis by adding a basis of the rank-four witness matroid. After contraction every remaining basis must span in four positions. Deleting extra copies and loops recovers the Vámos minor. The two-designation example blocks a prescribed distribution, while another distribution attains the same aggregate.

## PROVED — computing a selected packing

The earlier second question in §8 asked for a polynomial algorithm without listing the decorated columns. Proposition 6.1 gives a stronger bound for a prescribed aggregate. Here is the argument independently of the size of the triangulation.

1. For variable indegrees, cap each bound at the number of incoming arcs plus one. A vertex at which this changes the bound is always deficient, so reachability and independence are unchanged. The dummy graph is now polynomial in size. Theorem B gives feasibility by submodular minimisation of rank slack and cut slack. To exclude the empty cut, force each possible vertex in turn. Internal arc weight is supermodular, giving the same test for variable indegrees. Fill the dummy boxes in order.
2. Each forest test minimises cut slack with head inside, tail outside and one other reached vertex inside, trying all possibilities for that vertex. A uniquely selected forest distribution is extreme under the label rows and upper arc bounds. Its support is at most the number of labels plus arcs, since any dependence preserving those rows would perturb the positive weights both ways. Every visited positive node has a positive terminal descendant, and no path tests an arc twice. Traverse in depth-first order, skipping zero masses.
3. For the resulting layers put one copy of each element in each layer. Let $C_e$ be the copies of $e$, $f$ the direct sum of scaled ranks, $y$ the required aggregate and $\ell$ the lower bounds already fixed. The residual totals are $z_e=y_e-\ell(C_e)$. In addition to $z\ge0$, feasibility requires

$$
h(T)=f(T)-\ell(T)-\sum_{e:C_e\subseteq T}z_e\ge0 .
$$

Indeed every completely included class contributes its whole residual total. Conversely these inequalities imply $f-\ell\ge0$. The monotone closure $g(A)=\min_{T\supseteq A}(f(T)-\ell(T))$ is a normalised submodular rank by union and intersection of minimisers. The residual polytope is $P(g)$ by nonnegativity. Its projection by copy sums has rank $S\mapsto g(\bigcup_{e\in S}C_e)$, since sorting the copy classes by any nonnegative price and using greedy increments attains every prefix bound. Downward closure suffices for arbitrary prices. The displayed inequalities imply every projected bound on $z$, so a lift exists. Total equality makes each layer full.

Increasing $\ell_a$ for $a\in C_e$ decreases $z_e$ and precisely the slacks containing $a$ but missing another copy of $e$, all at rate one. The largest increase is their minimum, including $z_e$. Each slack is a value of a submodular function since the containment indicators are supermodular. Minimise with $a$ present and each possible other copy absent. If there are no other copies only $z_e$ matters. Raise the bound to this maximum and continue. Earlier maxima remain forced. This implements the equality case of layer selection and every recursive split.

4. Within each layer the positive base support is at most one plus the ground set size by extremality at fixed mass and incidence. Every visited positive split lies on a path of at most the ground set size to such a base. Minor ranks are rank differences. Thus strongly polynomial submodular minimisation suffices throughout, with polynomially many arithmetic operations and rank calls independent of the magnitudes. Clearing denominators once keeps all selected entries integral and bounded by scaled mass. Intermediate slacks have polynomial encoding length. For cost optimisation under capacities, first optimise over the bounded aggregate system by separation, then optimise successive coordinates on the optimal face. Theorem 5.1 supplies an integral vertex for scaled inputs. This extra step has a polynomial bit bound.

## EXACT — reproducibility

The [independent checker](../code/publication/README.md) starts from raw incidence sets. It found 51 and 29 unimodular lower simplices in the two configurations in each order. All 314,928 capacity decisions matched direct enumeration. All 201 layer comparisons matched direct maximisation. The checker enumerates small instances and does not implement a general submodular minimisation oracle. The [six replay transcripts](../../VERIFICATION.md) matched the checked-in outputs. The main proofs are independent of these calculations.

## OPEN — mathematical and editorial limits

The general SBO question, cardinality-only profiles and coherent choices for several required elements per block remain open here. The numerical support comparison in §1.2 uses the [2016 article](https://doi.org/10.1007/s10107-015-0948-4) at [abstract level](https://www.researchgate.net/publication/282849888_Stronger_bounds_and_faster_algorithms_for_packing_in_generalized_kernel_systems). Verify the detailed conventions in the original before making any priority claim. See the [literature record](../../LITERATURE.md).

The layout follows the [box-perfect preprint](../../../box-perfect-graphs/recognition/recognition.pdf). The [JCTB author guide](https://www.sciencedirect.com/journal/journal-of-combinatorial-theory-series-b/publish/guide-for-authors) and [SIAM Journal on Discrete Mathematics instructions](https://epubs.siam.org/journal/sidma/instructions-for-authors) informed the standalone abstract, keywords, classification, source packaging and disclosures. The manuscript is a venue-neutral preprint. The author should check the proofs and references personally, verify the affiliation and email, and complete any required funding, interest, authorship and AI declarations under the chosen journal’s current rules. No author sign-off or submission is implied.
