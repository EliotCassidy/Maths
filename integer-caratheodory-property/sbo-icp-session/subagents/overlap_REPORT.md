# Completing several prescribed elements and triangulating common bases

**PROVED, research draft.** [Self-contained companion manuscript](../../theory/overlap.tex) • [Internal referee audit of the earlier paper](completion_referee.md) • [Exact checks](../code/overlap/README.md). Numbers are local to the companion.

- **Theorem 4.** A pairwise hyperplane test characterizes universal completion of prescribed independent sets, of arbitrary size, even in different matroids. Every failure has an integral two-layer obstruction of mass two. This characterizes preservation of a fixed distribution, a stronger requirement than existence of a suitable distribution.
- **Theorem 1.** On $E=A\sqcup B\sqcup C$ impose a size $k$, independence of the selected elements on $B\cup C$ in any $L$, and independence of the omitted elements on $A\cup C$ in any $K$. When $|C|\le3$ the nonempty common-base polytope admits a regular unimodular triangulation in the full relative lattice. This gives WUC and affine ICP. Both final partners can simultaneously be arbitrarily highly connected, non-gammoid and SBO, with an indecomposable common polytope.
- **Theorem 7.** Allow arbitrarily many blocks with independent tests on each, up to two shared elements per block and only one global size constraint. The same triangulation conclusion holds. Total overlap is unbounded.
- **EXACT.** The hyperplane test agrees with all 243,049 ordered pairs of four-element layers. Direct lower hull checks give 1,066 unit lower simplices over 402 configurations. At four shared elements a fractional vertex of the intermediate system occurs even with free inputs and an integral solution at the same target.
- **OPEN.** Unrestricted SBO pairs. The overlap is measured before the outer truncations and duality. The theorem does not impose a rank or corank bound on the final pair, and does impose structure on its two presentations. No priority claim or external review.

## 1. What the completion test decides

A layer $j$ has a matroid $M_j$ on $E$ and a prescribed independent set $T_j$. A witness distribution from the [branching paper](growth_REPORT.md) gives one such layer for each label and witness, repeating the label's matroid. Write $r_j$ for the rank, $m_j$ for mass, $f=\sum m_j\chi^{T_j}$ and $B(M)$ for a base polytope. The evident conditions are

$$
w\in\sum_j m_j B(M_j),\qquad f\le w.
$$

Completion requires the designated elements in every base used for their layer. For given data the further necessary and sufficient inequalities are

$$
(w-f)(S)\le\sum_j m_j(r_j(S\cup T_j)-|T_j|)\qquad(S\subseteq E).
$$

Indeed these are the rank bounds for the sum of residual contractions, restoring contracted elements as loops. Whole-set equality follows from the totals. Greedy bases attain the summed prefix bounds for every objective in sorted order, proving sufficiency via the support function. Integral inputs give integral completions by the layer argument below.

**Universal criterion.** The evident conditions alone suffice for all nonnegative masses and totals exactly when for each ordered pair $i,j$ and each hyperplane $D$ of $M_j$ containing $T_j$ one has

$$
r_i(D\cup T_i)-r_i(D)=|T_i\setminus D|.
$$

For one common matroid this means every cocircuit missed by one prescription meets every prescription at most once.

**Proof.** Set $X=\bigcap_j\operatorname{cl}_j(S\cup T_j)$. For any $e\in T_i\setminus X$ some constituent flat misses $e$. Enlarge that flat to a hyperplane missing $e$ by extending its basis together with $e$ and closing after removing $e$. The condition implies $e$ is outside the $M_i$-closure of that hyperplane together with $T_i-e$. Thus $T_i\setminus X$ is independent modulo $X$ in $M_i$. Since $S\subseteq X\subseteq\operatorname{cl}_i(S\cup T_i)$, we get

$$
r_i(S\cup T_i)-|T_i|=r_i(X)-|X\cap T_i|.
$$

Apply the evident rank bounds at $X$ and use $(w-f)(S)\le(w-f)(X)$.

Conversely, if the test fails then $i\ne j$. Choose $e\in T_i\setminus D$ redundant in $D\cup T_i$ in layer $i$. Extend $T_i$ inside $D\cup T_i$ first, then to a basis $I$, maximizing its intersection with $D$. Some $a\in D$ replaces $e$ in $I$, since after removing $e$ the rest of $D\cup T_i$ still has full rank there. In layer $j$ extend $T_j$ to a basis of $D$ and add $e$ to obtain $J$. Then $w=\chi^{I-e+a}+\chi^J$ dominates $\chi^{T_i}+\chi^{T_j}$ but uses one more unit on $D$ than both prescribed maxima combined. This is the promised mass-two obstruction.

**Transfer.** When every basis of $H$ is independent in $M$, take those bases as prescriptions. It suffices that $r_H(E\setminus D)\le1$ at every hyperplane of $M$ spanning $H$. This permits, for example, choosing all but one of arbitrarily many independent marked elements inside a connected $M$. Select a distribution of $H$-bases under capacities $w$ by the layer lemma, then select residual bases. The criterion guarantees feasibility throughout. A designated witness is a decoration. At each visible column retain the best decoration for the combined objective list, since every inferior decoration can be replaced. This yields a regular unimodular triangulation of $M$-bases spanning $H$. In general the test can fail in $U_{3,5}$ with prescriptions $12,34$ and $w=(2,2,1,1,0)$. Switching to $13,24$ permits bases $123,124$. The next proof selects compatible choices.

## 2. Selection and integrality facts

For a fixed list of weighted matroid base layers with prescribed masses, lexicographically maximize the individual layer totals with aggregate incidence fixed or bounded above. These totals satisfy scaled rank inequalities and whole-set equalities. A vertex of this system is integral on integral data. Tight sets in each layer are closed under union and intersection by submodularity. A maximal chain from empty to full spans their rows, since a split chain difference would yield an intermediate tight set by intersection and union. Difference consecutive rows. They become disjoint per layer. With negated aggregate rows and zero-coordinate equations the matrix is totally unimodular. Expand along unit rows and columns of at most one entry, or use zero column sums. The same two-chain argument proves integrality of a two-matroid base intersection. To select a unique representation inside a layer, split on membership of one element, fixing the two masses by its incidence, use the layer totals argument on deletion and contraction, and recurse on smaller ground sets, omitting impossible branches. The empty set ends the induction.

For binary columns a fixed lexicographic list selecting a unique representation at every real feasible mass and total, integral for integral inputs, gives a regular unimodular triangulation. Homogenize. Take a representative optimum per attained support. Each is a vertex of a compact fiber. Weight the maximizing rows by successive powers of a sufficiently small positive number to beat every other vertex in these finitely many fibers. A competing direction elsewhere is nonnegative off that support and preserves the total, so a small multiple would work at its representative. Lift by the negative combined objective. Combinations on a lower face are optimal and its columns independent by uniqueness. An integral vector in their span becomes a vector in their cone on adding a sufficiently large integer multiple of their sum, so its coefficients are integral by the selection property. Slicing at mass one proves the assertion. This recovers independent integral representations in all degrees.

## 3. Adaptive selection with three shared elements

Write $n=|E|$, $\mathsf F$ for a free matroid and $\operatorname{Tr}$ for truncation. The final partners are

$$
M=\operatorname{Tr}_k(L\oplus\mathsf F_A),\qquad
P=(\operatorname{Tr}_{n-k}(K\oplus\mathsf F_B))^* .
$$

Their common bases are exactly the indicated feasible sets $F$. Nonemptiness ensures the required ranks. Equivalently, $F$ must contain a basis of $K^*$ on $A\cup C$, extended by loops on $B$. Witness size is unbounded.

For positive mass $q$ and aggregate $x$ put $i=|F\cap B|$, $j=|A\setminus F|$, $Z=F\cap C$. Write $t,s$ for the floors of the respective means of $i,j$. First minimize the sum of $i^2+j^2$ with multiplicities. Both counts can simultaneously be rounded to adjacent integers. For $j$ impose the caps $|A|-s$ on the free summand of $M$ and $k-|A|+s+1$ on $L$ before the outer truncation. For $i$ impose $|B|-t$ on the free summand of $P^*$ and $n-k-|B|+t+1$ on $K$. Ineffective caps leave a summand unchanged. The normalized target satisfies all these rank and total bounds. Integrality of the new base intersection gives simultaneous rounding. The square objective enforces it by $(i-t)(i-t-1)\ge0$ and its analogue for $j$.

Use symbols $\alpha,\beta$ and encode the triple by

$$
J=Z\cup\{\alpha:j=s\}\cup\{\beta:i=t+1\},\qquad
d=|J|=k-|A|+s-t+1.
$$

The other side uses the complementary state with the two symbols interchanged. Allow a state only if $Z$ is independent in $L$, $C\setminus Z$ independent in $K$, and the following truncations reach the specified ranks:

$$
L_J=\operatorname{Tr}_i((L/Z)|B),\qquad
K_J=\operatorname{Tr}_j((K/(C\setminus Z))|A).
$$

For each state the private choices are a base of each of these matroids, recording omitted elements on $A$. Nonnegative state masses must sum to $q$, with degrees $x_e$ on $C$, $x(B)-tq$ on $\beta$ and $(s+1-|A|)q+x(A)$ on $\alpha$. Further require the summed rank inequalities of the direct sums $L_J\oplus K_J$ at the private target $(x|_B,q\mathbf1_A-x|_A)$. These suffice by the summed rank description. This part holds in arbitrary overlap.

### Why the state vertices are integral

On at most five symbols, if the state or its complement has size at most one, the degrees determine the masses. Otherwise take the pairs, complementing if necessary. Each rank inequality reduces to a constant or one edge bound with unit coefficient, modulo degrees and mass.

Indeed for $S\subseteq B$ put $r=r_L(S)$, $Q=(L/S)|C$ and $g=t+d$. Then

$$
r_{L_J}(S)=\min(g,r+r_Q(Z)+\mathbf1_{\alpha\in J})-\mathbf1_{\alpha\in J}-|Z|.
$$

If $g\le r$ this is affine. Otherwise, modulo affine terms this is rank on $J$ in the truncation of $Q$ plus a free $\alpha$ to $g-r$, with $\beta$ a loop. The other side uses complementary states. This auxiliary matroid has at most one nonsingleton parallel class, since before truncation only the at most three elements of $C$ can be parallel, and only truncation to one creates new parallels. Its dual also has at most one. For an ineffective cap the two markers are a loop and a coloop in the dual. For actual rank drop $u>0$ the dual on $C+\alpha$ has rank $\min(|X|,r_{Q^*\oplus\{\text{loop }\alpha\}}(X)+u)$ by duality. Only $u=1$ allows parallel pairs, drawn from the old loops. The remaining marker is a coloop.

Use duality to evaluate triple rank via complementary pair rank. Pair rank counts nonloop endpoints minus the indicator of lying within the parallel class. For any set of symbols, the internal edge weight minus that of its complement equals the degree sum on the set minus $q$. One side has size at most two. This proves the claimed unit bound with integral right side.

At a vertex remove edges at bounds and subtract their integral contributions from the degrees and total. Remaining unsigned incidence columns are independent by two-sided perturbation. Strip leaves by integer subtraction. Each remaining component is a cycle by minimum degree two and column independence. Even cycles admit alternating perturbation. An odd cycle has integral or strictly half-integral weights throughout. Only one odd cycle fits, and its sum must be integral, excluding half-integral weights.

After the square objective maximize all triple masses in a fixed order on all triples, including all possible counts. Apply the layer lemma to the private bases. All matroids used depend only on the triple. The selected representation is unique and integral for integral inputs. This proves Theorem 1 by the lifting argument.

## 4. Arbitrarily many blocks with two shared elements each

Allow separate tests in each block with one global size equation. Add the count $l=|F\cap E_h|$ in each block $h$ to the square objective. Round all three counts simultaneously. To see local integrality, impose their floor and ceiling intervals on the private and shared coordinates in each block together with the box constraints and the rank bounds on the selected and omitted sides. Use the tight chains separately up to the union of each side's tight sets. After differencing, the first disjoint family lies in $B_h\cup C_h$ and can include a tight $A_h$ count, and the second similarly takes the $B_h$ count. If the total count is tight, subtract the first family's rows from the all-ones equation and append the remaining disjoint row to it. The two-family proof of Section 2 applies.

If $u_h$ is the floor of mean block size, the high-size probabilities sum to $k-\sum_hu_h$. Use the uniform base polytope of this rank to couple the high bits. Condition each local distribution on its size, yielding simultaneous global rounding. In each block add symbol $\eta$ exactly when $l=u_h$. State size is now $u_h-|A_h|+s-t+2$, using local floors. Its extra degree is $(u_h+1)q-x(E_h)$. The private rank calculation adds the indicator of $\eta$ beside that of $\alpha$, because $i+|Z|+\mathbf1_{\alpha\in J}+\mathbf1_{\eta\in J}=t+d$. The other side takes complementary markers. The auxiliary matroid now has two free elements before truncation, one loop and at most two other elements. The same parallel-class and dual argument works, still with at most five symbols.

Select each local distribution as before. To select joint sizes without depending on the floors, process blocks in order. With prefix masses known, maximize totals of every remaining actual block size in each prefix class in a fixed order. Subtracting the floors times prefix mass changes these objectives by constants. The residual high bits are uniform matroid bases of prescribed ranks in the prefix classes. The layer-total argument gives integrality. Each next count has only two adjacent possible values so its total fixes child masses. Continue to full patterns. With these fixed, join the actual local sets one block at a time by maximizing the coupling table entries in row order within each size. Every pair with that size is allowed so each next entry can take the smaller remaining margin. This is unique and integral for integral margins. All objectives are fixed linear rows on actual columns. The lifting argument proves Theorem 7.

## 5. Relation to the SBO conjecture

Direct sums join strong bijections, duality reverses the exchange of differences, and truncation follows by extending smaller independent sets to bases. Retain the matching pairs between the smaller sets and arbitrarily pair up remaining unmatched elements on both sides. For a new pair swap both original matching edges when making simultaneous exchanges in the larger bases. These edge groups are disjoint and the desired smaller exchanges are subsets of the exchanged bases. Thus the constructions preserve SBO. Free coextension uses these operations by duality.

For $u\ge5$ take $|A|=|B|=u+5$, $|C|=3$, $k=u+6$. For both tests freely coextend Vámos by $u$ elements. Their ranks are $u+4$ and their rank on a set $X$ with old part $Y$ is $\min(|X|,u+r_{\rm old}(Y))$ by duality. The outer caps exceed these ranks, so the first partner and the dual of the second have Vámos minors by restriction and contraction. Both partners are non-gammoids by [Bonin and Savitsky](https://arxiv.org/pdf/1507.05521#page=2) and closure under minors and duals. If neither side of a split spans the first partner, the sum of its ranks minus the total rank is at least $u+4+|A|-k=u+3$ by subadditivity. If a side spans, the other has rank at least its size capped at $u$. For the dual second partner the first bound becomes $u+2$. Both connectivities therefore exceed or equal $\min(u,|X|,|E\setminus X|)$. A set with $i=j=2$ and $|Z|=1$ and every single exchange meet both independence tests by size. The common polytope has dimension $n-1$ and no nontrivial affine product decomposition. A binary coordinate varying on two factors would have at least three values on a rectangle, so coordinates must separate. The total equation would then give separate constant sums.

**Update.** [The four-element proof](shared6_REPORT.md) bypasses this obstruction for SBO partners and also gives WUC for arbitrary inputs with three shared elements per block.

**Boundary.** With singleton $A,B$, four shared elements, free inputs, $k=2$, $q=3$ and all-ones target the state system is the fractional perfect matching system on six symbols. Two disjoint half triangles form a vertex of index two. A perfect matching is integral at the same target. This defeats the all-vertices argument only. A mechanism choosing compatible weights across larger interfaces is still needed. With $C=E$ the model includes every common-base pair, by taking $L=M_1$ and $K=M_2^*$.

The opposite-pair intersection with the graphic matroid of $K_4$ fails IDP at degree two and cannot have a presentation covered by either theorem. Its graphic partner is not SBO. The C10P control fails affine ICP and is also excluded. Neither theorem deduces triangulability from IDP alone.
