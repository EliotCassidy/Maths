# Agent prompt — the Gijswijt–Regts question and Conjecture N

Work toward the general SBO conjecture. Prioritize general proof mechanisms and substantial paper-level results. Read the [completion theorem](subagents/growth_REPORT.md), [standalone paper](../theory/completion.tex) and [checks](code/growth/README.md) first. Conjecture N, extending [Theorem 12](subagents/onenode_REPORT.md) to an SBO node of arbitrary size, remains open. Avoid further local parity bounds unless they lead to a size-independent argument. Keep the same exact-verification and GitHub publishing standards. Read the latest session index and commits before choosing the next step. The JT / q = 4 branch remains frozen at Theorem KE. Leave the hub, network and rank-three case analyses alone.

## 1. Final goal and success criteria

[Question 1 of Gijswijt and Regts (2012)](https://arxiv.org/abs/1004.4552) asks whether the common-base polytope Q = B(M₁) ∩ B(M₂) of any two strongly base orderable matroids on the same finite set has the integer Carathéodory property (ICP).

- **SBO** means that for any two bases A,B a bijection σ from A to B makes both (A−Z) ∪ σ(Z) and (B−σ(Z)) ∪ Z bases for every Z ⊆ A.
- **ICP** means that for every positive integer k and integral w ∈ kQ, there are affinely independent common bases vᵢ and positive integers mᵢ with Σmᵢ = k and Σmᵢvᵢ = w. Bases are incidence vectors.
- **IDP** drops affine independence. It is known for SBO pairs by Davies–McDiarmid. A **saturated simplex** has independent homogenized columns (1,vᵢ) such that whenever a rational combination of the columns has integral coordinates, every coefficient is integral. A **weak unimodular cover (WUC)** means every point lies in such a simplex. WUC implies ICP in all degrees. A triangulation is unnecessary.

**The general question remains open in this project.** A complete solution is a proof in all ranks and degrees or an explicit SBO pair and integral w ∈ kQ violating ICP, with two independent exact verifications. New partial theorems are valuable if they shrink the unresolved class. Failure of a removal rule, failure of WUC and failure of ICP are three different claims. Only the last disproves the conjecture.

## 2. Where everything lives

Use [EliotCassidy/Maths](https://github.com/EliotCassidy/Maths) on `main`. The starting point for the single-node work is [129d17d](https://github.com/EliotCassidy/Maths/commit/129d17d2ca3627cf2508fd3efa197c455bded911). Check the current HEAD and any newer work before starting. Never reset a newer checkout to that commit.

On the original workspace the Git root is the nested `Maths/` directory, **one level below the workspace**. Read any applicable `AGENTS.md` and confirm the Git root with `timeout 5 git rev-parse --show-toplevel` from inside the checkout. All paths below use Git root unless prefixed with P or S.

- **P** = `integer-caratheodory-property`. Read `P/README.md` for the status table, `P/LITERATURE.md` for sources, `P/higher/` for bounded degrees and `P/matroids/` for earlier proofs, particularly `eight_elements.md`, `eight/`, `rank_three.md` and `rank_four.md`.
- **S** = `P/sbo-icp-session`. [Session index](https://github.com/EliotCassidy/Maths/blob/main/integer-caratheodory-property/sbo-icp-session/README.md) is chronological. Read the latest sections as well as the opening. `S/split_saturation.md` is the mathematical notebook. `S/subagents/<name>_REPORT.md` contains complete arguments and limitations. `S/code/<name>/README.md` gives replay commands.

**Read first**, in this order, relative to S.

0. Start with `subagents/onenode_REPORT.md` and `code/onenode/README.md`. Read `subagents/coning_REPORT.md` §§2–3 on presentations, projection and induction, `weak_REPORT.md` §4, `multiweak_REPORT.md` §5 and `y8pair_REPORT.md` §1 in the same folder.
1. [nine_REPORT.md](https://github.com/EliotCassidy/Maths/blob/main/integer-caratheodory-property/sbo-icp-session/subagents/nine_REPORT.md) in `subagents/`, then `code/nine/README.md`, `run.py`, `cover.cpp` and `point.py` in that code directory.
2. `subagents/onesided_REPORT.md` §§2–4, especially Theorem 7. Then `subagents/ngam_REPORT.md` §§1–3 for product separations.
3. `subagents/alln_REPORT.md` §§1–3 for the dimension-six theorem, projection lemma, balanced splitting and four-base result.
4. `subagents/peel_REPORT.md` §2, `subagents/convt_REPORT.md` §3, `subagents/adaptive_REPORT.md` §§1–3 and `subagents/prefix_REPORT.md` §§1–2. These distinguish promising removal rules from disproved ones.
5. For alternative approaches read `subagents/marked_REPORT.md`, `histogram_REPORT.md`, `oct_REPORT.md`, `vconj_REPORT.md` and `bridge_REPORT.md` in the same folder. The older network results are indexed in S/README.md through `subagents/triple_REPORT.md` (KE).

## 3. What is already established

Treat repository proofs as internal research drafts. Recheck what you rely on. Do not claim external peer review.

| Status | Result and location |
|---|---|
| Published results | SBO pairs have IDP. Two gammoids have ICP by Gijswijt–Regts. A single gammoid partner does not settle the general case. |
| COMPUTER-ASSISTED | Project drafts prove ICP through degree 11 in arbitrary rank, in all degrees on at most eight elements, and in all degrees for rank or corank at most three. See P above. An ICP search should therefore prioritize k ≥ 12, n ≥ 9, rank and corank ≥ 4. |
| COMPUTER-ASSISTED | D6 gives WUC on every face of dimension ≤ 6 of a common-base polytope with IDP. The earlier saturation result I6 for denominators ≤ 6 is distinct from the degree-11 ICP result. See `alln` and `convt`. |
| PROVED | BD gives balanced equal-size splitting for SBO pairs. Lemma H restricts projected facet normals. B4 covers points in the convex hull of at most four common bases under the stated IDP hypothesis. See `alln`. |
| PROVED reductions | Theorem U reduces shared product separations. Theorems 3, 5 and 7 in `onesided` handle stressed-hyperplane relaxations, certain one-sided separations and necessary conditions for minimal failure. |
| Special classes | See S/README.md for paving and sparse-paving cases against partitions, Theorem R on two rank-three summands, J/J5/JF on state weights and marked elements, JA on pair G, and the conditional lift theorems JL through KE. None provides an arbitrary-rank result for the present core. |

A nontrivial product separation is a cut with both sides of size at least two such that at **each** level of the number chosen on one side, both projections recombine freely. A level split cuts a base polytope at an interior integer subset level into two matroid polytopes. Split-rigid means no such split has both halves SBO. Test 3-connectivity separately via r(X)+r(E−X)−r(E) ≥ min(2, |X|, |E−X|) on proper cuts.

Theorem 7 minimizes ground size and then the sum of the two base counts, separately for WUC and ICP. A minimal bad target avoids proper faces of either partner. Both partners must be split-rigid, with no product separation having three or more levels. Read the additional clone, free-element, truncation, tightening and one-sided restrictions there. **Theorem 7 does not prove that every minimal counterexample is 3-connected or has two non-gammoid partners.** Prioritize the genuinely 3-connected case with no product separation in either partner, dimension ≥ 7 and both partners non-gammoid, while keeping the wider logical gap explicit.

## 4. Exact frontier at KF

**COMPUTER-ASSISTED.** On nine elements only ranks four and five remain after the low-rank results. Complement both base families to reduce rank five to four. Among 52,092 3-connected rank-four SBO types, 2,714 survive removal of individual product separations and splits into SBO halves. Each has at least 82 bases out of 126 four-sets.

For two such types write a,b for the individual base counts and c for the number of common bases. KF gives WUC and hence ICP in every degree when **(a ≤ 91 and b ≤ 91) or c ≤ 55**. It covers 6,827,857 representatives after the specified symmetry reductions. Of these, 998,640 have both types in the certified non-gammoid triple 7, 9, 10. Every relative labelling of that triple is covered. These counts refer to pair representatives, not distinct intersection polytopes.

**The remaining KF range is max(a,b) ≥ 92 and c ≥ 56.** Classify non-gammoid witnesses first, and keep unknown cases separate. `code/peel2/nong.py` provides a sufficient certificate on a matroid or its dual. A negative search result proves nothing about gammoid status. The inequality c ≥ a+b−126 explains why the old 55 cutoff required types only through 99 bases. It does not justify discarding the other types now.

**PROVED with EXACT instance, KF-P.** Two copies of type 7, with the second relabelled by 013458267 in old-to-new order, have 67 common bases. At degree 24 the sum is (10,10,11,10,10,11,12,11,11). For every vertex v the first boundary face G reached by continuing the ray from v through the target has a lattice point in aff G congruent to v modulo 2 or 3. Every integral affine form vanishing on G takes a multiple of that modulus at v. This persists on an open set. Two vertices together give determinant −1 at the example and an eight-base saturated representation exists. Do not spend time trying to prove universal single-base removal.

**Other failed shortcuts.** The octahedron example rules out universal equality of state weights for two saturated simplices. V, the original Peel and T as stated were refuted. JF's pair G defeats a fixed small set of labels leaving matroid fibres, yet JA covers it. JP+ rules out a uniform bound on the number of representatives needed to exhaust one original coordinate state for arbitrary SBO pairs. Its construction has series pairs. It leaves unrestricted rank-slack recovery and the present 3-connected case open.

## 5. Beyond KF

- [KG](subagents/gcnine_REPORT.md) covers every relative labelling of any two members of a list of 1,404 rigid types, including all twelve smallest. The old 7 × 12 priority pair is covered. Of 52,092 types, 36,830 have covers by gammoid base polytopes.
- [Theorem C](subagents/coning_REPORT.md) permits arbitrarily many nodes with a recursive ray condition. Use the SBO version 𝒦ˢ of [Theorem 7](subagents/multiweak_REPORT.md). Its level zero consists of gammoids. Theorems 10 and 11 handle some combinations of weak nodes.
- **COMPUTER-ASSISTED** [Theorem 12](subagents/onenode_REPORT.md) allows one arbitrary SBO node on at most nine elements, or an SBO sparse paving node of rank or corank four of any size, with all other nodes in 𝒦ˢ. It includes pairs of any nine-element SBO type with a gammoid-covered partner. Two of the 52,092 types have gammoid covers despite defeating the pairwise test. The 10- and 11-element samples have different verification statuses. Check §4 before citing them.
- Nine-element pairs with both partners outside 𝒦ˢ and outside the previous ranges remain useful test cases. The 1,310 rigid types outside the KG list are not an exact list of open pairs.

## 6. Next work

Read [Theorems 15–17](subagents/nodecube_REPORT.md), [Theorems 18–20](subagents/pavingnode_REPORT.md), then [Theorem 21](subagents/mixedgap_REPORT.md) and [its replay](code/mixedgap/README.md). All extra gap conditions of Theorem 19 have been removed. One SBO node described by compatible bounds works among Proposition 17 partners. The proof starts at minimum blocking height and uses the matching of improving exchanges. Unrestricted Conjecture N is equivalent to WUC for all SBO pairs, even for one highly connected node against pairs.

Read [Theorems 23–24](subagents/clusters_REPORT.md), [Theorem 29](subagents/groups_REPORT.md) and [its replay](code/groups/README.md). Both rank-five cases are closed. Arbitrarily many nested pairs of sizes r−1 and r+1 or singleton special rows work with circuit-hyperplanes and compatibility between groups. The last pattern forces a pair of bases that cannot have a strong ordering in any compatible completion.

[Theorem 30](subagents/star_REPORT.md) and [its replay](code/star/README.md) handle one size r−1 circuit shared by many size r+1 hyperplanes, plus compatible circuit-hyperplanes, also dually. At minimum center slack, the identity (5) separates leaf blockers despite negative gaps. [Theorems 31–32](subagents/forest_REPORT.md) and [their replay](code/forest/README.md) handle two stars independently oriented, with compatibility across groups.

For the two-node branch read [Theorem 45](subagents/bothband_REPORT.md), [Theorem 48](subagents/widepaving_REPORT.md) and [Theorem 51](subagents/mixedpaving_REPORT.md) for conditional reductions on sparse paving and paving partners.

[Theorem 52](subagents/multistar_REPORT.md) and [its replay](code/multistar/README.md) close all three remaining cases of Theorem 32. Arbitrarily many forward and reverse stars now work at one SBO node with compatibility across groups among Proposition 17 partners. Read the general transfer lemma in §5. A coloop and loop of the relaxed matroid at g = 1 can force an entire family at g = 0. In the direct paired reduction that forced flip alone violates the old summand ranks.

Read [Lemmas 53 and 55 and Theorems 54 and 56](subagents/transfer_REPORT.md) and the [exact replay](code/transfer/README.md). Work with the edge cycles of the unrelaxed face. A universal step removing the minimum literal mass cannot require the chosen vertices to lie in a bounded-dimensional face, even with arbitrarily high connectivity and indecomposable common polytope. In the two-node proof, try to replace the bounded-distance argument for narrow minors, or extend the three-vertex coupling to positive-level partners. Theorem 56 still has a minor hypothesis.

Read [Theorems 57–58 and Proposition 59](subagents/sync_REPORT.md) and [the replay](code/sync/README.md). Both obstruction families of Theorem 54 now have WUC at every point. Theorem 57 synchronizes at most three rounded part counts per hidden block. At four counts it keeps the original variables using gammoid networks. Keep the intact-pair gap explicit, since a local common independence slab can contain the old common-base polytope as a face. For the unrestricted problem try to recover simultaneous choices directly on the original coordinates without assuming a padding construction.

Read [Theorems 60–64](subagents/defects_REPORT.md) and [the replay](code/defects/README.md). Theorem 60 reduces paired padding to a single affine count per block without a gammoid hypothesis. Theorem 61 permits different trees with the same leaf partition and allows proper cuts presented by 𝒦ˢ nodes. Theorem 63 forces two P7 cuts. The central open case is a single unrestricted intact pair. Its zero-cost face is the original common-base problem. Seek a way to split that face without assuming local covers, or extend the four-part step beyond 𝒦ˢ when the individual variables must be retained. Do not treat an obstruction to a particular representation as an ICP failure.

For the general paired reduction of Theorem 15, look for a replacement for the color argument without the cross-group gap condition. Test whether the two bases and six nonbases of the rank-four obstruction in Theorem 29 §6 can be forced without the row-size assumptions. Also read [Theorem 25 through Lemma 28](subagents/twonode_REPORT.md) on two exceptional nodes, especially the exchange rules for two arbitrary nodes. Keep WUC separate from the stronger demand for a single removable base. Check KF-P and the eight cases in `code/convt/instances/r14.json` before proposing a universal one-base rule.

Read [Theorems 65–66](subagents/seven_REPORT.md), [Theorem 68 through Proposition 70](subagents/descent_REPORT.md) and [Theorems 71–73](subagents/line_REPORT.md) with the [exact checks](code/line/README.md). Kernel dimension two is settled for affine ICP. With no common zero vertex, two closed components cannot sustain a failure in any dimension, but the replacement can produce a third. Continue with [Lemma 74 through Corollary 76](subagents/orbit_REPORT.md) and [the exact search](code/orbit/README.md). Without a common zero vertex, kernel dimension three now gives affine ICP through degree 18 or in every degree up to minimal face dimension 10. For binary forms the bounds are 19 and 11. Under Theorem 73’s three-exception hypotheses they are 22 and 14. The unrestricted degree bound remains eleven.

Seek a size-independent argument for a terminal strongly connected component of parity replacements. Every even selection must admit a successor there, and every state has a predecessor. The outside parity is fixed. Two-component states force the next selection, and the coefficient tests on three-component transitions constrain how the old double groups can split. In the zero-degree mass-15 case all surviving transitions preserve whole groups and tracking the three bit totals simultaneously finishes the proof. Try to prove a general obstruction to recurrence, including transitions that split groups. The common-zero case needs separate work. Surviving numerical signatures do not establish failure of ICP.

Read [Lemma 77 through Corollary 79](subagents/intact_REPORT.md) and [the replay](code/intact/README.md). In dimension three without common zero vertices an intact cycle on three groups now needs at least eleven distinct partition sums and five steps. A five-step return needs at least twelve individual selections. Seek a size-independent proof by testing integral partitions in convex hulls of options and coordinating the coefficient inequalities across states. The three-dimensional lattice generated by the options either preserves all parity colors or admits an integral half-point in a nonzero color. The latter still needs a witness forcing a triple. Do not assume a global two-coloring of each group’s options. The classification relative to one choice of the other pairs need not persist under a change of those pairs without further proof.

## Current research direction

The new paper proves regular unimodular triangulations for matroid-restricted $b$-branchings, and for common bases of a direct sum against the elongation to the same rank of a matroid of rank at most one per block. The numbers in this manuscript are separate from the chronological SBO reports. A promising general question is how to select a distribution of larger witnesses subject to the residual matroid rank bounds. Arbitrary distributions already fail in $U_{3,5}$. For a fixed independent witness $T$ in $M$, the rank loss on $S$ is $r_M(S)+|T|-r_M(S\cup T)$. Investigate whether one can coordinate these losses across layers with integral recovery. A proof for arbitrary pairs must confront the opposite-pair control. The general SBO conjecture remains open.

## 7. Verification and publishing requirements

- Label results **PROVED**, **COMPUTER-ASSISTED**, **EXACT** for a pair or point, **SAMPLING**, **CONJECTURE** or **HEURISTIC**. Supply full proofs, exact arithmetic and reproducible commands. Numerical tools may propose candidates. Verify every asserted certificate exactly. State gaps and failed attempts plainly.
- Prove SBO preservation or check exchange and every required strong ordering exactly. Respect both controls. M(K₄) × opposite pairs fails IDP and is outside SBO. C10P has IDP and fails ICP and WUC. Inspect `code/peel2/k4.in`, `code/nine/point.py` and `subagents/alln_REPORT.md`. A purported universal proof must identify where each control is excluded.
- An ICP counterexample requires **two exact programs with no shared code**. Each independently reconstructs all common bases, verifies both matroids and SBO, proves w ∈ kQ and exhaustively rules out integral decompositions with affinely independent support over all common bases. A failed triangulation, missing saturated simplex or blocked removal does not suffice.
- Set a timeout on every run. Limit parallel work to available cores. Stop only processes you started, by PID. Keep assertions enabled. Use Python 3.10+ and C++17 with 128-bit integers for KF. Some older tools also need NumPy, SciPy and Z3. Keep large files, build products, private paths and credentials out of Git. No binaries or files above 1 MB. Independently recheck any delegated result before using it.
- At each verified research checkpoint write `S/subagents/<name>_REPORT.md` with a labelled summary first and full proofs after it. Put code, a short replay README and compact outputs in `S/code/<name>/`. Update **all four** of `S/README.md`, `S/split_saturation.md`, `P/README.md` and the Git-root `README.md`. State the exact new theorem and what remains open.
- The owner authorizes publishing completed research checkpoints straight to `origin/main` on `EliotCassidy/Maths`. Verify the remote and branch first. Stage only relevant files, inspect the staged diff and run `timeout 10 git diff --cached --check`. Commit, run `timeout 60 git push origin main`, then compare `timeout 30 git ls-remote origin refs/heads/main` with `timeout 5 git rev-parse HEAD`. Check status. Never force-push or include unrelated changes. If blocked, report the exact blocker and provide a patch. Report the verified commit link to the owner.

**Begin now.** Check the checkout and newest results, state the mechanism you will test, and start the research. Keep the original question in view throughout.
