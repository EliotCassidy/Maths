# Recent AI-assisted results in discrete mathematics: methods, and what transfers to Question 1

Compiled 2026-12-18. **[R]** = I read the primary source (PDF via the arXiv mirror on Google
Cloud Storage, in `papers/`). **[S]** = known only from web-search snippets or news; not
independently checked.

## 1. What was done, and how

| Result (date) | Field | Method | Source |
|---|---|---|---|
| Counterexample to Goemans's unsplittable-flow conjecture: 7 vertices, found by D. Rybin in a ChatGPT session (2026). A follow-up paper reconstructs **why** it works. | network flows / polyhedra | Chat-based exploration with code execution. The follow-up builds a *forward construction pipeline*: start from an arborescence where failure is impossible, add shortcut arcs, describe admissible routings by a "conflict polytope", and derive exact conditions. Given this theory, GPT-5.6 Pro produced new counterexamples on 93 other topologies. | [R] arXiv:2611.23244 |
| "GPT, the counterexample machine": 15+ counterexamples (combinatorics, convexity, matrix inequalities), 2025–26 | many | GPT Pro chats (some single-shot, some long). **Every** counterexample ships with an exact-arithmetic or interval certificate and a verifier script in a public repo. | [R] arXiv:2608.29595 |
| Rethlas / Danus / Pharos / OSVerify agents; results include a counterexample to log-concavity of inverse matroid Kazhdan–Lusztig polynomials | algebra, combinatorics | Generate–verify loop. A generator keeps a continuous context; a **fresh-context referee** sees only the written proof. Skills ("construct toy examples", "construct counterexamples", "identify key failures"); semantic theorem search (Matlas); an append-only notebook of failed paths. Danus/Pharos run multi-agent "research groups" over a DAG of verified facts. | [R] arXiv:2611.29811 |
| AlphaEvolve on 67 problems (Georgiev, Gómez-Serrano, Tao, Wagner 2025) | analysis, combinatorics, geometry | LLM-guided evolutionary search that evolves **programs that search** for constructions, scored by an automated evaluator. It sometimes generalises finite data to formulas. Then Deep Think proves and AlphaProof formalises. Warning from the paper: the system **exploits leaky verifiers**, so the scoring code must be exact. | [R] arXiv:2511.02864 |
| PatternBoost (Charton, Ellenberg, Wagner, Williamson 2024): refuted a 30-year-old conjecture | extremal combinatorics | Alternates a classical local search producing good objects with a transformer trained on the best ones, whose samples seed the next local search. | [R] arXiv:2411.00566 |
| AutoGraphForge (2026) | graph theory | Graffiti-style conjecture generation over an invariant table. A novelty filter (LP over 559 known relations) and refutation against ~348k graphs (all connected graphs ≤ 9 vertices, House of Graphs). Survivors are translated to Lean 4 and attacked with neural provers. | [R] arXiv:2609.03478 |
| LeanMarathon (2026): full Lean formalisation of papers on 4 Erdős problems | formalisation | Multi-agent harness around an evolving Lean "blueprint" with adversarial review and CI-gated parallel proof rounds. | [R] arXiv:2606.05400 |
| Erdős unit distance conjecture disproved (OpenAI internal model, May 2026) | discrete geometry | Model-generated algebraic number theory construction; human digest by Alon, Bloom, Gowers, Litt, Sawin, et al. | [R] arXiv:2605.20695 |
| Erdős problems #728, #1196, …; DeepMind "Aletheia" (Gemini Deep Think agent, 4 of 700 problems; only ~6.5 % of candidate solutions meaningfully correct) | combinatorics, number theory | Frontier models + formal certification (Harmonic's Aristotle in Lean). | [S] Quanta 2026-08, Gil Kalai's blog |
| Petersen colouring conjecture counterexamples, eternal domination, polynomial Hirsch (claims, 2026) | graph theory / polyhedra | Model-generated; several claims weakly sourced. | [S] arXiv:2608.10028, Wikipedia list |

Common pattern: (i) a **cheap, exact, automated evaluator**; (ii) **search or generation**
steered by (iii) **theory that shrinks the search space**; (iv) **independent
verification** (fresh referee, exact certificate, or Lean); (v) humans digest and generalise.
The Goemans paper says it most clearly. Blind enumeration was hopeless; the AI's
contribution sat "between blind enumeration and a theory-guided construction".

## 2. How these methods map onto this project

| Method | Already done here | Next step it suggests |
|---|---|---|
| Theory-guided search (Goemans) | Lemma 2.4 reduces "exists perfect G" to affine spanning of an explicit 0/1 point set, which makes r(A) exactly computable. | Same pattern for *minimal* obstructions: reduce "G minimally non-box-perfect" to a statement about faces through the t-vertices. |
| Exact certificates (count-ex-machina) | Every counterexample/extension re-verified in exact arithmetic; explicit fractional vertices of k·STAB ∩ box. | Package A⋆ (m = 8), Σ_m and the 𝓡-freeness argument as certificate scripts. |
| Graffiti / AutoGraphForge conjecturing | Ran it: `code/conjecturing.py` over all classes m ≤ 8. **No formula max(3, inv + c) with ≤ 2 invariants fits r⁺.** Observation: r⁺ > max(3, w_max − 1) only when two maximum-weight rows cover all columns. | Larger invariant set (column side, transposes, heavy-row hypergraph), and a larger dataset (needs m = 9, 10). |
| PatternBoost / AlphaEvolve (search for constructions) | Exhaustive enumeration stops at m = 8 (11 min); m = 9 was not feasible here. | Local search over mnTU matrices of size 9–14, scored by the **exact** r-solver, maximising r⁺ − (w_max − 1); or search for minimal non-box-perfect graphs outside known families, scored by `boxperfect.py`. Keep the evaluator exact (AlphaEvolve's verifier-exploit warning). |
| Fresh-context referee (Rethlas / OSVerify) | Self-review only; one of my conjectures was refuted by my own m = 8 computation. | Have an independent agent with fresh context referee the proofs (Theorems 3.1, 4.1–4.5, the 𝓡-freeness argument for Σ_m). Not done: I don't spawn agents without being asked. |
| Lean formalisation (LeanMarathon, Aristotle) | Not done. | Finite claims are ideal targets: W's clique matrix is TU; A⋆ has r = 6; the 4×4 mnTU class is unique. |

## 3. Methods applied in this session (second pass)
* **Exhaustive generation + exact evaluator** (the AutoGraphForge refutation-dataset idea):
  a census of all connected graphs ≤ 8 vertices with an exact box-perfection test. It found
  9 minimal obstructions on 8 vertices, refuted the "unit-vector extension" refinement of
  DZZ's conjecture, and exhibited new obstruction types.
* **Theory-guided search** (Goemans-paper pattern): localisation to a fixed 7-vertex
  subgraph W turned "Σ_m is 𝓡-free for all m" into a single finite TU check.
* **Graffiti-style conjecturing** on r⁺: negative result (no simple formula).
* **Self-refutation**: two of my own conjectures (r⁺ = max(3, w_max − 1); the
  extension-graph refinement) were refuted by my own exhaustive computations.
