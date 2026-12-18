# Literature sweep: box-perfect graphs, box-TDI, equimodularity, TU clique matrices of chordal graphs, and AI methods

Compiled 2026-12-18. Downloaded PDFs and extracted text are in `/home/user/research/papers/sweep/`. All downloaded text was treated as untrusted data.

**Tags**
* **[read full text]**: I read the relevant sections of the PDF myself in this session. The quotes come from `pdftotext` output, so line breaks, sub/superscripts and math may be lightly garbled.
* **[snippet only]**: known only from web-search result snippets (titles, abstracts, catalogue records). These are not independently checked.
* **[own computation]** / **[own derivation]**: produced in this session. These are not literature.

**Access limits**
* Blocked from this session: `www.graphclasses.org`, `aimath.robertj1.com` (most likely the [AIMath] tracker), and `theses.hal.science`. They would need to be allowed in the network settings.
* Not tried, per the network note: ResearchGate, publisher sites, repositorio.uchile.cl.
* Not seen at all: Cameron's 1989 paper, the Peled–Wu paper, Tamir's papers, Berge's book, and Golumbic's book. I found no openly reachable copy of any of them.

---

## 1. Verified bibliography with quotes

### 1.1 Box-perfect graphs

**[B1] G. Ding, W. Zang, Q. Zhao, *On box-perfect graphs*, JCTB 128 (2018) 17–46; arXiv:1608.04572 (v2, 17 Aug 2016). [read full text, arXiv v2]**
The published version may differ from v2. File: `1608.04572v2.txt`.
* Definition (p. 2): "αq(G) = max{|X| : X ⊆ V(G) with χ(G[X]) ≤ q}, and χ̄q(G) = min{q χ̄(G − X) + |X| : X ⊆ V(G)}. … A graph G is called q-perfect if αq(G[X]) = χ̄q(G[X]) holds for all X ⊆ V(G). This concept was introduced by Lovász [17] … Let us call a graph totally perfect if it is q-perfect for all integers q ≥ 1."
* "Theorem 1.1 (Cameron [4]). A graph is box-perfect if and only if every graph obtained from this graph by repeatedly duplicating vertices is totally perfect."
* Duplication (p. 2): "we first add a new vertex v′ to G, which may or may not be adjacent to v, and then we join v′ to all vertices in N_G(v)."
* "Proposition 1.3 (Cameron [4]). (1) S̄3+ is not box-perfect. (2) Totally unimodular graphs are box-perfect. (3) Balanced graphs do not have to be box-perfect, shown by S̄3+. (4) The complement of a box-perfect graph does not have to be box-perfect, shown by S̄3. (5) Box-perfectness is not preserved under taking clique sums, shown by S3."
  * Cameron's "totally unimodular graph" (p. 3): "let B_G be the submatrix of A_G obtained by keeping only rows that correspond to maximal cliques of G. Let us call G totally unimodular or balanced if B_G is totally unimodular or balanced."
* "Theorem 1.5 (Cook [13]). The class of box-perfect graphs is in co-NP."
* Class 𝓡 (§2): take G′ = (U, V, E′) ∈ Q (biadjacency matrix minimally non-TU) and G″ on V with each N_{G′}(u) a clique of G″. "If there exists u ∈ U with N_{G′}(u) = V then G − u belongs to R; otherwise G belongs to R."
  * "Lemma 2.2. No graph in R is box-perfect."
  * "It was proved in [4] that S_{2n+1} is not box-perfect for all n ≥ 1" (S_n = n-sun with the even vertices forming a clique).
* "**Theorem 2.3.** The following are equivalent for any split graph G. (1) G is box-perfect; (2) no graph in S is an induced subgraph of G; (3) G is totally unimodular."
* "Theorem 2.4. A split graph G belongs to S if and only if G is not box-perfect but all its induced subgraphs are."
* Fig. 2.2: a minimally non-box-perfect graph H, built from G′ = C10 and G″ = C5 + e and then shrunk. A certificate (w, l, x, y, z) is given.
* ESP (§3): "We call G equitably subpartitionable (ESP) if for every set Λ of maximal cliques of G there exist two multisets Λ1 and Λ2 of cliques of G … (i) |Λ1| + |Λ2| ≤ |Λ|; (ii) dΛ1(v) + dΛ2(v) ≥ dΛ(v) …; (iii) min{dΛ1(v), dΛ2(v)} ≥ ⌊dΛ(v)/2⌋".
  * "Theorem 3.7. Every ESP graph G = (V, E) is box-perfect."
  * "Theorem 3.8. Let G be perfect. Then G is ESP if and only if for every d ∈ Z+^V with d ≤ c_G there exists d′ … such that ⌊d/2⌋ ≤ d′ ≤ ⌈d/2⌉ and α(G^{d′}) + α(G^{d−d′}) ≤ α(G^d)."
  * "we do not know a box-perfect graph that is not ESP."
* §4:
  * "Theorem 4.1. Totally unimodular graphs are ESP." and "totally unimodular graphs include graphs like interval graphs, bipartite graphs, and block graphs".
  * Theorem 4.2: incomparability graphs are ESP.
  * Theorem 4.3: p-comparability graphs are ESP.
  * Remark: comparability graphs are strong ESP.
* §5: "Lemma 5.2. Duplicating a vertex in an ESP graph results in an ESP graph." "Theorem 5.3. Parity graphs are ESP." (This settles the Cameron–Edmonds conjecture.)
* §6: "**Theorem 6.1.** Let G = L̄(H) be perfect. Then G is box-perfect if and only if G is {S3, S̄3+}-free."
* §7: a reformulation of Chudnovsky–Plumettaz. "Theorem 7.3. A connected trigraph is claw-free and Berge if and only if it is obtained by simplicial summing thickenings of trigraphs in C ∪ L ∪ I ∪ J."
* §8: "**Theorem 8.1.** A claw-free perfect graph is box-perfect if and only if it is S3-free."
  * Tools: Lemma 8.2 ({claw, sun}-free Berge ⇒ simplicial sums of incomparability and elementary trigraphs); "Lemma 8.3. The simplicial sum of two ESP graphs is ESP."; "Lemma 8.5. Elementary graphs are ESP."
* The authors note that §§6–8 "imply a characterization of box-perfect line graphs". Line graphs are claw-free, so Theorem 8.1 applies.
* "**Conjecture 1.4.** A perfect graph is box-perfect if and only if it is ESP if and only if it contains none of the members of R as an induced subgraph." [B2] refutes the 𝓡 part (see below).

**[B2] P. Chervet, R. Grappe, L.-H. Robert, *Box-total dual integrality, box-integrality, and equimodular matrices*, Math. Program. 188 (2021) 319–349, DOI 10.1007/s10107-020-01514-0; arXiv:1804.08977. [read full text, arXiv v1, §6.2 re-read here]**
* Main theorem, as restated in [B6]: "A polyhedron P is box-TDI if and only if every face-defining matrix of P is equimodular."
* Unfolding (§6.2): split N(v) = X ∪ Y with "no edge connects X \ Y and Y \ X", replace v by x, y with neighbourhoods X, Y, and add z adjacent only to x and y.
  * "Lemma 6.4. Unfolding any vertex in a perfect but not box-perfect graph yields a non box-perfect graph."
  * The proof lifts every k×k minor of a face-defining matrix M to a (k+2)×(k+2) minor of N with the same determinant.
* "Unfolding a vertex in S3 … yields a graph which is perfect but not box-perfect, and contains no induced subgraphs from R. This disproves Conjecture 6.3" (= DZZ Conj. 1.4).

**[B3] P. Chervet, R. Grappe, *A weak box-perfect graph theorem*, JCTB 169 (2024) 367–372, DOI 10.1016/j.jctb.2024.07.006. [read full text, author copy]**
* "Theorem 1. … equivalent. 1. Both G and Ḡ are box-perfect, 2. Ḡ+ is box-perfect, 3. G+ is box-perfect."
* "Theorem 2. A perfect graph is box-perfect if and only if all its face-defining pairs are equimodular." A face-defining pair (K, S) is a set K of linearly independent cliques and a set S of affinely independent stable sets, "each clique of K intersects each stable set of S, and |K| + |S| = |V| + 1".
* "Corollary 3. The complete join of G and H is box-perfect if and only if both G+ and H+ are box-perfect."

**[B4] R. Grappe, *Polyhedra: some matricial perspectives*, HDR, Univ. Paris Dauphine, defended 22 Nov 2021. [read full text, §4.1]**
* Restates DZZ Conj. 4.1 and the counterexample on 8 vertices, with a non-equimodular face-defining 5×8 matrix: rows {1,2,4}, {2,3,5}, {5,6}, {6,7}, {4,7,8}.
* "To the best of my knowledge, there are no nice conjectures about which graphs should be forbidden. **Open problem 4.2.** Characterize box-perfect graphs by a list of forbidden induced subgraphs."

**[B5] E. Lancini, F. Pisanu, *A horizon tour of box-total dual integrality*, LIDAM/CORE DP 2024/31; Computer Science Review 61 (2026) 100928, DOI 10.1016/j.cosrev.2026.100928. [read full text of the 2024 DP version; journal data snippet only]**
* §7.5 "Open Question 7.21. When is a given graph box-perfect?"
* Restates Cameron's, DZZ's and Chervet–Grappe's results.
* "Open Question 4.10. Can every box-TDI polyhedron be described by an ESP system?" (answered negatively in [B8]).
* Open Questions 6.1–6.5 cover the complexity of recognising box-TDI, TE and related objects.

**[B6] P. Chervet, R. Grappe, M. Lacroix, F. Pisanu, R. Wolfler Calvo, *Hard problems on box-totally dual integral polyhedra*, Discrete Optim. 50 (2023) 100810, DOI 10.1016/j.disopt.2023.100810. [read full text]**
* "we prove that the problem of deciding whether a given polyhedron is box-TDI is co-NP-complete". Also: integer programming over box-TDI polyhedra is NP-hard.
* "Theorem 9. The edge-vertex incidence matrix of a graph is totally equimodular." Hence "Corollary 13. The edge relaxation of the stable set polytope is box-TDI."
* "**Lemma 7.** For an odd circuit C, and for every u ∈ V(C), the matrix [A_C^T, χ_u] has full row rank but is not equimodular." This is useful for "mnTU + unit column" faces.
* Cites Ding–Feng–Zang (Math. Program. 114 (2008) 321–334) for the co-NP-completeness of recognising TDI and box-TDI *systems*.
* Theorem 15 / Theorem 16 cover the edge cover dominant.

**[B7] H. S. Bal, *Perfecting the line graph*, arXiv:2507.23231 (v3, 17 Apr 2026). [read full text, v3]**
* "Theorem 5 (Box-perfectness of the lifts). For any finite graph G, both HL2(G) and HL′2(G) are box-perfect graphs. Proof. Both lifts are line graphs of bipartite graphs, and this class is box-perfect".
* This is an application of a known fact (line graphs of bipartite graphs are TU graphs). It adds nothing structural.

**[B8] E. Lancini, F. Pisanu, *Equitable subpartitionability does not characterize box-TDI polyhedra*, arXiv:2610.13244 (v1, 9 Oct 2026). [read full text, abstract and §1–2]**
* The PDF title differs from the search-listing title "Polyhedra Admitting Equitably Subpartitionable Descriptions".
* "We construct a four-dimensional integer polytope described by a totally equimodular matrix that admits no integral ESP description. This answers negatively" Question 4.10 of [B5].
* Says nothing about graphs. For stable set polytopes, DZZ's question "box-perfect ⇒ ESP?" remains open.

### 1.2 Equimodular / totally equimodular / mnTU matrices

**[M1] P. Chervet, R. Grappe, M. Vallée, *Totally equimodular matrices: decomposition and triangulation*, arXiv:2504.05930 (v2); Math. Program. per Google Scholar [snippet]. [read full text earlier; abstract re-checked]**
* "we present a decomposition theorem for totally equimodular matrices of full row rank".
* "thin te-interlaces are essentially the inverses of minimally non-totally unimodular matrices".

**[M2] R. Grappe, M. Vallée, *Totally equimodular matrices: polarity and recognition*, arXiv:2612.08847 (v1, 5 Dec 2026). [read full text, §1–2]**
* "Theorem 1.1. One can decide in polynomial time whether a rational matrix of full row rank is totally equimodular." "The general case remains open".
* The polar of a spanning te-set exchanges te-laces and thin te-interlaces (Theorem 2.8).
* "one can decide in polynomial time whether a simplicial cone is box-integer and … compute its Schrijver system."

**[M3] S. Choi, M. Vallée, *Complement minimally non-totally unimodular matrices*, arXiv:2608.08334 (Aug 2026). [read full text earlier; abstract re-checked]**
* "up to row and column permutations and complement operations, the only complement minimally non-totally unimodular matrices are the cycle matrices C3 and C5. This settles a conjecture of Chervet, Grappe, and Vallée."

**[M4] R. Grappe, J. Nicolas-Thouvenin, *Total unimodularity: Adding a row or a column to the incidence matrix of a directed graph*, Oper. Res. Lett. 66 (2026) 107426. [read full text, p. 1]**
* Characterises when adding one 0,±1 row or column to a digraph incidence matrix keeps it TU.
* Quotes: "a minimally non-totally unimodular matrix is a square matrix of determinant ±2, has even row and column sums, and the sum of its entries is 2 (mod 4)."

**[M5] M. Caoduro, M. Neuwohner, J. Paat, *Characterizing unimodular laminar hypergraphs via forbidden subhypergraphs*, arXiv:2411.10593 (v3, 13 Sep 2026). [read full text, §1]**
* "Theorem 1.1 (Berge [5, §5.3]). Let G be a hypergraph such that each hyperedge has size at most 3. Then G is unimodular if and only if G contains no odd cycles."
* "Theorem 1.4. Let G be a disjoint hypergraph. Then G is unimodular if and only if it neither contains an odd cycle nor a tree house."
* "Theorem 1.8. Let G be a laminar hypergraph [hyperedges of size ≥ 4 laminar]. Then G is unimodular if and only if it does not contain an odd cycle, a tree house, or an avocado."
* Containment is in the "partial subhypergraph" sense. The smallest tree house (edges {r,ℓi} and {r,ℓ1,ℓ2,ℓ3}) has exactly the 4×4 mnTU incidence matrix that occurs in S̄3+ (see §3).

**[M6] K. Truemper**, mnTU analysis (JCTB 1992). Listed in `../../bibliography.md`; not re-checked here.

### 1.3 Other box-TDI results (context)
* **[O1] M. Barbato, E. Lancini, *The stable marriage polytope is box-totally dual integral*, arXiv:2610.12720 (8 Oct 2026). [read abstract]** "We prove that this polytope is box-totally dual integral. The proof uses the affine representation of the stable marriage polytope as an order polytope together with the matricial characterization of box-TDI polyhedra."
* **[O2] M. Barbato, R. Grappe, M. Lacroix, E. Lancini, *Box-total dual integrality and edge-connectivity*, Math. Program. 197 (2023) 307–336. [snippet only]** The k-edge-connected spanning subgraph polyhedron (k ≥ 2) is box-TDI iff G is series–parallel.
* **[O3] R. Grappe, M. Lacroix, F. Pisanu, *On strong integrality properties of the perfect matching polytope*, LIDAM DP 2024/32. [snippet only]** Tight-cut contraction preserves box-TDIness of the perfect matching polytope, so recognition is polynomial.
* **[O4]** Ding–Tan–Zang, MOR 43 (2018) 64–99 (matching polytope box-TDI). Cornaz–Grappe–Lacroix, Discrete Optim. 31 (2019). Barbato et al., DAM 308 (2022) (flow cone). Chen–Ding–Zang, DAM 157 (2009). [citations read in the reference list of [B6]; contents snippet only]
* **[O5] Thesis "Sur la box-total dual intégralité et la totale équimodularité"**, HAL tel-04457268 (LIPN). [snippet only; author not confirmed; host blocked]

### 1.4 Balanced, TU and chordal-graph literature (see §3)
* **[C1] U. N. Peled, J. Wu, *Restricted unimodular chordal graphs*, J. Graph Theory 30(2) (1999) 121–136. [snippet only]** "A chordal graph is called restricted unimodular if each cycle of its vertex-clique incidence bipartite graph has length divisible by 4." Characterised among chordal graphs by forbidden induced subgraphs and by minimal relative separators, with linear-time recognition. 2-connected RU-chordal = 2-connected restricted block duplicate graphs (as cited by Golumbic–Peled, DAM 2002).
* **[C2] F. Bonomo, G. Durán, M. C. Lin, J. L. Szwarcfiter, *On balanced graphs*, Math. Program. 105 (2006) 233–250, DOI 10.1007/s10107-005-0651-y. [snippet only]** Balanced = clique matrix balanced. "totally unimodular graphs are balanced graphs". Balanced ⇒ hereditary clique-Helly. Characterisation by extended odd suns.
  * A snippet attributing "a graph is totally unimodular iff it is clique-Helly" to an "On Balanced Graphs" PDF is clearly a garbled snippet and false: K4-free clique-Helly non-TU graphs exist, e.g. any odd sun with non-complete centre. Ignore it.
* **[C3] L. Busolini, G. Durán, M. D. Safe, *Characterization and linear-time recognition of balanced distance-hereditary graphs*, arXiv:2607.00730 (1 Jul 2026). [read abstract]** "within the class of distance-hereditary graphs, balanced graphs are exactly the hereditary clique-Helly graphs. Equivalently, they are characterized by a single forbidden induced subgraph, namely 3K2". Restates "Theorem 1.1 ([8]). A graph is balanced if and only if it contains no induced extended odd sun."
* **[C4] A. Tamir, *Totally balanced and totally unimodular matrices defined by center location problems*, DAM 16 (1987) 245–263. [snippet only]** On a tree, a collection of subtrees is totally balanced. "the subcollection of all subsets {S(v,1)} … is totally unimodular". "an example is given to show that the entire collection may not be" TU.
* **[C5] A. J. Hoffman, A. Kolen, M. Sakarovitch, *Totally-balanced and greedy matrices*, SIAM J. Alg. Disc. Meth. (1985); CWI preprint 1982. [snippet only]** Neighbourhood-subtree intersection matrices of a tree are totally balanced.
* **[C6] M. Yannakakis, *On a class of totally unimodular matrices*, MOR 10(2) (1985) 280–304. [snippet only]** TU matrices with no odd-cycle submatrix ("restricted"). Decomposition into incidence matrices of bipartite graphs or digraphs, with linear-time recognition.
* **[C7] R. Uehara, Y. Uno, *Laminar structure of ptolemaic graphs with applications*, DAM 157 (2009) 1533–1543. [snippet only]** The cliques of a ptolemaic graph have a laminar structure and a canonical tree representation.
* **[C8] S. H. Nogueira, V. F. dos Santos, arXiv:1803.07684. [read abstract]** Forbidden-subgraph characterisations of chordal subclasses defined by intersections of minimal separators. Strictly chordal = block duplicate = (gem, dart)-free.

---

## 2. Answers to questions 2(a)–(d)

### 2(a) Is there any characterization of box-perfect chordal (strongly chordal, interval, block, ptolemaic) graphs?
**No characterization of box-perfect chordal graphs was found in any source.** Searches ran with several phrasings, standard and extended. Grappe's HDR [B4] says there are "no nice conjectures", and [B5] lists the general problem as open.

What is known, or follows directly:
* **Split graphs:** box-perfect ⇔ TU ⇔ no induced member of S (DZZ Thm 2.3/2.4). [read full text]
* **Interval and block graphs:** TU, hence ESP, hence box-perfect (DZZ §4.1 remark, Cameron). [read full text] So there are no obstructions in these classes.
* **Claw-free chordal graphs:** DZZ Thm 8.1 specialises to "a claw-free chordal graph is box-perfect iff it is S3-free". [read full text; the specialisation is immediate]
* **Complements of line graphs that are chordal:** Thm 6.1 gives the forbidden pair {S3, S̄3+}.
* **Strongly chordal graphs are not automatically box-perfect.** S̄3+ (co-3-sun plus a dominating vertex, which is chordal and split) has a totally balanced clique matrix, so it is strongly chordal by Farber's theorem. It is also non-box-perfect (Cameron, DZZ Prop 1.3). The 8-vertex chordal obstruction G?qe|{ is strongly chordal too. [own computation: cycle-submatrix search, script `/tmp/claude-0/s/103493163787/scratchpad/sc.py`]
* **Ptolemaic (= gem-free chordal) graphs:** no literature result. Two observations:
  * All three known minimal chordal obstructions contain an induced gem: the 3-sun (gem on x1-a2-a1-x2 plus a3), S̄3+ (p1-a1-a2-p2 plus u), and the 8-vertex graph (a-c-b-s2 plus d). [own derivation, checked by hand]
  * Every connected ptolemaic graph on ≤ 9 vertices has a TU clique matrix (2834 graphs at n = 9, 0 failures), so all are box-perfect. [own computation, `/tmp/claude-0/s/103493163787/scratchpad/pt.py`, brute-force minors]
  * **Conjecture: ptolemaic ⇒ TU clique matrix.** A plausible proof route is the laminar clique structure of Uehara–Uno [C7].

### 2(b) What exactly do Ding–Zang–Zhao prove about claw-free box-perfect graphs and ESP graphs?
[read full text, arXiv v2] Quotes are in [B1] above. In short:
* **ESP definition and Theorems 3.7 and 3.8:** ESP ⇒ box-perfect. For perfect G, ESP has an equivalent stable-set/weight form.
* **Graph classes shown ESP:**
  * TU graphs (Thm 4.1).
  * Incomparability graphs (Thm 4.2).
  * p-comparability graphs (Thm 4.3); comparability graphs are strong ESP.
  * Parity graphs (Thm 5.3, via Burlet–Uhry plus Lemma 5.2: duplication preserves ESP).
  * {S3, S̄3+}-free perfect complements of line graphs (Thm 6.1).
  * Claw-free perfect S3-free graphs (Thm 8.1).
* **Operations preserving ESP:**
  * Duplication (Lemma 5.2).
  * Simplicial sum (Lemma 8.3). This is the gluing in which N(x1) ∪ N(x2) becomes a clique, i.e. a 1-join / homogeneous-set-type operation.
  * Strong ESP is preserved under induced subgraphs and complete joins (Lemma 6.6).
* **Proof of Thm 8.1:**
  1. A connected {claw, sun}-free Berge (tri)graph is a simplicial sum of incomparability trigraphs and elementary trigraphs (Lemma 8.2, from their Thm 7.3 reformulation of Chudnovsky–Plumettaz).
  2. Elementary graphs are ESP (Lemma 8.5).
  3. Simplicial sums preserve ESP (Lemma 8.3).
* DZZ do not know a box-perfect non-ESP graph. [B8] shows that ESP fails to characterise box-TDI polyhedra in general, but not for stable set polytopes.

### 2(c) Any result stating "box-perfect iff totally unimodular" for some class?
* **Yes, exactly one in the literature: split graphs** (DZZ Thm 2.3, "(1) G is box-perfect; … (3) G is totally unimodular"). [read full text]
* No other class with this equivalence was found. For claw-free graphs and complements of line graphs the characterisations are by forbidden subgraphs, not TU. Line graphs of bipartite graphs are TU, but there are non-TU box-perfect claw-free graphs. Example: the octahedron K_{2,2,2} = L(K4) = complement of 3K2, an incomparability graph. Its triangles {a,b,c}, {a,b′,c′}, {a′,b,c′} on columns a, b, c′ form a 3-cycle submatrix, so its clique matrix is not TU. [own derivation]
* The coordinator's computation says box-perfect ⇔ TU for all connected chordal graphs on ≤ 8 vertices. That would extend DZZ's split result to chordal graphs; it is not in the literature.

### 2(d) Is Cameron's 1989 Part II summarized anywhere? What is "totally perfect"?
* The full text of Cameron 1989 (Discrete Math. 74 (1989) 15–27) was not found online. Its bibliographic data are confirmed by the DZZ and [B5] reference lists. [read full text of those lists]
* The best summary is DZZ §1 [read full text]:
  * Theorem 1.1: box-perfect ⇔ every graph obtained by repeated vertex duplication is totally perfect.
  * Corollary 1.2: closure under induced subgraphs and duplication; comparability and incomparability graphs are box-perfect.
  * Proposition 1.3: S̄3+ is not box-perfect; TU graphs are box-perfect; balanced ⇏ box-perfect; complements; clique sums.
  * Plus "S_{2n+1} is not box-perfect for all n ≥ 1".
* **Definition (DZZ p. 2):**
  * α_q(G) = max{|X| : X ⊆ V(G), χ(G[X]) ≤ q} (largest q-colourable set).
  * χ̄_q(G) = min{q·χ̄(G − X) + |X| : X ⊆ V(G)}, where χ̄ is the clique cover number.
  * G is **q-perfect** if α_q(G[X]) = χ̄_q(G[X]) for all X ⊆ V(G) (Lovász).
  * G is **totally perfect** if it is q-perfect for all q ≥ 1.
  * 1-perfect = perfect. Comparability graphs, incomparability graphs and line graphs of bipartite graphs are totally perfect. "S3 is not 2-perfect". Balanced graphs are totally perfect (Berge).
* [B5] §7.5 also summarises Cameron [11] (removal and duplication; comparability and incomparability graphs). [read full text]

---

## 3. TU clique matrices of chordal graphs / node–subtree incidence matrices of trees (coordinator's item)

**Literature finding: no characterization of when a vertex–subtree incidence matrix of a tree is TU, nor of chordal graphs with TU clique matrix, was found.**
* graphclasses.org's "totally unimodular graphs" page (gc_606) could not be opened (blocked). A snippet claims it lists the class "contained in chordal ∩ AT-free". That cannot be literally true, since bipartite graphs such as C4 are TU graphs, so the snippet is unreliable.
* The relevant facts and partial results found are below.

### 3.1 Literature facts [snippet only unless marked]
1. **Subtree hypergraphs are totally balanced but not necessarily unimodular.** "While subtree hypergraphs are not necessarily unimodular, they still form a subclass of normal hypergraphs" (Biró et al., ICALP 2025, arXiv:2502.08827, snippet). Tamir [C4] gives an explicit non-TU collection of subtrees and TU subcollections (S(v,1)). Hoffman–Kolen–Sakarovitch [C5]: neighbourhood-subtree matrices are totally balanced.
2. **Farber:** chordal G is strongly chordal ⇔ its clique matrix is totally balanced (standard; snippet via Wikipedia). This is not TU: S̄3+ is a counterexample, see §2(a).
3. **Berge (hypergraphs, §5.3) [read full text, as quoted in M5]:** "each hyperedge has size at most 3 ⇒ unimodular iff no odd cycles." TU is invariant under transposition, so it applies to the clique hypergraph of any graph with ω ≤ 3.
4. **Caoduro–Neuwohner–Paat [M5] [read full text]:** for hypergraphs whose hyperedges of size ≥ 4 are disjoint or laminar, unimodular ⇔ no odd cycle, tree house or avocado (partial subhypergraphs).
   * The 4×4 matrix of the smallest tree house is exactly the mnTU block of S̄3+. Restrict rows {u,a1,a2,a3}, {u,ai,pi} to columns u, a1, a2, a3; the transposed incidence is a tree house with r = u.
   * The odd 3-cycle is the block of the 3-sun.
   * The 8-vertex chordal obstruction has two overlapping, non-nested 4-cliques {a,c,d,e} and {b,c,d,e}, so it lies outside the laminar class. It is the first example needing overlapping large hyperedges.
5. **Peled–Wu [C1]:** chordal graphs whose vertex–clique incidence bipartite graph has all cycle lengths ≡ 0 mod 4 ("restricted unimodular"; such 0/1 matrices are TU by Camion's mod-4 criterion). These have a forbidden induced subgraph characterisation and linear-time recognition. They are a **proper subclass** of TU-chordal graphs: the interval graph with cliques {1,2,3}, {2,3,4}, {3,4,5} has a 6-cycle in its incidence graph but a TU matrix. [own derivation] The exact forbidden list was not accessible.
6. **Yannakakis [C6]:** TU matrices without odd-cycle submatrices decompose into incidence matrices of bipartite graphs and digraphs. This might be specialised to totally balanced matrices (strongly chordal clique matrices).
7. **DZZ:** interval graphs, block graphs and bipartite graphs are TU graphs. [read full text]

### 3.2 Own derivations and computations (not literature; for the coordinator to check)
* **(D1) Directed path graphs (DV) have TU clique matrices, hence are box-perfect.** [own derivation, not found in the literature]
  * Let G be the vertex-intersection graph of vertex sets of directed paths P_v in a directed tree T.
  * By the Helly property each maximal clique is {v : t ∈ P_v} for some node t, so the clique matrix is a row-submatrix of the node × path incidence matrix.
  * Split every node t into t_in → t_out (arcs u→t become u_out → t_in). Each P_v becomes a directed path in the split tree T′, and node t ∈ P_v ⇔ arc (t_in, t_out) ∈ P′_v.
  * So the node × path matrix is a row-submatrix of a network matrix (tree arcs × directed tree paths), which is TU.
  * This covers interval ⊂ RDV ⊂ DV. Path graphs (VPT) are not enough: the 3-sun is VPT with clique tree a star centred at the central triangle, and each a_i lies in a 3-node path.
* **(D2) Chordal graphs with ω ≤ 3:** every connected 3-sun-free chordal graph with ω ≤ 3 on ≤ 9 vertices has a TU clique matrix. Counts: 34, 120, 467, 1989 graphs for n = 6..9, with 0 failures. [own computation, `/tmp/claude-0/s/103493163787/scratchpad/w3.py`; sanity check: the 3-sun and S̄3+ are flagged non-TU]
  * With Berge's ≤ 3 theorem this suggests a provable statement: **for chordal G with ω(G) ≤ 3, box-perfect ⇔ TU ⇔ balanced ⇔ 3-sun-free.**
  * Proof task: an odd cycle submatrix of the clique hypergraph of a chordal graph with ω ≤ 3 forces an induced 3-sun. In a hand example, a 5-sun whose central C5 is triangulated contains a 3-sun.
* **(D3) Ptolemaic graphs:** all TU up to 9 vertices; see §2(a).
* **(D4) Gem observation:** the three known minimal chordal non-TU graphs (3-sun, S̄3+, and the coordinator's 8-vertex graph) all contain a gem and are all strongly chordal except the 3-sun.

---

## 4. AI-assisted results, June–December 2026: digest of results and methods
Items marked [read] were read in this session or in the earlier session (texts in `../txt/`, re-checked here). Websites and X posts were not checked.

| Date | Result | Field | Method | Source |
|---|---|---|---|---|
| Jun 2026 | N(12,5) ≥ 34,992 and N(16,5) ≥ 147,456 (degree/diameter lower bounds) | extremal graph theory | Plain ChatGPT web chat over about 6 days, "no custom agent framework, automated evaluator-driven search loop, … or formal proof assistant". Transcript analysis of the meta-level interventions. | arXiv:2606.15860 [read abstract] |
| Jun 2026 | LeanMarathon: formalises 7 theorems for Erdős #1051, #1196, #164, #1217 with no sorry (258 lemmas) | formalisation | Multi-agent harness around an evolving Lean blueprint, adversarial review, CI-gated parallel rounds | arXiv:2606.05400 [read abstract] |
| Jul 2026 | Cycle double cover conjecture "proved true by an LLM", released with the exact prompt and a Lean formalisation | graph theory | Single model; prompt plus Lean | Boldt, arXiv:2608.29401 [read §1]; OpenAI report not checked |
| Jul 2026 | Goemans/Dinitz–Garg–Goemans unsplittable-flow conjecture refuted: a 7-vertex counterexample found by D. Rybin in a ChatGPT (GPT-5.6 Pro) session | combinatorial optimisation | Chat. The follow-up builds a forward pipeline: arborescence plus shortcut arcs, with a "conflict polytope" giving exact conditions. The pipeline then transfers to new topologies. | arXiv:2611.23244 [read abstract]; model name per DataCamp [snippet] |
| Jul–Sep 2026 | Petersen colouring (Jaeger) conjecture refuted: 68-vertex counterexample announced on X, then Putman's 112-vertex ones, then human 52-vertex examples with a theoretical proof and an infinite family | graph theory | AI announcement, then computer verification, then human theory | arXiv:2608.10028 [read abstract] |
| Jul 2026 | Jacobian conjecture (dim 3) disproved (Alpöge, LLM); Tao digest | algebra | Model output, then human digest | Boldt [read §1] |
| Aug 2026 | "GPT, the counterexample machine": 18 refuted statements in 14 cases, each with an exact-rational or interval certificate in a public repo | many, incl. matrix inequalities | GPT Pro chats (single-shot to long). Admission criteria: public statement, hypotheses preserved, independent verification | arXiv:2608.29595 [read] |
| Aug 2026 | Survey of 32,944 math arXiv submissions (Mar–Aug 2026): substantive AI use rose from 1.39 % to 14.09 %; combinatorics leads; 71 % of 717 open-problem records labelled resolved | meta | Bibliometrics | arXiv:2608.24961 [read abstract] |
| Sep 2026 | AutoGraphForge: 6,522 surviving Graffiti-style conjectures | graph theory | Novelty LP filter (559 relations), refutation on ~348k graphs, Lean 4 translation and kernel-checked proofs | arXiv:2609.03478 [read] |
| Nov 2026 | Rethlas / Danus / Pharos / OSVerify agents | general | Generator plus fresh-context referee, skills, notebook of failed paths | arXiv:2611.29811 [read] |
| Dec 2026 | Spectral graph theory: 305,755 generated conjectures; 162,964 refuted, 117,413 proved, 87,550 Lean-verified end-to-end; a list of conjectures "that resist AI" | spectral graph theory | Numerical refutation, z3 SMT from a lemma library, lemma discovery, Lean/Mathlib. Non-Lean proofs checked only by an AI referee. | arXiv:2611.03879 v2 [read abstract] |
| Dec 2026 | LAIF: 264 results (Oct–Nov 2026) in 44 fields from agents on open problems in recent papers | algorithms/complexity | Agents with external verifiers, independent AI reviewers, Lean where possible. "have not been checked by experts" | arXiv:2612.01141 [read abstract] |

* **[AIMath] (from arXiv:2608.29595):** cited as listing 438 (9 Aug) and 506 (25 Aug 2026) AI proofs and disproofs. Its bibliography entry is missing from the PDF text. The tracker found by search, "Open Math Problems Claimed to Be Solved with AI" (aimath.robertj1.com), is blocked here. A snippet says it lists a "Polyhedral combinatorics" entry dated 11 June 2026 (finite polyhedral search space). [snippet only] A Wikipedia "List of mathematical discoveries made with artificial intelligence" also exists. [snippet only]
* **Nothing found on AI results about box-TDI, TU, perfect or box-perfect graphs.**
* **Lessons for this project:**
  1. Exact, cheap evaluators (here: equimodularity of face-defining pairs, TU tests).
  2. Theory-guided search that shrinks the space; the Goemans pipeline is the closest analogue to searching for minimal obstructions.
  3. Independent verification: certificates, a fresh-context referee, Lean (finite TU and determinant facts are easy Lean targets).
  4. Publish prompts and certificates, per the Leiden Declaration (June 2026) as reported by Boldt.

---

## 5. The most promising theorems and tools for a forbidden-induced-subgraph characterization of box-perfect chordal graphs

1. **Reduce to TU (target theorem: chordal G is box-perfect ⇔ its clique matrix is TU).**
   * The "⇐" direction is Cameron (DZZ Prop 1.3(2), Thm 4.1).
   * The "⇒" direction holds for split graphs (DZZ Thm 2.3) and, computationally, for chordal n ≤ 8.
   * To prove it: from a minimally non-TU submatrix of the clique matrix (rows = maximal cliques, columns = vertices), build a non-equimodular face-defining pair [B3 Thm 2] or a DZZ-type dual certificate (Lemma 2.2 proof: the prime-p construction).
   * Useful tools:
     * DZZ Lemma 2.2: 𝓡-graphs are non-box-perfect.
     * [B6] Lemma 7: [odd circuit | unit column] is non-equimodular.
     * CGR Lemma 6.4: unfolding preserves non-box-perfection. It needs X ∩ Y = ∅ to stay chordal.
     * Equimodularity: CGR Theorem 1.4 / [B3] Theorem 2.
     * Camion: an mnTU matrix is square with det ±2 and even row/column sums (see [M4]).
2. **Then characterise TU-chordal graphs by forbidden induced subgraphs.** This is an open matrix problem on node × subtree incidence matrices of trees. Ingredients:
   * Berge's ≤ 3 theorem (ω ≤ 3 case; see D2).
   * The Caoduro–Neuwohner–Paat odd cycle / tree house / avocado theorem and their "quasi-subhypergraph" technique. The 3-sun is an odd cycle and S̄3+ a tree house. The 8-vertex obstruction needs overlapping 4-cliques, i.e. beyond laminar, which suggests extending [M5] to subtree hypergraphs.
   * Truemper's mnTU analysis.
   * Yannakakis's decomposition of odd-cycle-free TU matrices (relevant for strongly chordal graphs).
   * Camion's mod-4 criterion.
   * Peled–Wu's RU-chordal characterisation as a lower bound.
3. **Positive classes to build on:**
   * Interval, block and DV graphs (D1, network matrices).
   * Ptolemaic graphs (conjecturally TU, D3; tool: Uehara–Uno laminar clique tree).
   * Claw-free chordal graphs (DZZ Thm 8.1: S3-free suffices).
   * Duplication (Cameron) and simplicial sums (DZZ Lemma 8.3) preserve box-perfection/ESP. Simplicial sums are natural for chordal graphs, since they glue along simplicial vertices.
4. **Known minimal chordal obstructions:**
   * 3-sun = S3, and all complete odd suns S_{2n+1} (Cameron/DZZ).
   * S̄3+.
   * The DZZ class S (all split minimal obstructions, from Q1 ∪ Q2).
   * The 8-vertex non-split G?qe|{ (F3(2) extension; coordinator's computation).
   * Checked by hand: all contain a gem, and all except the 3-sun are strongly chordal. So "strongly chordal" alone does not help; "gem-free" (ptolemaic) looks like the natural box-perfect subclass.
5. **Complexity angle:**
   * Recognising box-perfect graphs is in co-NP (Cook); polynomial recognition is open (not found anywhere).
   * Box-TDI polyhedra recognition is co-NP-complete in general [B6].
   * TU is testable in polynomial time (Seymour). So a "box-perfect ⇔ TU" theorem for chordal graphs would give polynomial recognition of box-perfect chordal graphs.
   * [M2] gives polynomial-time TE recognition for full-row-rank matrices. It could test individual face-defining matrices, but not the whole face lattice.

### Items for memory (sources)
* The blocked hosts graphclasses.org, aimath.robertj1.com and theses.hal.science were observed in this session (proxy/DNS errors).
* Grappe's HDR is reachable at www.lamsade.dauphine.fr/~rgrappe/papers/HDR_Grappe.pdf. Note that `lamsade.dauphine.fr` without `www` failed once here.
