# Bibliography

Verification status: **[V]** = title, authors and venue confirmed by web search in this
session (the DOI is given only where search confirmed it). **[R]** = read in full. **[M]** = standard reference
cited from memory; its details could not be checked here because arXiv, LAMSADE and
publisher pages were unreachable from the sandbox.

## Directly relevant
1. [R] P. Chervet, R. Grappe, L.-H. Robert. *Box-total dual integrality, box-integrality, and equimodular matrices.* Math. Programming 188 (2021) 319–349. DOI 10.1007/s10107-020-01514-0. arXiv:1804.08977 ("Principally box-integer polyhedra and equimodular matrices"). Author copy: https://www.lamsade.dauphine.fr/~rgrappe/papers/box-tdi.pdf — main equivalence: box-TDI ⇔ principally box-integer ⇔ every face-defining matrix equimodular.
2. [R] G. Ding, W. Zang, Q. Zhao. *On box-perfect graphs.* J. Combin. Theory Ser. B 128 (2018) 17–46. arXiv:1608.04572. Proves the Cameron–Edmonds conjecture on parity graphs; characterises box-perfect split graphs via a class S of minimal non-box-perfect split graphs (snippet only).
3. [R] P. Chervet, R. Grappe. *A weak box-perfect graph theorem.* J. Combin. Theory Ser. B 169 (2024) 367–372. DOI 10.1016/j.jctb.2024.07.006. HAL: https://hal.science/hal-04709997 — states that a perfect graph is box-perfect iff all its face-defining pairs are equimodular (snippet).
4. [V] P. Chervet, R. Grappe, M. Vallée. *Totally equimodular matrices: decomposition and triangulation.* arXiv:2504.05930 (2025).
5. [V] S. Choi, M. Vallée. *Complement minimally non-totally unimodular matrices.* arXiv:2608.08334 (2026). Up to permutations and complement operations, the only complement-mnTU matrices are C₃ and C₅ (abstract). A different notion from ours.
6. [V] R. Grappe. *Polyhedra: some matricial perspectives* (HDR). https://www.lamsade.dauphine.fr/~rgrappe/papers/HDR_Grappe.pdf
7. [M] K. Cameron. *Polyhedral and algorithmic ramifications of antichains.* PhD thesis, University of Waterloo, 1982. (Origin of box-perfect graphs with J. Edmonds.)
7b. [P] K. Cameron. *A min-max relation for the partial q-colourings of a graph. Part II: Box perfection.* Discrete Math. 74(1) (1989) 15–27. ([P] = as listed in the proposal.)
7c. [P] P. Chervet, R. Grappe. *The essence of a box-totally dual integral polytope.* In preparation (proposal ref. [3]).
8. [M] W. Cook. *On box totally dual integral polyhedra.* Math. Programming 34 (1986) 48–61.

## Total unimodularity
9. [M] P. Camion. *Characterization of totally unimodular matrices.* Proc. AMS 16 (1965) 1068–1073.
10. [M] M. W. Padberg. *Characterisations of totally unimodular, balanced and perfect matrices.* In: Combinatorial Programming (B. Roy, ed.), Reidel, 1975.
11. [V/M] K. Truemper. *A decomposition theory for matroids. VII. Analysis of minimal violation matrices.* J. Combin. Theory Ser. B 55 (1992). (Title confirmed by search; volume from memory.)
12. [M] P. D. Seymour. *Decomposition of regular matroids.* J. Combin. Theory Ser. B 28 (1980) 305–359.
13. [M] A. Schrijver. *Theory of Linear and Integer Programming.* Wiley, 1986.
14. [M] G. Cornuéjols. *Combinatorial Optimization: Packing and Covering.* SIAM, 2001.

## Perfect graphs and other tools
15. [M] V. Chvátal. *On certain polytopes associated with graphs.* J. Combin. Theory Ser. B 18 (1975) 138–154.
16. [M] L. Lovász. *Normal hypergraphs and the perfect graph conjecture.* Discrete Math. 2 (1972) 253–267.
17. [M] M. Chudnovsky, N. Robertson, P. Seymour, R. Thomas. *The strong perfect graph theorem.* Ann. of Math. 164 (2006) 51–229.
18. [M] A. Lubiw. *Doubly lexical orderings of matrices.* SIAM J. Comput. 16 (1987) 854–879.

## The proposal
* D. Cornaz (advisor), *PhD title: "Box-perfect graphs"*, LAMSADE, Université Paris Dauphine-PSL, 2026 (file supplied by the user). Question 1 is verbatim as studied here; its stated purpose is to "provide new families of non box-perfect graphs".

## Access used (2026-12-18)
arXiv PDFs: official arXiv bulk mirror on Google Cloud Storage. WBPGT: author copy on
www.lamsade.dauphine.fr (hosts added to the environment with the user's approval). Read in
full: refs 1–5 above, plus the AI-methods papers listed in `ai_methods.md`.

## Literature status of the question
Searches on 2026-12-18 (Google-type web search, several phrasings) found no publication
that defines or determines the quantity r(A) in this question. The question appears open
in the literature, but full texts (including the proposal itself) could not be read.

## Recognition complexity (paper §10)

* [V] M. Grötschel, L. Lovász and A. Schrijver,
  [Polynomial algorithms for perfect graphs](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1984b.pdf),
  Annals of Discrete Mathematics 21 (1984), 325–356. Section 6 gives
  the polynomial weighted stable-set algorithm used in Theorem 10.2.
* [V] R. M. Karp,
  [Reducibility among combinatorial problems](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf),
  Complexity of Computer Computations (1972), 85–103. Problem 11 and
  the reduction from SAT concern clauses of at most three literals.
