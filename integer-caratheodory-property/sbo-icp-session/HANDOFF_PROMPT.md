# Task: settle the Gijswijt–Regts question for strongly base orderable matroid pairs

You are taking over a long research project in combinatorial optimisation. Act as a research mathematician and programmer. Everything you need is in a public GitHub repository, and this prompt gives the state of the work as of 26 December 2026.

## 1. The goal

A matroid M is **strongly base orderable (SBO)** if for any two bases A, B there is a bijection σ: A → B such that for every Z ⊆ A both (A − Z) ∪ σ(Z) and (B − σ(Z)) ∪ Z are bases.

Let M1, M2 be SBO matroids of equal rank on the same finite set E. Let Q = B(M1) ∩ B(M2), the polytope of common bases.

**Question (Gijswijt–Regts 2012, Question 1).** Does Q always have the integer Carathéodory property (ICP)? That is: for every k and every integral w ∈ kQ, is w a nonnegative integer combination, of total weight k, of affinely independent common bases?

**Finished means one of these:**
- a complete proof for all SBO pairs, every rank and every degree k; or
- one explicit SBO pair and one integral w ∈ kQ with no such decomposition, confirmed by two independent exact programs.

**Priority set by the project owner:** SBO pairs that include a **non-gammoid** matroid. This is the actual open core, because gammoid pairs are already solved. Don't lose time on unrelated things. New partial theorems are welcome if they shrink that core.

**Status: open.** There is no proof and no counterexample, and nothing found so far suggests that the answer is no.

## 2. Resources

- **Repository:** https://github.com/EliotCassidy/Maths, branch `main`. Clone it with `git clone https://github.com/EliotCassidy/Maths`.
- **Working folder:** `integer-caratheodory-property/sbo-icp-session/`, called `S` below.

| Where | What |
|---|---|
| `S/README.md` | short chronological summary of every result |
| `S/split_saturation.md` | the main notes: statements, proof ideas, refutations, what was checked and how |
| `S/subagents/*_REPORT.md` | full proofs and data, one report per investigation |
| `S/code/<name>/README.md` | commands that reproduce most reports (some older folders have none) |
| `S/code/verify_ssproof/` | independent checkers, written separately from the code they check |
| `../README.md`, `../LITERATURE.md` | wider project (earlier drafts, literature) |
| `../higher/`, `../matroids/` | earlier drafts: degree ≤ 11, dimension ≤ 5, rank ≤ 3, at most 8 elements |

**Read first, in this order:**
1. `S/subagents/onesided_REPORT.md` (all of it: the current frontier)
2. `S/subagents/ngam_REPORT.md` §1–3 (product separations, Theorem U)
3. `S/subagents/alln_REPORT.md` (dimension ≤ 6, balanced splits, Lemma H)
4. the last three sections of `S/split_saturation.md`
5. as needed: `convt_REPORT.md` (Property S′), `vconj_REPORT.md` (gammoid-covered matroids), `core_REPORT.md`, `bridge_REPORT.md`

**Papers:**
- Gijswijt, Regts, *Polyhedra with the integer Carathéodory property*, JCTB 102 (2012), https://arxiv.org/abs/1004.4552. Question 1 is the target. Theorem 6 (projections of totally unimodular polyhedra) and Theorem 11 (gammoid pairs) are the known cases.
- Davies, McDiarmid, *Disjoint common transversals and exchange structures* (1976): SBO pairs have the integer decomposition property.
- Bruns, Gubeladze, Henk, Martin, Weismantel, *A counterexample to an integer analogue of Carathéodory's theorem* (1999): the ten-vertex example.
- Backman, Liu, https://arxiv.org/abs/2309.10229: triangulations for a single matroid.

**Main tools:**
- `S/code/peel2/peelp.cpp`: exact decision, for one pair, whether a WUC exists at **all** points. Usage: `peelp 2000000000 0 1 < pair`, with a pair written as `n k1 B1.. k2 B2..` (bases as bit masks). Pass to the duals if the rank exceeds n/2.
- `S/code/peel2/allf.py`: the same decision with z3, no shared code, much slower.
- `S/code/ngam/sbo.cpp`: exact SBO test. `S/code/ngam/mlib.py`: matroid operations.
- `S/code/onesided/split.cpp`: product separations and level splits; `desc` descends to split-rigid matroids.
- `S/code/peel2/nong.py`: sufficient certificate for "not a gammoid".

## 3. Vocabulary

- **IDP:** every integral point of kQ is a sum of k common bases. It holds for all SBO pairs.
- **Saturated simplex:** affinely independent common bases v_i such that Σc_i(1,v_i) integral with rational c forces every c_i to be an integer.
- **WUC (weak unimodular cover):** every point of Q lies in a saturated simplex of common bases. A WUC implies ICP in every degree. All recent progress goes through a WUC.
- **Product separation E1 | E2 of M:** bases with the same |B ∩ E1| can swap their parts freely.
- **Level split:** a hyperplane x(S) = k that cuts B(M) into two matroid base polytopes. **Split-rigid:** no level split has two SBO halves.

## 4. What is settled

"Checked" means the hand proof was read line by line by a second AI session, or the computation was re-run or confirmed by separate code. **Nothing here has had outside peer review.** Re-verify whatever your argument depends on.

**General**
- Every face of dimension ≤ 6 has a WUC, for every SBO pair in any rank (Theorem D6, computer-assisted, two independent checkers). **A counterexample needs a face of dimension ≥ 7.**
- If Np is integral for some N ≤ 6, or p is a combination of at most 4 common bases, p lies in a saturated simplex.
- Balanced splitting (Theorem BD): integral points of dqQ split into q points of dQ whose entries differ by at most 1.
- Lemma H: the facet normals of projected faces, as stated in `alln_REPORT.md`, have entries 0, ±1.
- Earlier drafts in the repo, not re-checked in this session: ICP in degree ≤ 11 for all SBO pairs, and in every degree on at most 8 elements.

**Settled classes (ICP in every degree)**
- gammoid pairs, and pairs of gammoid-covered matroids;
- rank ≤ 3 or corank ≤ 3; AG(2,3) with any rank-3 matroid on its points;
- paving SBO × capacity-1 partition; sparse paving SBO × any partition matroid;
- SBO of corank ≤ 6 × capacity-1 partition;
- common truncations of sums of AG(2,3) pairs, one P7 pair, 40 hard rank-4 pairs and gammoids (Theorem U5);
- 2-sum trees and truncated sums of AG(2,3), small SBO matroids and gammoids × capacity-1 partitions with at most two blocks crossing each separation (Theorem 8).

**Reductions**
- Theorem U: a product separation common to both matroids reduces the pair to smaller SBO pairs.
- Theorem 5: the separation is needed in M1 only, if M2 is a direct sum whose crossing summands respect it and at most two cross. More may cross if the level is extreme.
- Theorem 3: relaxing a circuit-hyperplane, or a hyperplane whose r-subsets are all circuits, keeps WUC and ICP against **any** partner.

**Theorem 7: a smallest SBO counterexample** (|E| minimal, then the number of bases) has all these properties:
- its bad point lies in no proper face of either base polytope;
- both matroids are split-rigid;
- every product separation of either matroid is a direct sum or a 2-sum;
- clones are only parallel or in series;
- up to small exceptions there is no free or cofree element, and neither matroid is a truncation of an SBO matroid;
- against a capacity-1 partition matroid, every product separation of the other matroid with both sides ≥ 3 is crossed by at least three blocks.

**Search evidence:** of 232 pairs with both matroids split-rigid, no common separation, a certified non-gammoid and dimension 7–12, 222 have a WUC at all points (one program). Ten timed out and are undecided.

**Still running when this was written:** a second run, with the same program, of the 8,924 exact proofs behind Theorem 8 and these 222 pairs. The onesided section of `S/split_saturation.md` says whether it has finished. If it still says "in progress", those proofs have been run once, by the agent that produced them.

## 5. What is refuted (do not revive)

- **Conjecture V** (one-element split containment), **Conjecture Peel** (two simple peeling rules) and **Conjecture T** (remove two bases, smallest slack). The counterexamples include pairs where ICP is a theorem, so they say little about ICP itself.
- **"IDP is enough" for 0/1 polytopes in general.** The ten-vertex polytope has IDP and fails ICP at degree 20. A proof must use matroid or SBO structure beyond IDP.
- **Replacing the far side by a uniform matroid** when three or more blocks cross: false for general matroids (8 elements, not SBO).
- **Exchanging along the SBO bijections of only two bases at a time** does not close the star relation 2a+b+c+d+e = 3(u1+u2). An argument would have to combine three or more bases.

## 6. The open core, and where to push

**Gap 1: three crossing blocks.** M1 is a 2-sum along E1 | E2, and M2 is a partition matroid with t = 3 crossing blocks. The fractional parts of the block levels sum to s with 1 < s < 2. The six possible states form an octahedron (100+011 = 010+101 = 001+110), so the two sides may weight them differently. Lemma 6 shows that the sets of possible weights on the two sides always intersect. **Missing:** saturated simplices on both sides with the *same* state weights, or a gluing that tolerates different weights. One idea: show that each side's saturated simplices are connected through steps that change one vertex. Two connected sets that each touch all three sides of the triangle of weights must meet.

**Gap 2: split-rigid pairs with no product separation at all.** Nothing general is known. Useful questions:
- Which SBO matroids are split-rigid? Classify small ones. AG(2,3), AG(2,3) minus a point (ML) and P7 are examples.
- Is there a structure theorem, or a second kind of decomposition (3-sums, cuts by two hyperplanes, covers by overlapping cells)?
- Can the proof of Theorem 2 (at a vertex of a fibre, the face directions form a direct sum of lattices generated by e_a − e_b) be extended to two matroids by using SBO?

**Other open statements**
- **Conjecture C:** every common-base polytope with IDP has a WUC. It would settle everything. It is true in dimension ≤ 6.
- **Property S′** (`convt_REPORT.md`): two bases can always be removed with some slack. It implies a WUC, but it has only sampled support.
- **Conjecture M** (`onesided_REPORT.md` §8): a corrected reduction for t ≥ 3. Only its IDP analogue was sampled.
- **N = 7** and the star relation above.

**Suggested first steps** (your judgement comes first):
1. Test on small cases whether both sides in Gap 1 always have saturated simplices with equal state weights. Decide this exactly before trying to prove it.
2. If it holds, prove it for t = 3, then for general t. If it fails, study how ICP still holds in those cases.
3. In parallel, aim any counterexample search only at pairs that meet every condition of Theorem 7. Other pairs cannot be smallest counterexamples.

## 7. Standards

- **Exact arithmetic** for anything stated as a fact. Label every claim: PROVED (full hand proof), COMPUTER-ASSISTED, EXACT for a pair or point, SAMPLING, CONJECTURE or HEURISTIC. Never present sampling as proof.
- **Controls that every proof must respect:** M(K4) × opposite pairs is not SBO and has no WUC. The ten-vertex polytope C10P has IDP but no WUC. An argument that also covers one of them is wrong.
- **Check SBO exactly** for every matroid you use, unless you prove that the construction preserves it.
- **A claimed counterexample to ICP** needs two exact programs with no shared code. Both must check SBO, w ∈ kQ, and that no decomposition exists over **all** common bases.
- Keep apart the failure of a tool (S′, a peeling rule), of a WUC, and of ICP. Only the last one answers the question.
- Test a statement on small cases before investing in a proof. Report failed attempts and gaps plainly.
- If you use subagents, treat their reports as unverified until you have read the proofs and re-run the key computations.

## 8. Working practice

- Write each investigation to `S/subagents/<name>_REPORT.md`, with a labelled summary first and full proofs after it. Put its code in `S/code/<name>/` with a short README. Then update `S/README.md` and `S/split_saturation.md`.
- The owner wants a **push to GitHub at each checkpoint, straight to `main`**, not to a separate branch. If you have no write access, say so early and hand over a patch.
- Don't commit binaries or files over 1 MB. The repository is public, so keep private information out of it.
- Set a timeout on every run and use no more processes than you have cores. Stop only processes you started, by PID.
- Python needs numpy, scipy and z3-solver. The C++ tools need only g++ (C++17).

**Start** by reading the files listed in §2 and running one quick check, for example `python3 onesided_check.py 5 1` in `S/code/verify_ssproof`. Then tell the owner in a few sentences which gap you will attack first and why, and begin.
