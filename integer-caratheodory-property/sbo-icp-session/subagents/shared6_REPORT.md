# Bypassing two odd triangles with four shared elements

- **COMPUTER-ASSISTED, Theorem 1.** Partition $E=A\sqcup B\sqcup C$. Select $k$ elements, testing the selected part on $B\cup C$ for independence in $L$ and the omitted part on $A\cup C$ for independence in $K$. With $|C|\le4$, the incidence polytope has a weak unimodular cover (WUC), hence affine ICP in every degree, if both inputs exclude $M(K_4)$ as a minor. The same conclusion holds when both final common-base partners are strongly base orderable (SBO). There is no bound on private set sizes, rank or corank.
- **COMPUTER-ASSISTED, Corollary 6.** Under one global size constraint, arbitrarily many disjoint blocks with these two tests can have up to three shared elements each, with arbitrary local matroids.
- **PROVED by hand.** A fixed edge objective rules out two disjoint positive odd cycles for degree constraints alone on any number of symbols. The tight-row uncrossing and replacement argument applies in all sizes before restricting the list of possible rank rows.
- **EXACT.** Across four runs the [independently checked enumeration](../code/shared6/README.md) covers 171,983 starting bases of equations. On 3,159 nonunit bases all 3,889 compatible side assignments admit the sufficient repair test, 3,860 in one step and 29 in two.
- **OPEN.** Regular unimodular triangulability at four shared elements, arbitrary inputs at four, and the general [Gijswijt–Regts SBO question](https://arxiv.org/abs/1004.4552) remain unresolved here. The argument can adapt to each target. See the [original standalone manuscript](https://github.com/EliotCassidy/Maths/blob/6046fc1/integer-caratheodory-property/theory/shared6.tex), now [Sections 9–12 of the companion](../../theory/overlap.tex) and [earlier triangulation proof](overlap_REPORT.md).

## 1. Reduction and recovery

Write $n=|E|$ and assume feasibility. The final partners are the rank-$k$ truncation of $L\oplus\mathrm{Free}(A)$ and the dual of the rank-$(n-k)$ truncation of $K\oplus\mathrm{Free}(B)$. They have precisely the stated common bases. If both are SBO, cap $L,K$ at $k,n-k$ respectively. This leaves the tests unchanged and gives restrictions of the first partner and the dual of the second. Duality reverses strong exchanges and minor bases can be completed by a common set fixed by the strong ordering. Thus both restrictions are SBO. In $K_4$ take spanning trees $01,12,23$ and $02,03,13$. Both $01$ and $23$ can symmetrically exchange only with $03$, so this minor is excluded.

Pad $C$ to size four by always-omitted elements, loops in $L$ and coloops in $K$. Fix a target $x$ of mass $q>0$ with $x/q$ in the polytope. Write $i=|F\cap B|$, $j=|A\setminus F|$, $Z=F\cap C$, and let $t,s$ be the floors of the means of $i,j$. Both counts can be restricted to their floor and floor plus one. Before the final truncations cap the free part on $A$ and the $L$ part at $|A|-s,k-|A|+s+1$, respectively, and the free part on $B$ and the $K$ part at $|B|-t,n-k-|B|+t+1$. The target satisfies the new rank inequalities by the cap bounds and the old inequalities. Common-base intersection is integral. Indeed at a vertex the tight rank sets for each matroid are closed under union and intersection. Every tight set is a union of differences of a maximal tight chain, since a partial block would refine it by intersection with the upper chain member and union with its predecessor. Difference these chains and change signs on one side. Together with tight coordinate rows they have only unit or zero minors by expansion on singleton rows or columns and otherwise zero column sums. This proves integrality and the rounding claim.

Set $D=C\cup\{\alpha,\beta\}$. Encode the counts and $Z$ by

$$
J=Z\cup\{\alpha:j=s\}\cup\{\beta:i=t+1\},\qquad d=|J|=k-|A|+s-t+1.
$$

On all $d$-subsets take weights $m_J\ge0$ of total $q$ and degrees $b$ equal to $x$ on $C$, $(s+1-|A|)q+x(A)$ on $\alpha$ and $x(B)-tq$ on $\beta$. For $S\subseteq B$ impose

$$
\sum_J m_J A_S(J)\ge x(S),\qquad A_S(J)=\min(i,r_L(S\cup Z)-|Z|).
$$

On the second side make the same tests with $A,K,q\mathbf1-x,D\setminus J$ in place of $B,L,x,J$, interchanging the symbols and floors. The empty-set bound forces shared independence in every positive state. The whole-set bound forces the private ranks since the weighted upper limits $i$ sum to $x(B)$ and similarly for $j$. For any positive state private choices form bases of the direct sum of $(L/Z)|B$ truncated to $i$ and $(K/(C\setminus Z))|A$ truncated to $j$. Thus the system is exact. The sums of the scaled ranks describe the sum of scaled base polytopes by greedy maximization in a common order. The coefficients are submodular in $S$ even on forbidden states, since capping a nondecreasing submodular function preserves submodularity.

**Recovery.** A feasible weight vector determined by a unit determinant system of tight equations suffices. Tight rank inequalities hold with equality on every positive column since they hold termwise, and zero weights and degree equations also persist under signed combinations. Hence integral homogenized images on this support give integral masses by the same equations with the same floors. Choose a vertex of the fibre splitting the private target into the scaled state base polytopes. Tight chains within each layer and coordinate totals across layers give two families of disjoint rows after differencing. The preceding unit minor argument recovers all scaled layer contributions integrally, since their tight equalities also hold termwise. Finally take a saturated simplex in each matroid layer. This last assertion follows by induction on ground size, splitting on membership of one element, recovering the two masses by its coordinate and total, applying the fibre argument to the deletion and contraction layers and recursing. Empty ground is immediate. Thus all coefficients of a signed combination giving an integral image are integral. Rescaling any dependence proves independence. Normalizing gives WUC and scaling by an integer gives affine ICP.

## 2. Restricting the rank rows

Complement if needed. Sizes zero and one are immediate from the degrees, leaving $d=2,3$ and local sizes up to four on the opposite side. With $r=r_L(S)$, $Q_S=(L/S)|C$, $a=\mathbf1_{\alpha\in J}$, $z=|Z|$ and $h=t+d-r$, the coefficient is

$$
A_S(J)=r-z-a+\min(h,r_{Q_S}(Z)+a).
$$

We work modulo mass and degree forms. A pairing is a rank-two $Q_S$ consisting of two parallel pairs. Put $\delta_S=qr_L(S)-x(S)$. At most one distinct pairing on this side can have $\delta_S<b(C)/2$.

Indeed suppose $S,T$ give different pairings $ab|cd,ac|bd$ below this threshold, using letters for shared elements. Put $H=S\cap T$, $U=S\cup T$ and $\Delta=r_L(S)+r_L(T)-r_L(H)-r_L(U)$. Then

$$
b(C)>\delta_S+\delta_T=q\Delta+\delta_H+\delta_U,\qquad
\delta_U\ge b(C)-qr_{Q_U}(C).
$$

The latter is the rank bound on $U\cup C$. After contracting $U$ both pairings persist up to loops, so all four are loops or form one parallel class. Thus the rank is one and $\Delta=0$. Contract $H$ and retain bases $I,I'$ of the remaining parts of $S,T$ together with the four labels. Their union is independent by $\Delta=0$ and adjoining $a$ gives a basis. The fundamental circuit of $b$ uses only $I,a,b$ and contains some $u\in I$ since $a,b$ are independent modulo $I'$. Likewise the circuit of $c$ uses only $I',a,c$ and contains some $v\in I'$. Contract all of $I\cup I'$ except $u,v$. We have triangles $uab,vac$ by the fundamental circuits, since all labels survive modulo $U$. Modulo $u$ the original pairs persist and are distinct by independence of $a,c$ there, using triangle $vac$ and basis $uva$. Similarly modulo $v$. Each triple of labels contains a pair of the first matching, independent modulo $v$, spanning $u$ with the third label outside its line. Each triple with $u,v$ is independent. The four dependent triples are exactly the triangles of $K_4$ with opposite edges $u,v$. This contradiction extends [Theorem J5](fivelabel_REPORT.md).

A pairing with $\delta_S\ge b(C)/2$ has slack equal on the degree space to a nonnegative constant plus nonnegative coordinate terms. Its loss from $r$ is $\ell=z+a-\min(h,r_{Q_S}(Z)+a)$. For $h\ge3$ or $h=2,d=2$ this counts complete pairs, at most $z/2$. For $h\le1$ or $h=2,d=4$ the loss is affine, so the slack is constant and feasible. For $h=2,d=3$ write $b'=\mathbf1_{\beta\in J}$. The loss is $1-b'$ plus the indicator of $\beta$ present, $\alpha$ absent and $Z$ a complete pair. This indicator is bounded by both $b'$ and $1-a$. Averaging gives $\ell\le(3-a-b')/2=z/2$. This proves the claimed representation. The same proof works with complementary degrees on the other side.

## 3. Starting bases and the two triangles

Use the mass and degrees of symbols 1 through 5 as six independent fixed forms, numbering $C$ from 0 to 3 and $\alpha,\beta$ by 4 and 5. The missing degree follows from size. Retain one pairing per side as above, choosing arbitrarily if none is needed. By relabelling take the first pairing to have class 02 for $d=2$, 12 for $d=3$. The second is the same or has class 01 for $d=2$, 02 for $d=3$.

Minimize the objective with coefficients $1,\epsilon,\epsilon^2,\ldots$ in increasing binary mask order at sufficiently small positive $\epsilon$. For edges with degree constraints alone, **on any number of symbols**, this rules out two disjoint positive odd cycles. Take the earliest edge among the two cycles and let $j$ be its larger end. On the other cycle no two vertices below $j$ are adjacent, so by oddness two vertices above $j$ are adjacent. Subtract a common small amount from the earliest edge and this high edge and add it on crossed edges. Both new edges come later, improving the objective. Private rows can prevent this move.

By duality the objective modulo the fixed forms is a nonnegative combination of tight slack forms. On each side the private sets can be taken on a chain. Fix the total of rank multipliers on each side and maximize the sum of multipliers times squared set sizes. This maximum exists since the projected rank multiplier polytope is closed and bounded. For incomparable tight sets intersection and union are tight by submodularity. The difference of the old sum and new sum is a nonnegative combination of coordinates supported at zeros. Transfer the smaller multiplier to the intersection and union, adding the coordinate terms. The secondary objective strictly increases, a contradiction. Replace discarded pairing rows by tight coordinate terms. Eliminate dependences. The objective avoids each proper span in the quotient by polynomial genericity, so for $p=\binom6d$ we obtain exactly $p-6$ independent rays with positive multipliers.

All chains fit a finite list. Add private elements one at a time. If private rank is unchanged so is $Q_S$. Otherwise $h$ drops by one and the old rank minus the new rank on shared subsets is nondecreasing with values zero and one by closure. Allow every such transition including equal ranks. Begin with any of the 68 labelled matroids and record the minimum term at levels 9 down to 1, dropping affine forms and discarded pairings. Nonpositive levels are affine. At levels at least 5 the cap has no effect, and at most four strict total rank drops can occur there. Repetition and extension cover shorter chains. Keep inclusion-maximal lists. A side assignment is compatible if its rays on each side fit a list on that side.

## 4. Repair and finite proof

Let $B$ now denote the matrix of six fixed columns and the chosen tight forms in full coordinates. A nonfixed column $l$ can be released along $v=|\det B|(B^{-1})_{l,*}$. This increases its slack and preserves all other chosen equations. Go to the last feasible point, allowing zero movement. Boundedness gives a tight blocker $a$ with $v\cdot a<0$, and replacement has determinant magnitude $|v\cdot a|$.

A blocker can be taken among coordinates or retained rows extending the remaining chain on their own side. If any zero coordinate has negative derivative use it. Otherwise uncross a negative tight rank row against any incomparable remaining chain member on its side. Intersection and union are tight. The submodular difference is a nonnegative coordinate combination vanishing here and hence has nonnegative derivative. The chain member has zero derivative, so at least one new row has negative derivative. Earlier comparabilities with chain members persist under this operation. Iterate. A discarded pairing row cannot be tight with negative derivative by Section 2. This also handles degenerate vertices.

Accept a unit basis immediately. Otherwise try each release. Require every coordinate or compatible incoming rank ray with negative derivative to yield an accepted replacement with one less step, preserving the assignments of retained rays and recording the side of the new one. Accept if one release succeeds. By the blocker argument an actual feasible replacement is always among the possibilities when this test is used. Thus success in two steps suffices.

| Size | Pairings | Positive bases | Nonunit | Assignments at depth 1 | At depth 2 |
|---|---|---:|---:|---:|---:|
| 2 | same | 3,982 | 13 | 22 | 0 |
| 2 | different | 4,185 | 10 | 11 | 0 |
| 3 | same | 80,717 | 1,493 | 2,178 | 4 |
| 3 | different | 83,099 | 1,643 | 1,649 | 25 |

The [exact replay](../code/shared6/README.md) proves the table. For each fixed pair of lists the polyhedron of nonnegative representations of the quotient objective has a common coordinate-only starting vertex because coordinate rays span and sum to zero. All vertices are nondegenerate by genericity. To reach any desired basis minimize the sum of coefficients outside it. At a different vertex some nonbasic variable has negative reduced cost by comparison with the desired representation. Its improving step is bounded by nonnegativity of the objective being minimized, with a unique leaving variable by genericity. Strict descent and finiteness prove connectivity. Thus a list containing a common coordinate start and closed under all bounded pivots is complete for every pair of lists.

The verifier independently reconstructs the chain families from simplified matroids backwards, then checks the starting lists in full coordinates by exact determinant and inverse calculations, positivity and closure under 2,166,012 directed pivots. It verifies all assignments on nonunit bases by the stated recursion. Every starting basis therefore leads to a feasible unit system. Section 1 proves Theorem 1.

## 5. Many blocks and scope

Normalize the target. For each block $E_h$ take $u_h=\lfloor x(E_h)\rfloor$, add one shared element free in both tests, prescribe size $u_h+1$ and give the added element coordinate $u_h+1-x(E_h)$. Both independence systems hold by freeness, so the two truncated base polytopes contain the target and matroid intersection gives feasibility. The new shared element remains a coloop under every private contraction. Neither side has any pairing, so the only use of minor exclusion disappears. Apply the proof above locally. Removing the extra symbol leaves sizes $u_h,u_h+1$.

High-size probabilities sum to $k-\sum_hu_h$. Choose a saturated simplex for these marginals in the corresponding uniform base polytope. Couple its pattern distribution successively to each local distribution within the two size classes. Match remaining rows and columns by taking the smaller mass. Each step exhausts an endpoint, so each table has forest support. For a signed combination giving integral mass and aggregate, the high-size marginals and extra coordinates are integral by homogenizing with the mass. Saturation recovers all pattern weights and local weights. At each coupling leaf subtraction now recovers its entries integrally. This proves Corollary 6.

**Controls.** The [earlier replay](../code/line/README.md) checks the $M(K_4)$ versus opposite pairs failure of IDP and the C10P control. The first is outside SBO and has six shared elements in the direct common-base encoding. C10P is a general lattice polytope with IDP and failure of ICP. No general IDP-to-ICP step is used here. Both failures would contradict a representation meeting the proved hypotheses. The [six-symbol half triangles](../code/overlap/results.txt) remain genuine fractional vertices. No claim is made that every vertex works, or that repaired simplices fit a triangulation. For unrestricted $C=E$ the model includes arbitrary common bases, and the finite repair proof no longer applies.
