# Second referee report

*Characterisation and recognition complexity of box-perfect graphs*\
Eliot Cassidy · [Revision 77352c1](https://github.com/EliotCassidy/Maths/blob/77352c103ffbb3c2329e6fafe3d949efe3716d65/box-perfect-graphs/paper/main.tex) · 39 pages

**Recommendation — revision before acceptance.** The graphical characterisation is convincing in the precise sense stated in the revised abstract. I find no blocking gap in Sections 8–10. In particular, both restricted recognition reductions work. My strongest reason for confidence is a second derivation of the characterisation below. It avoids the maximum-volume normal form and the entire classification of projections of pairs and triples. The main changes I would request are to clarify the dependence of the main result on earlier work, make a few inferences explicit, and correct the research agenda in Section 12. One of the listed problems has an elementary negative answer from the paper's own lemmas.

This is an AI-generated mathematical assessment in the style of a JCTB report. I had access to the earlier discussion and revisions. The independence here consists in rederiving the arguments and writing new tests from the definitions. It is not a blind review or a second human endorsement. I reviewed the specified source and PDF without changing either.

## 1. What the 1982 claim can bear

**Historical scope.** [Ding, Zang and Zhao, abstract and Section 1](https://arxiv.org/abs/1608.04572v2) and [Chervet and Grappe, pp. 368–369](https://www.lamsade.dauphine.fr/~rgrappe/papers/WBPGT.pdf) explicitly attribute the characterisation question to Cameron and Edmonds in 1982. The latter cite Cameron's Waterloo thesis, supervised by Edmonds. I could not verify the thesis's exact wording directly. [Lancini and Pisanu, Open Question 7.21](https://dial.uclouvain.be/pr/boreal/object/boreal%3A312886/datastream/PDF_01/view#page=36) likewise ask when a graph is box-perfect. The [LAMSADE proposal](https://www.lamsade.dauphine.fr/fileadmin/mediatheque/lamsade/documents/proposition_sujet_theses_2026/sujet_these_box-perfect_VO2026_Denis.pdf) distinguishes a graphical goal from prior polyhedral work. I found no basis for requiring a finite list, a prescribed operation, or an efficient recognition algorithm in the historical question.

**What is new in the statement.** Theorem 2 of the 2024 paper already uses cliques and stable sets. A face-defining pair there has real linear and affine independence conditions, a dimension count and an equimodularity test. The present criterion uses adjacency, nonadjacency, incidence parity, and an even list of stable transversals. It imposes no determinant test or real rank test, and it does not call a box-perfection oracle on subgraphs. On an individual graph an obstruction can be written and checked in polynomial space and time given the witness. The proper-subfamily quantifier is tested by binary rank, as in Theorem 10.1. The full result also supplies the minimal forbidden induced graphs by an intrinsic test on the free pairs.

**Verdict.** Retain the qualified sentence in the abstract. For maximum precision I suggest “We answer the characterisation question attributed to Cameron and Edmonds (1982) by giving a forbidden-configuration criterion using only cliques, stable sets and parity.” Give the introductory theorem a permanent label. Cite both Corollary 9.10 and Theorem 10.2 when quoting it. The claim does not establish priority over all possible formulations or unpublished work. The characterisation problem is distinct from the parity-graph conjecture settled by Ding, Zang and Zhao, from the ESP equivalence, and from Conjecture 9.1. Proposition 9.11 precludes a forbidden-induced-minor description with ordinary contractions.

## 2. A second derivation of the graphical theorem

This is a way of checking both mathematical substance and dependency. I use the published face criterion of [Chervet, Grappe and Robert, Theorem 2 and §6.2](https://www.lamsade.dauphine.fr/~rgrappe/papers/box-tdi.pdf), the perfect-graph description of the stable-set polytope, and the two elementary flags below. I retain the idea of comparing covers, but work directly with their direction spaces. No classification of all the maximal minors is assumed.

### 2.1 Two integer facts

On a full-support face $F$ of codimension $r$ in a perfect graph on $m$ vertices, let $L$ be its direction space. Follow an upward flag to the whole polytope. At each step select one lost maximal clique inequality, and a stable set of the new face missing that clique. Full support excludes losing a coordinate equation. Against the differences of a fixed stable vertex of $F$ and these new vertices, the selected clique rows $B$ give a triangular matrix with diagonal one. Thus $B$ has an integer right inverse and some column basis of odd determinant.

Following a flag from a vertex up to $F$ instead, evaluate a newly lost slack at each step. Each slack is zero or one at stable vertices, including coordinate slacks. With a constant column, these evaluations are triangular up to ordering with unit diagonal. Thus $m-r$ integral differences of stable vertices of $F$ are independent modulo two. They are in the binary kernel of $B$, hence span it by the first flag. These facts are exactly what is needed from Lemma 9.3.

### 2.2 One bad exchange suffices

Start in a non-box-perfect perfect graph. Take a vertex-minimal induced obstruction $H$ and a maximal bad face $F$ there. A zero coordinate would transport badness to a deletion, so the face has full support. All covers are good. Write $m=|V(H)|$. The binary rows force $r\ge3$ since rank at most two gives only unit nonzero minors. Also $m-r\ge3$ by complementing columns of stable-set differences at the base vertex in dimension at most two.

Start with an odd-determinant basis of $B$. By badness and connectivity of the column-basis exchange graph, there is a path to a different absolute determinant. Stop at the first change. Its preceding basis $E$ still has odd determinant. Write $f$ for the entering column index. The unique relation on $E\cup\{f\}$ has primitive integral coefficients $d$, extended by zero. Its support $D$ is a circuit, so $L\cap\mathbb R^D=\mathbb Rd$. The coefficient ratio on the exchanged columns is a ratio of unequal volumes, so $d$ is bad.

Let $L_i$ denote the direction spaces of the covers. Their images span the quotient by $L$. Indeed the tangent cone at a relative-interior point of $F$, modulo its lineality $L$, is a full-dimensional pointed polyhedral cone whose extreme rays correspond to the covers. Each $L_i$ has dimension $\dim L+1$ and is regular by goodness and complementary minors. Consequently
\[
  U_i=L_i\cap\mathbb R^D
  \quad\text{has dimension two.}
\]
It contains $d$ and has dimension at most two. If one-dimensional it would leave $d$ elementary in $L_i$, impossible. Thus $L_i=L+U_i$. It follows that $L+\mathbb R^D=\mathbb R^m$, so $|D|=r+1$ and $D=E\cup\{f\}$. Moreover the $U_i$ span $\mathbb R^D$, since their sum already contains $L\cap\mathbb R^D$.

Choose rows $d,h_i$ spanning $U_i$. Regularity passes to this coordinate restriction by zero extension of elementary vectors. Hence the nonzero two-column determinants agree in magnitude. In any column basis the columns lie, up to sign, on the two basis vectors and at most one diagonal. Both diagonals would give determinant magnitude two. On any occupied line the representatives agree up to sign. Any two indices are separated by some $U_i$, since otherwise $d_a e_b-d_b e_a$ annihilates their sum.

There are at least four indices but at most three magnitudes. Separate a pair of equal magnitude. Since another magnitude occurs, three lines are necessary. Their representatives satisfy a signed three-term relation, so their absolute first coordinates are $a,b,a+b$ for $0<a\le b$. Repetition gives $a=b$. In every plane the larger magnitude now occupies only one line, hence only one index $t$ by separation. Primitivity gives $|d_t|=2$ and $|d_j|=1$ elsewhere on $D$.

### 2.3 Extract the certificate without the normal form

The coefficient of $f$ in the primitive relation divides $|\det B[:,E]|$ by Cramer's rule, so it is odd. The unique doubled index $t$ therefore belongs to $E$. Set $C=D\setminus\{t\}$. On $D$ the binary rank is $r$ because $E$ was odd. Its unique nonzero binary dependence is $\chi_C$. In particular $B_t$ does not lie in the binary span of the columns on $C$. Choose a binary row functional $\lambda$ annihilating the latter columns and taking value one on $B_t$. With $a=\lambda^{\top}B$ computed over the integers using a zero-one lift, $ad=0$ gives
\[
       \sum_{j\in C} a_j
       \equiv \sum_{j\in C} a_j d_j
       =-a_t d_t\equiv 2\pmod4.
\]
The first congruence uses evenness of each $a_j$ on $C$. Every row of $B$ has an even trace on $C$ by the circuit relation, and none has empty trace since $B[:,C]$ is nonsingular over the reals. The second flag expresses $\chi_C$ as the symmetric difference of an even list of at most $m-r+1$ stable vertices, all hitting every row.

Keep the rows selected by $\lambda$. If a proper nonempty subfamily has even column degrees, so does its complement. Exactly one part has total two modulo four. Iterate on that part, delete unused marks, and intersect each stable set with the union of the surviving rows. This last operation preserves hits and trims the symmetric difference exactly as required. A one-row dependence is impossible, and two equal even traces give a total divisible by four. The $k-1$ independent rows in the even-weight space give $k\le |C_{\rm final}|$. The order bound follows from $r\le m-3$. The configuration survives unchanged in the original graph since its cliques need not be maximal.

### 2.4 The converse directly from the list

If the configuration occurs in a perfect graph, restrict to the union of the listed stable sets. It contains all marks. At the average of these sets every coordinate is positive. Each tight clique hits every set exactly once, so meets the marks evenly. Let $B$ be the first flag basis of the minimal face of the average. On a good face its nonzero maximal minors are all units by the integer right inverse. Choose independent marked columns spanning all marked columns and extend to a basis. The integer vector $B[:,C]\mathbf1/2$ has integer coordinates in that basis and zero coefficients on the supplementary columns. Thus
\[
                  B[:,C]z=B[:,C]\mathbf1/2
\]
has an integer solution, even if the marked columns are dependent. The equalities extend by real linearity to every tight clique, including the selected cliques restricted to the union. Sum those equations. The left side is even by the marked degrees and the right side odd by the count modulo four. This contradiction proves badness. The strong perfect graph theorem supplies the two remaining exclusions.

**Consequence for the editor.** The core characterisation can stand on this argument even if the longer proof of Theorem 9.4(ii)–(iii), the chordal results, the cycle classification, the enumeration, or either hardness reduction is removed. The dependence on regularity of covers and the common-magnitude argument is real. This is a separate derivation, not an independent external validation of those ingredients.


## 3. Section 8, projection and clean cycles

**8.1–8.6.** The alternating sum in Lemma 8.1 gives $-2$ at the starting mark and evaluates to $-1$ on every transversal. Clearing the identically zero coordinates preserves this evaluation. Vanishing at the remaining marks determines all coefficients up to scale, so the support is minimal. At line 776, say “proportional to signed maximal minors” rather than literal equality for arbitrary rescalings. The following regularity paragraph gives the correct formulation. The full-support perturbation is valid because each unselected maximal inequality has positive slack at a relative-interior point. The triangle-free-on-holes hypothesis in Theorem 8.2 is used twice. Chords outside triangles would shorten the odd cycle along the even arc. Any hole on the marks must then use only cycle edges, contradicting the presence of a chord. The chordal shortcut from 7.1 works on the marks even though the witnessing clique rows belong to the ambient graph.

The parity count in 8.4 forces a 2-regular graph on the columns. Parallel pairs give a singular component. In 8.5 independence allows any prescribed changes in the tight values. The relative-interior perturbation also retains positivity. In 8.6 enlarging to the clean-cycle face cannot lose badness by 8.1, so maximality gives equality. There is no assumption here that all bad faces are simplicial.

**8.7–8.8.** The cover correspondence uses the normal cone at a positive relative-interior point. The homogeneous cut at height one is essential to obtain the dimension shift from affine facets to linear spans. The cone is pointed because every generator has positive height. Every cover releases exactly one dimension. The intersection with the coordinate subspace on $D$ enlarges by exactly one, as shown independently in §2.2 above. This proves injectivity on the entire tight row space, stronger than separation of the listed rows. Facet regularity survives projection because kernel vectors extend by zeros, and any smaller support after extension would already give one before extension. This step does not assert invariance under arbitrary linear isomorphisms.

**8.9–8.12.** I checked both uses of the three-line calculation. For three occupied lines, the first components of representatives have a signed dependence. A triple using all three lines with zero first sum must follow it up to overall sign, since flipping any proper nonempty subset of those signs would force a zero component. Its full vector sum then vanishes. For a triple on two lines, opposite columns on one line are impossible, so the repeated columns coincide. An off-facet vertex therefore requires a repeated magnitude or a doubling. In the case $a,b,a+b$ the possibilities reduce to $a=b$ or $b=2a$.

The separation argument has the right quantifiers. Each pair of indices needs a separating facet, which may depend on the pair. Three distinct magnitudes leave no room to separate two coordinates of the same magnitude. With two magnitudes the larger one is unique. Projection away from it is injective on the hyperplane. A nonspanning odd cycle would lift inside a proper coordinate face and hence inside some facet. The alternating lift has exactly two nonzero entries of magnitudes one and two. It remains elementary in that facet because a singleton cannot annihilate the full-support direction. This excludes every nonspanning odd cycle, and then every chord. The proof never needs a coordinate face to be a facet. The lifted cycle rows are independent, so 8.5 applies. I accept Theorem 8.3.

## 4. Section 9, obstruction structure

**9.1–9.2.** I checked the complement tree after deleting $6,7,8$, the seven maximal cliques and the ordering $5,4,1,0,3,2,6$. Column $3$ is the only wrap. At even order the alternating row signs annihilate even circular intervals, and without the wrap they annihilate even ordinary intervals at any order. The six cases in the parity table leave the claimed five rows. Vanishing coordinates can be cleared using their own equations. Consequently no other bad face can escape the indicated simplex.

The six transversals, the four isolating coordinates and the separating coordinate $5$ agree with Figure 1. In the five cyclic orders the column supports are circular intervals. For the remaining facet, translation at $f$ leaves just $be,ce,cd,bd$ as nonsingleton supports. This verifies all its subfaces, since those omitting $f$ are separately covered. Distinct membership lists exclude the equality forced by the Split Lemma. The six extreme rays exclude a nonnegative block after normalising on five units. The signed change of basis and the good-face example explain why the qualifications in 9.1 cannot be discarded. The quotient merging $0,2$ contains a sun. This is a genuine counterexample only to the stated witness formulation.

**9.3–9.4.** Both flags and the primitive direction calculation pass, including the case of dependent tight cliques. For a maximum-volume basis, the coefficient of an entering column can be normalised to one in its fundamental relation. A nonuniform relation must then have the doubled coefficient on that entering column, by the volume bound. This explains the dense half-column. If every column were integral in these coordinates, all nonzero normalised volumes would be one. Exchanging a signed unit entry of a column with a second nonzero into the basis turns a fixed dense half-column into one with a half-entry and an integer entry, impossible. Original nonnegativity excludes negative units. A $k$-row sign determinant is divisible by $2^{k-1}$, so the bound on normalised volumes leaves only $1/2,1$. Cauchy–Binet and the right inverse fix the scale. The statement correctly distinguishes flag bases from other real bases.

**9.5–9.7.** The appended-one condition is precisely affine independence modulo two. In the sufficiency proof the marked submatrix could be singular. The instruction to extend an independent subset of its columns to a basis is indispensable and correct. The necessity proof uses a signed half-column on *all* tight rows by real linearity. This is why the cover-only variant is sound. For readability explicitly write $\mathcal R\subseteq\mathcal B$ in Corollary 9.7 and restate that it concerns perfect hosts, inherited from 9.6.

**9.8–9.9.** For the forward containment implication, the tests on $K-\{c\}$ force every mark into $U$. At the average all tight rows have even trace. Additional rows with zero trace do not affect the integral-solution contradiction. In the other direction, trimming to the union of the surviving rows really is necessary after removing unused marks. A proper subfamily with zero binary sum can be separated off because exactly one side retains total two modulo four. Any new mark in a maximal extension would make $K$ together with that mark an unavoidable odd clique. Maximal extension therefore preserves the tests. The last reduction to odd maximal cliques and a test at each mark works with the prescribed set $W$ fixed, including $W=V-\{v\}$.

The quantifiers in the free-pair rule agree with this proof. For each vertex, the odd clique forcing it can depend on that vertex and on the admissible pair. No common transversal is required across all tests. The four-free-pair example illustrates why the original generating pair alone is insufficient. I obtain the same two possible sun centres, $012$ and $123$, and the conditions $pq$ and $rs$. In the unequal-sides example, marking $1$ forces $5,6$ and excludes $4$. The traces then fail to close. On the other five marks the only edge triples with permitted sums are the two stated choices related by reversal. The transversals $012,234,56,137$ indeed force the outside vertices between them.

**9.10–9.11.** In the cobipartite determinant proof the extra column after subtraction supplies a positive unit in exactly the rows with no selected vertex from the first clique. Each row has at most one negative entry. The sparse-row induction works. This checks minimality of the odd antiholes as well as the general extension by perfection. The contraction graph has just three triangles, giving a second verification by Lemma 10.7. Contracting $xy$ produces an induced sun on all six remaining vertices. The ordinary induced-minor assertion follows even with perfect endpoints.

## 5. Section 10, complexity

**10.1.** Rank $k-1$ and even column parity make the full row sum the unique nonzero dependence. The column sum gives $m\ge k$. In the split realisation the private vertices are independent, so their rows are maximal even if a private vertex sees every mark. The transversal of all private vertices misses a possible additional core clique. The Eulerian multigraph description permits parallel edges and excludes loops, as required.

**10.2.** The difference space over the binary field must be justified by the flags, since a rational basis may lose rank on reduction. At full support this follows from §2.1 above. Off the support one restores the missing coordinate equations. This works even for a nonadmissible pair having at least one transversal. The first call finds this family or rejects. A multiplier $1+\|h\|_1$ dominates the entire possible variation of the secondary objective. In each iteration either a new independent direction or a new independent constant objective is gained. There are at most $n$ iterations. Replacing a participating row by half the binary-dependent sum is an integer operation on the resulting row and halves the same fixed nonzero minor. The Hadamard bound gives the claimed step count, with polynomial bit growth. Restricting to $x_v=0$ gives precisely the forced-set test. I accept the query counts. Clarify that the routine decides membership and forcedness. Extracting a list of stable sets from the final halved rows is a different task.

**10.3–10.4.** The weak-chordality argument passes, including the six-antihole case. When the paired outside rows are both tight and positive the core is tight and supported on their union. In the one-tight case the only negative two-entry core part duplicates an existing edge row up to sign. Deleting the sparse outside columns is therefore legitimate. At tight core size at least four, matched incident edges are impossible among the surviving full edges. This rules out claws and triangles, and any matched pair on a longer odd cycle would force the entire support into four vertices. For a minor involving the ones row, after sparse expansion a forest with $h-1$ edges on $h$ vertices and maximum degree two is a path. Its alternating cofactor sum has magnitude at most one. These arguments preserve a spanning row space, which is sufficient. The enumeration of one deletion per matched pair is exhaustive.

**10.5.** The two length-two connectors at a nested fork separate the local matching edges. The three clause routes have lengths $2+8+2$ and $2+(2+4+2)+2$. Every degree-three fork endpoint has an incident matched pair, excluding a compatible claw. No internal occurrence edge is reused. Every odd cycle must take the entire return path, and the remaining simple terminal path makes exactly one choice at each visited fork. The variable edge of an occurrence pair is used precisely on its false branch. Thus compatibility gives the required truth assignment in both directions. The induced sun supplies maximal ear rows in the host and a certificate surviving all additional host cliques by restriction. The prescribed incidence length is $2L$ and grows with the input. This proves no hardness claim for a fixed constant length.

**Editorial correction in the proof of 10.5.** Delete “or equivalently” between supplied representations and promised unlabelled hosts. A reduction supplying a representation also provides the underlying graph, and both hardness statements follow. Both upper bounds have direct certificates on the promised class. Neither argument establishes an algorithm to recover the representation. The new sentence immediately before the proof correctly makes the distinction.

**10.6–10.7.** Removing an unused vertex at a positive point preserves tight rank and the bad determinant ratio. The dimension bound gives three distinct outside vertices, each requiring a separate triangle. The marks induce a nonbipartite perfect graph, giving a fourth triangle. A common vertex would be a mark used in three selected rows. At equality the face has dimension three, so the four stable points of the lower flag suffice. No new triangle can appear when lifting the obstruction back into the host.

For the reduction, before adding the ears any induced subgraph containing $c$ either has adjacent neighbours of $c$ and is three-colourable with a triangle, or extends the bipartition. The core degrees respect the stated bound, including $s$ with neighbours $t,c,p$ and up to three occurrences. The edges incident with $q$ leave exactly the designated triangle $ctq$ through that vertex. The four listed transversals are stable. On the union of their supports the only extra edges outside the selected rows come from $st$ and $qZ'$. The first transversal misses $cst$ and the fourth misses all extra $qZ'$ edges. Cleanness holds in the original host.

For an induced restriction, a surviving simplicial vertex is still simplicial. Bipartition forces $c,t$ and one of $s,q$ as prescribed. Choosing $q$ would force three marks in the only maximal extension of $cq$. Choosing $s$ forces both $p,q$ to survive. Missing $cst$ therefore selects both $p,q$, excluding $Z$. Alternation can fail only at $abr$. The even prefix then reaches $a$ before $b$. Each vertex of $Y$ has at most one neighbour outside $Z$, so cannot enter this prefix. All clause junctions are consumed. Occurrence vertices now have at most one available suffix neighbour. This rules out paths switching between chains. The matching condition on conflicts is essential.

The second reverse proof is valid after deleting all zero coordinates. If $cst$ is tight, the two differences are $p-t,q-s$. Replacing $q$ by $s$ on other rows preserves bipartiteness after removal of the four sparse columns. Any surviving row through $r$ restricts to a subset of $ab$. A TU basis contradicts badness. The alternate argument therefore proves the reduction without the projection classification.

**10.8 and the SAT formulation.** Equal support size plus extraction in every induced obstruction proves minimality and completeness. In the SAT converse the selected trace multigraph can include repeated edges and isolated marks. Its odd edge count forces an odd simple cycle. Restriction to those rows preserves the hits and drops precisely the other marks from the symmetric difference. Padding by equal pairs is harmless. The bounded-maximum-degree question remains open here.


## 6. Earlier sections and the numerical record

**Sections 1–3.** Definition 1.1 makes the clique-row convention explicit. Lemma 2.1 passes both the pivot and deleted-column arguments. In the Helly lemma, minimality gives the $J-I$ submatrix once empty supports are excluded. The proper column restriction in Lemma 2.3 is TU, so every proper clique is contained in a row. This is stronger than needed for the stated clique bound and resolves an open item below. Lemma 3.1 now correctly sums repeated unit coordinates. Extra edges at private vertices can remove feasible points in the forward projection, which is why the reverse construction uses fresh simplicial vertices. In 3.2 the positive-size qualification in the parity argument is essential. The hypotheses added in 3.3 repair both the host issue and feasibility of the direct boxed-dilation example. The example uses integral bounds on the added coordinates and independent tight equations, so the vertex claim is justified.

**Sections 4–5.** The nonzero half-inverse entries force variation in every core coordinate. The extra origin in the selected-row argument comes from the particular maximum clique contained there. The pair rank in 4.2 is the oriented edge rank plus the common singleton coordinates. In 5.1 the partner assignment deletes a star forest and the outside-column projection certifies affine independence. For 5.3 it would help to state that the complement of the constructed host core is again a star and that Lemma 3.1 transports the affine span. The triangle exception in 5.4 and the four uncovered-row vectors pass. Pivoting the first family and subtracting the two heavy rows in the second give the asserted signed cycles. The two remarks on tightness and transposition agree with those constructions.

**Section 6.** The core distinction and repeated-unit convention correct the earlier ambiguity. The two five-vertex cores have seven and six edges, respectively, before adding the ears. For 6.1, the boundary neighbour of a surviving path vertex cannot be a surviving row vertex. After expansion on ear columns the residual interval rows are TU. I would say “surviving $u$” at line 513 because the construction can delete a row vertex. The split proof recovers the minors up to sign, and the lift and one extra independent row certify dimension. The two zigzag perfection proofs work. Theorem 6.4 uses only independent results downstream. Deletion of a nontriangle core vertex in $\Sigma_m$ breaks the long cycle. No surviving triangle has a second triangle on every edge. For $F_3(t)$ the row of a deleted ear is absorbed into a heavy clique. In 6.5 the three vectors on new coordinates and $\mathbf1$ have affine determinant magnitude two. The core contains a proper induced sun. This settles optimality versus minimality under Interpretation II with extra core edges.

**Section 7.** The induction quantifies over labelled families, so Lemma 7.3 is used only on the smaller tree. In Case B, if there were no cover avoiding $S_0$, the smaller covering property would imply $S(p)=S_0$. Either $p$ is prescribed, or the avoidance lemma gives a prescribed row contained in $S(p)$. Both contradict (N) before deletion. This supplies the singleton lifts in Cases B and C. The empty family with empty demand admits the empty cover. For 7.4 the private column comes from a leaf in the connecting subtree, and is outside the non-TU block by its weight. The resulting two determinant magnitudes prove the converse. The simplicial augmentation search is exhaustive for the stated reason about appending a unit. The subcase 7.1 could simply cite Lemma 8.4 internally for its matrix step.

**Section 11.** I recomputed the unrestricted distribution for the 111 supplied order-eight class representatives by exact affine ranks. It is $57,42,4,8$ at $r=0,5,6,7$, respectively. The proof of the total-weight congruence and the proper-subset signing test is sound. The distinction between arrays and equivalence classes is now explicit. The implementation is in `code/audit/` with logs in `audit/`. Name both directories. I did not repeat the generation of all arrays from scratch or independently establish the full set of isomorphism classes.

## 7. New observations on Section 12

### 7.1 Item 4 has a negative answer

**Proposition.** No binary mnTU matrix $A$ has $G(A)=\overline{C}_{2k+1}$ for $k\ge3$.

**Proof.** In any noncomplete $G(A)$ a maximal clique is a proper subset of the column set. Restrict $A$ to those columns. It is TU, and the nonzero columns pairwise intersect. Lemma 2.2 gives a row containing the clique. That whole row is itself a clique, so maximality forces equality. Every maximal clique therefore has even size by Lemma 2.1.

In a cycle a set of vertices with successive cyclic gaps of size two or three is independent and dominating, hence maximal independent. If $k$ is odd, use one gap of three and $k-1$ gaps of two. This gives odd size $k$. If $k$ is even then $k\ge4$. Use three gaps of three and $k-4$ gaps of two. Their sum is $2k+1$ and their number $k-1$ is odd. At $k=4$ the three gaps are all three. In either case the complement has an odd maximal clique, a contradiction.

**Consequence.** Combining this with Lemma 2.3, the only imperfect column-intersection graphs are the odd holes, with $A$ the corresponding cycle matrix. The five-antihole is already the five-hole. Thus for the binary problem the perfect-core affine test and the odd-cycle theorem suffice at every order. A perfect-sandwich solver is unnecessary for the value of the minimum. The account of which programs were actually used can remain historical.

### 7.2 Item 2 separates into two questions

**Maximum rows alone do not determine $r$.** Take the two order-six matrices with the following row strings, in the same column labelling.
$$
\begin{array}{c|c}
A_0&A_1\\\hline
111111&111111\\
001111&001111\\
010111&000011\\
101011&000101\\
000101&010010\\
001001&100100
\end{array}
$$
They have the identical unique maximum row. Their determinants are $2,-2$. I checked all 922 nonempty proper square minors per matrix, each of magnitude at most one (see `maxima.py`). The first has a full final column, the second has no full column. Theorem 5.2 gives $r=0,5$ respectively and $r^+=5$ for both. This finite counterexample leaves determination of $r^+$ alone open.

**Two-row bound with units.** Let $R\ne\varnothing$ be feasible. For two distinct rows $i,j$, use the supports of the *augmented* rows, adjoining their own private vertices when present. Put $c'$ equal to the number of components of the realised-pair graph on the two exclusive parts of these augmented supports. Then
$$
 |R|\ \ge\ |J_i\cup J_j|+|R\cap\{i,j\}|-1-c'.
$$
All old coordinates vary by Theorem 4.1 and all private coordinates vary by the affine projection in Lemma 3.1. Every common vertex therefore gives a singleton projection and every exclusive vertex occurs on a realised edge. Sign one part to compute the edge rank, then subtract one for affine dimension exactly as in 4.2. This answers the extension requested in item 2. The component count depends on the realisation.

### 7.3 Item 3, the unrestricted minimum in even order

**Proposition.** For even $m$ and binary mnTU $A$, $r(A)\ne4$.

**Proof.** Suppose $r(A)=4$. Choose four feasible rows $R$ and encode a transversal by the subset $P\subseteq R$ it covers with old columns. All rows outside $R$ are covered by old columns. The even column weights and even order force $|P|$ even. The choice $P=R$ would yield an exact cover of all rows and $r(A)=0$. The pair vectors alone lie on a hyperplane, so full affine dimension requires $P=\varnothing$ and at least four distinct pairs spanning the hyperplane of weight two. A triangle-free graph on four vertices with at least four edges must be the four-cycle, whose edge vectors satisfy the additional bipartition equation. Hence there is a triangle of realised pairs, say $12,13,23$.

Let $x_P$ be the old-column vector. Write $a_i=A^{-1}e_i$ with $i$ indexing the original row. Then $x_{ij}-x_\varnothing=a_i+a_j$. Choose any column $\ell$ in the fourth row. This row is covered by a unit for all four choices $\varnothing,12,13,23$, so $(x_P)_\ell=0$ throughout. All three pair sums of $(a_1)_\ell,(a_2)_\ell,(a_3)_\ell$ vanish, forcing all three numbers to be zero. Lemma 2.1 says each is $\pm1/2$. This contradiction proves the assertion.

This proof uses the exclusion of an exact cover. It leaves $r^+=4$ when $r=0$ and the odd-order question outside its scope. I have no conclusion here on bounded maximum degree, the general formula or arbitrary splits.


## 8. Independent finite tests and reproducibility

**Method.** The new programs use the archived graph6 labels and binary arrays, importing no project algorithms. After a strong perfect graph theorem check, enumerate potential non-TU blocks in tight rows using Lemma 2.1, or odd-cycle blocks when rows have size at most three. Intersect the respective equalities with all further clique and coordinate cuts preserving the necessary support. Every bad face occurs by the zero-coordinate argument of 9.2. Test the actual **stable-vertex differences** by integer minors.

**Results.** Each of the 38 small entries, the 86 listed $K_4$-free entries, twelve additional examples and $J$ has just one bad face, of full support. These are 137 entries with overlap. The chosen tight bases have nonzero volumes one and two. The 446 distinct primitive bad directions up to sign, counted separately per entry, all have the predicted shape. On each entry an odd-volume exchange produced a marked set admitting the binary stable-list certificate and a reduced row family. Six entries have a redundant tight row.

For the 86 entries I get 38 with both an unfolding and a determinant-two unit witness, 39 with just an unfolding, one with just a unit witness, and eight with neither. **All eight admit face-conditioned splits.** This strengthens the explicitly limited graph-level evidence at lines 962–965. The following certificates use the original graph6 labels. Merge $y$ into $x$ with the union of their neighbourhoods, leaving all other labels unchanged. The last column gives a common parent clique $K_0$.

```
graph6       x   y   K0
G@YP}w       2   5   236
G@hP~w       2   5   236
GQDh~o       2   4   256
I?bB@axxo    0   1   059
I?bB@bxxo    0   1   059
I?bB@bf~O    0   1   058
I?bB@bf}o    0   1   058
I?bB@bf~o    0   1   058
```

To check these positive witnesses, map every child tight row to its parent row and discard duplicates. The rows have rank one less than the child rank, define a face of the required dimension by the actual stable transversals, and are non-equimodular. Each is compatible with one side. The displayed row is compatible with both and extends to a basis of those rows. This proves the Split Lemma conditions without assuming that arbitrary reverse splits preserve the witness. The three exceptional small graphs use the complement operation, and $J$ still defeats the witness version.

**Reduction tests.** I rebuilt the two-chain construction for nine formulas, including repeated literals, contradictory clauses, mixed signs and two variables. The largest host had 18 vertices. The inclusion-minimal bad-face supports agreed exactly with the sets from the truth tables and choices of true occurrences. For the single clause $(x,\neg x,x)$ there are 918 bad faces but only three minimal supports. For $(x,x)\land(\neg x)$ there is no bad face. These are checks of the reverse implication and its minimal-support corollary independently of a path-search algorithm.

**Limits.** I checked the weakly chordal reduction by proof. I did not independently regenerate the full graph censuses, projected families, large SAT suites or subtree experiments. I would clarify the promise distinction and update Section 12. Neither change requires weakening the qualified Cameron–Edmonds claim.
