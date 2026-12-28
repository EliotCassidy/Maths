# Agent prompt — settle the Gijswijt–Regts question after Theorem KF

You are taking over a research project in combinatorial optimization. Act as a research mathematician and programmer. **Keep going toward the general SBO conjecture. Try to remove Theorem KF’s base-count restrictions, starting with the remaining nine-element non-gammoid pairs. Keep the same exact-verification and GitHub publishing standards.**

Use nine elements to discover a proof mechanism that could work in arbitrary rank. If a better route to the general result emerges, follow it. The JT / q = 4 branch is frozen at Theorem KE. Leave the hub, network and rank-three case analyses alone. Work directly with common bases, faces, exchanges and their lattices. Start doing research after the initial checks. Do not stop at a plan.

## 1. Final goal and success criteria

[Question 1 of Gijswijt and Regts (2012)](https://arxiv.org/abs/1004.4552) asks whether the common-base polytope Q = B(M₁) ∩ B(M₂) of any two strongly base orderable matroids on the same finite set has the integer Carathéodory property (ICP).

- **SBO** means that for any two bases A,B a bijection σ from A to B makes both (A−Z) ∪ σ(Z) and (B−σ(Z)) ∪ Z bases for every Z ⊆ A.
- **ICP** means that for every positive integer k and integral w ∈ kQ, there are affinely independent common bases vᵢ and positive integers mᵢ with Σmᵢ = k and Σmᵢvᵢ = w. Bases are incidence vectors.
- **IDP** drops affine independence. It is known for SBO pairs by Davies–McDiarmid. A **saturated simplex** has independent homogenized columns (1,vᵢ) such that whenever a rational combination of the columns has integral coordinates, every coefficient is integral. A **weak unimodular cover (WUC)** means every point lies in such a simplex. WUC implies ICP in all degrees. A triangulation is unnecessary.

**The general question remains open in this project.** A complete solution is a proof in all ranks and degrees or an explicit SBO pair and integral w ∈ kQ violating ICP, with two independent exact verifications. New partial theorems are valuable if they shrink the unresolved class. Failure of a removal rule, failure of WUC and failure of ICP are three different claims. Only the last disproves the conjecture.

## 2. Where everything lives

Use [EliotCassidy/Maths](https://github.com/EliotCassidy/Maths) on `main`. The last verified research checkpoint for this prompt is [a017536](https://github.com/EliotCassidy/Maths/commit/a01753603a1859bd54ac4382321f189a9feac8a3). Check the current HEAD and any newer work before starting. Never reset a newer checkout to that commit.

On the original workspace the Git root is the nested `Maths/` directory, **one level below the workspace**. Read any applicable `AGENTS.md` and confirm the Git root with `timeout 5 git rev-parse --show-toplevel` from inside the checkout. All paths below use Git root unless prefixed with P or S.

- **P** = `integer-caratheodory-property`. Read `P/README.md` for the status table, `P/LITERATURE.md` for sources, `P/higher/` for bounded degrees and `P/matroids/` for earlier proofs, particularly `eight_elements.md`, `eight/`, `rank_three.md` and `rank_four.md`.
- **S** = `P/sbo-icp-session`. [Session index](https://github.com/EliotCassidy/Maths/blob/main/integer-caratheodory-property/sbo-icp-session/README.md) is chronological. Read the latest sections as well as the opening. `S/split_saturation.md` is the mathematical notebook. `S/subagents/<name>_REPORT.md` contains complete arguments and limitations. `S/code/<name>/README.md` gives replay commands.

**Read first**, in this order, relative to S.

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

## 5. Start with a concrete missing pair

Run from the Git root in a shell with `timeout`. The first two commands below the directory change check the point and the stored totals. Only a fresh replay proves the orbit results.

```sh
set -e
P=integer-caratheodory-property
S="$P/sbo-icp-session"
cd "$S/code/nine"
timeout 20 python3 -B point.py
timeout 10 python3 -B totals.py < results.txt
```

Expect height counts 50, 8, 9, support 8 and index 1. Then run the **Census and point** block of `code/nine/README.md` in the same directory. It creates a scratch directory named by the shell variable `w`, including `$w/core` and `$w/sbo`. Keep that shell or record the paths. The 2,714-type file is generated. `small.txt` stores just twelve types. Sort by increasing number of ones, then lexicographically, with zero-based indices. Bit i labels element i. The 126 positions correspond to four-element masks in increasing integer order.

**EXACT starting check.** Type 7 × type 12 in the identity labelling has 90 and 92 bases, 78 common bases and dimension eight. Both have a seven-point minor with five triples after contracting element 6 and restricting to {0,1,2,3,4,5,8}. These data are outside KF. This is a starting test, with no claim of an ICP failure. Verify it from the generated census.

```sh
PYTHONPATH=../peel2 timeout 30 python3 -B - "$w/core" "$w/sbo" <<'PY'
from pathlib import Path
import sys
import nong
from audit import bases, test
from mlib import affdim
L = sorted(Path(sys.argv[1]).read_text().split(), key=lambda s: (s.count('1'), s))
assert len(L) == 2714 and L[:12] == Path('small.txt').read_text().split()
A, B = (bases(L[i]) for i in (7, 12))
assert test(sys.argv[2], [A, B]) == [0, 0]
Q = sorted(set(A) & set(B))
assert (len(A), len(B), len(Q), affdim(Q, 9)) == (90, 92, 78, 8)
for M in (A, B):
    witness = nong.test(9, M)
    assert witness
    print(witness)
PY
```

**Critical implementation trap.** The old `run.py` selects 97 types, filters by a+b and expects 284 two-line records. Inside `cover.cpp`, the test `i1>=12 && countBits(A.bases&y)>55` skips exactly the new range for sorted pairs. For types 7 and 12 even the lower bound is 56, so a successful exit can mean **zero representatives tested**. Preserve KF as a regression fixture. In a new directory change both layers, assert positive expected counts on the new tests and audit symmetry and shard coverage. The input pair indices refer to the order in the file supplied to the executable.

## 6. Research direction, in order of leverage

1. **Get an exact baseline outside KF.** Cover all relative labellings of 7 × 12, then 12 × 12 and distinct certified types. Recheck the Theorem 7 conditions. Record which cases resist the cheap height test, which require target-dependent single removals and which require two or more bases. Save explicit rational hard points with complete input data. Distinguish tool timeouts from mathematical obstructions.
2. **Look for a general invariant explaining the hard points.** In dimension eight the D6 result leaves the relative interior and seven-dimensional facets. Use the actual tight rank rows and coordinate bounds of both partners. For p in its minimal face seek a decomposition p = Σ λᵢvᵢ + (1−Σ λᵢ)y, with positive coefficients of total less than one and y on a proper subface. Form the integer matrix G of all defining slacks vanishing at y, evaluated on the removed vertices. Full column rank and gcd one of maximal minors give integral recovery by Smith normal form. A unit determinant submatrix suffices, but a failed search for one does not rule out gcd one. See Rule k* and Lemma K in `peel_REPORT.md`.
3. **Try to prove a useful bound or reduction.** Test whether the KF-P congruences force a complementary second direction with primitive joint image. Allow rank rows from either side and arbitrary residual faces. A universal step using at most two vertices, if proved on all needed faces, would imply WUC. Unrestricted k* is already equivalent to WUC. If two fail, prove the exact scope of that failure, test three, and attempt a direct ICP decomposition. Seek a statement stable under passage to faces or prove how to handle the faces that leave the class.
4. **Scale by proving why cases can be grouped.** Try reusable certificates for equivalent face and slack data, symmetry orbits, or partner-independent sufficient conditions that eliminate many pairs at once. Prove any pruning or equivalence used. Avoid a blind loop over all type pairs and 9! labellings. Use counterexample-directed searches on the survivors. The long-term goal is an argument that survives increases in rank or a genuine ICP counterexample. An unrestricted KF would be a major intermediate theorem, still short of all nine-element SBO pairs and of the general conjecture.

Useful implementations under S/code include `nine/generate.cpp`, `nine/rigid.cpp`, `nine/audit.py`, `nine/cover.cpp`, `adaptive/cover.cpp` for integer feasibility and adaptive removal, `ngam/sbo.cpp` for exchange and strong orderings, `ngam/mlib.py` for ranks and lattice operations, `onesided/split.cpp` for cuts, and `peel2/peelp.cpp` and `peel2/allf.py` for earlier sufficient cover tests. Read their exact hypotheses. Do not treat an unsuccessful sufficient test as a decision against WUC. Pair files generally use `n k1 B1 ... k2 B1 ...` with integer base masks. The nine-element census uses the separate 126-character encoding above.

## 7. Verification and publishing requirements

- Label results **PROVED**, **COMPUTER-ASSISTED**, **EXACT** for a pair or point, **SAMPLING**, **CONJECTURE** or **HEURISTIC**. Supply full proofs, exact arithmetic and reproducible commands. Numerical tools may propose candidates. Verify every asserted certificate exactly. State gaps and failed attempts plainly.
- Prove SBO preservation or check exchange and every required strong ordering exactly. Respect both controls. M(K₄) × opposite pairs fails IDP and is outside SBO. C10P has IDP and fails ICP and WUC. Inspect `code/peel2/k4.in`, `code/nine/point.py` and `subagents/alln_REPORT.md`. A purported universal proof must identify where each control is excluded.
- An ICP counterexample requires **two exact programs with no shared code**. Each independently reconstructs all common bases, verifies both matroids and SBO, proves w ∈ kQ and exhaustively rules out integral decompositions with affinely independent support over all common bases. A failed triangulation, missing saturated simplex or blocked removal does not suffice.
- Set a timeout on every run. Limit parallel work to available cores. Stop only processes you started, by PID. Keep assertions enabled. Use Python 3.10+ and C++17 with 128-bit integers for KF. Some older tools also need NumPy, SciPy and Z3. Keep large files, build products, private paths and credentials out of Git. No binaries or files above 1 MB. Independently recheck any delegated result before using it.
- At each verified research checkpoint write `S/subagents/<name>_REPORT.md` with a labelled summary first and full proofs after it. Put code, a short replay README and compact outputs in `S/code/<name>/`. Update **all four** of `S/README.md`, `S/split_saturation.md`, `P/README.md` and the Git-root `README.md`. State the exact new theorem and what remains open.
- The owner authorizes publishing completed research checkpoints straight to `origin/main` on `EliotCassidy/Maths`. Verify the remote and branch first. Stage only relevant files, inspect the staged diff and run `timeout 10 git diff --cached --check`. Commit, run `timeout 60 git push origin main`, then compare `timeout 30 git ls-remote origin refs/heads/main` with `timeout 5 git rev-parse HEAD`. Check status. Never force-push or include unrelated changes. If blocked, report the exact blocker and provide a patch. Report the verified commit link to the owner.

**Begin now.** Check the checkout and the KF-P example, tell the owner briefly which general mechanism you will test, and proceed with the first uncovered family. Keep the original question in view throughout.
