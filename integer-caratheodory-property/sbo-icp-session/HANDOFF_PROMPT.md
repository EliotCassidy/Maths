# Handoff for Gijswijt–Regts Question 1

Work toward a proof or a counterexample for **all pairs of strongly base orderable matroids**. First search GitHub, arXiv and the literature for a result or method that changes the problem. Then pursue the highest-impact argument you find. The current recommendation is to **attack the full question directly** through the [degree-two splitting conjecture](subagents/allpairs_REPORT.md). The owner has asked to stop incremental work on special cases, so the four-exception case is paused.

## 1. Check the starting point

Use [EliotCassidy/Maths](https://github.com/EliotCassidy/Maths) on main. Read applicable AGENTS.md instructions. On the original machine the checkout is the nested Maths directory. Confirm the remote, branch and working tree, fetch main and inspect any newer commits. Fast-forward a clean, behind-only checkout. Preserve other work. [0e758f2](https://github.com/EliotCassidy/Maths/commit/0e758f2c85eace3b108cf779b239439d15479ae7) is the four-exception checkpoint. The pair-equation theorem follows it. Continue from the newest work.

~~~sh
timeout 5 git rev-parse --show-toplevel
timeout 5 git remote -v
timeout 5 git status -sb
timeout 30 git fetch origin main
timeout 5 git rev-list --left-right --count HEAD...origin/main
timeout 5 git log -8 --oneline origin/main
~~~

Read the [project proof guide](../README.md), [reports by topic](subagents/README.md), [literature notes](../LITERATURE.md) and [verification guide](../VERIFICATION.md). The [session history](README.md) and [notebook](split_saturation.md) preserve earlier attempts. The [previous handoff](https://github.com/EliotCassidy/Maths/blob/0e758f2/integer-caratheodory-property/sbo-icp-session/HANDOFF_PROMPT.md) is historical.

## 2. Keep the target precise

Read [Gijswijt and Regts, Question 1](https://www.math.ucdavis.edu/~deloera/TEACHING/READINGSEMINAR/PAPERS/gijswijt%2Bregts.pdf#page=9) and the [arXiv version](https://arxiv.org/abs/1004.4552). For $Q=B(M_1)\cap B(M_2)$, every $k\ge1$ and every $w\in kQ\cap\mathbb Z^E$, find distinct common bases $B_j$ and positive integers $m_j$ with

$$
\sum_j m_j=k,\qquad \sum_jm_j\chi^{B_j}=w,\qquad
\{(1,\chi^{B_j})\}_j\ \text{linearly independent over }\mathbb Q.
$$

Strong base orderability (SBO) means every two bases of a partner admit a bijection under which exchanging any subset with its image preserves both bases. The integer decomposition property (IDP) gives integral decompositions for SBO pairs. The missing condition is affine independence in **one nonnegative integral decomposition**. A weak unimodular cover (WUC) suffices and is stronger. Failure of WUC or of a selection rule alone cannot refute ICP. Question 2 on rooted arborescences is treated separately in [Corollary 1.1](../papers/branchings.pdf#page=2).

## 3. Search before choosing a proof strategy

Run a fresh search. Check recent preprints, revisions, citations of the original paper, and older work under different terminology. Inspect statements and proofs in full where possible. Record dates, stable URLs, theorem numbers or code paths, commit hashes for code you use, and the precise missing hypothesis for every promising lead. Add useful findings to [LITERATURE.md](../LITERATURE.md). Be explicit about inaccessible sources and abstract-only checks.

- **arXiv and journals.** Start with [integer Carathéodory and matroids](https://arxiv.org/search/?query=integer+Caratheodory+matroid&searchtype=all) and [strongly base orderable matroids](https://arxiv.org/search/?query=strongly+base+orderable&searchtype=all). Search also for free Hilbert covers, normal affine semigroups, common-base exchange, discrete convexity, integer fibres, signed-graphic matrices, bidirected flows, box-TDI systems, parity rounding and integer support bounds. Check what happens under intersection and projection.
- **GitHub.** Search [repositories](https://github.com/search?q=matroid+intersection&type=repositories) and [code](https://github.com/search?q=%22strongly+base+orderable%22&type=code). Follow implementation links from papers, including proof assistants, exact polyhedral tools and matroid libraries. Inspect the paired construction in [OpenAI’s math repository](https://github.com/openai/math), [4ti2](https://github.com/4ti2/4ti2), [Normaliz](https://github.com/Normaliz/Normaliz) and [UniTriSat](https://github.com/krhuang/UniTriSat) for transferable ideas. These were leads in previous searches. Check new work beyond them. Read unfamiliar code before running it.
- **Evaluate each lead.** State a candidate lemma in the repository’s notation. Does the source preserve both matroids, the exact aggregate, integrality, nonnegativity and independence? Identify the first unmet condition. Rank the best approaches by how much of the general question they would settle and how directly the missing step can be tested. Move from the search to a proof attempt in the same session.

## 4. Reconstruct the strongest current argument

Read the newest results, [shapes](subagents/shapes_REPORT.md), [zerorank](subagents/zerorank_REPORT.md), [square](subagents/square_REPORT.md), [adjacent](subagents/adjacent_REPORT.md), [twobase](subagents/twobase_REPORT.md), [onebase](subagents/onebase_REPORT.md) and [diamond](subagents/diamond_REPORT.md), with their replays [shapes](code/shapes/README.md), [zerorank](code/zerorank/README.md), [square](code/square/README.md), [adjacent](code/adjacent/README.md), [twobase](code/twobase/README.md), [onebase](code/onebase/README.md) and [diamond](code/diamond/README.md). Then start with [fourplane, §§1–6](subagents/fourplane_REPORT.md) and its [exact replay](code/fourplane/README.md). Independently check the lemmas you use. Follow the dependencies through [threefree](subagents/threefree_REPORT.md), [uniformtail](subagents/uniformtail_REPORT.md), [reserve](subagents/reserve_REPORT.md), [line](subagents/line_REPORT.md), [descent](subagents/descent_REPORT.md) and [seven](subagents/seven_REPORT.md). Keep the [four shared elements in the companion](subagents/joint_REPORT.md) distinct from four exceptional counts in a demand.

Write $r$ for the common rank and $r_i$ for the rank function of partner $i$. For degree $k$, element $e$ is exceptional when $\min(w_e,k-w_e)>3$. At most three exceptions are settled in every degree for intersections of two matroid base polytopes with IDP. With four exceptions $D$, on each outside element choose a bit of count at most three. Let $H$ be those where the chosen bit is absence. On the space

$$
K_0=\{(d,u):u_e=d\ (e\in H),\ u_e=0\ (e\notin H\cup D),\quad
u(D)=(r-|H|)d\}
$$

restrict **all** rank slacks $g_S(d,u)=d\,r_i(S)-u(S)$ from both partners with $g_S(k,w)\le3$. These are equations on changes. Never impose their vanishing on the original demand. Theorem 1 settles restriction rank at least two, a forced zero degree, and a single exceptional coordinate determined by degree.

The single pair equation is [settled](subagents/square_REPORT.md), with computer assistance. Its [three rules](subagents/square_REPORT.md#2-three-rules) and certificates were [audited](subagents/square_REPORT.md#6-audit) by their author. An outside check of these and of the [reduction](subagents/twobase_REPORT.md) is still wanted. Every step so far uses IDP and the two rank systems only. Record the first place where strong base orderability itself is needed.

**Before any direction.** Search [REFUTED.md](../REFUTED.md) and the reports for the statement you want to prove, conjecture or test. Record each new lemma, theorem and refutation in the repository, with refutations also in that list.

**First target — the full question.** Rounding each point along two laminar families [would suffice](subagents/rounding_REPORT.md), but [fails](subagents/onefamily_REPORT.md) for $P_7$ against a gammoid. Larger cells need [nodes of unbounded size](subagents/cells_REPORT.md). A smallest failure is primitive at one point on both sides: use this, and restrict searches to such pairs. Include partners with parallel elements in every search. Earlier approach: read [all pairs at once](subagents/allpairs_REPORT.md). Conjecture: for an intersection of two matroid base polytopes, splitting of the lattice points of $2Q$ gives a weak unimodular cover. Excluding $M(K_4)$ minors is not enough for IDP. Exchanging at most two vertices of a simplex need not lower its index. The [bad level](subagents/level_REPORT.md) decreases when a split $\tfrac12(v_1+\dots+v_4)=a+b$ is inserted and the weight is concentrated on the four vertices. This gives a hand-proved bound $1/5$, or $2/11$ with splitting in degree three. The first unmet condition is the case where some of these vertices are light. There IDP alone fails, by C10P. If one common base $v$ has $x(v)\ge r-1$, the [exchange graphs](subagents/local_REPORT.md) settle all cases with at most three exchanges. Next replace a reducible cycle of four exchanges by its two parts, and then treat points with no heavy base. Conjecture: three exchanges always lower the bad level. Two do not. A counterexample search should use the [solver](code/allpairs/README.md) with points near such half-sums, at $n\ge9$ and rank and corank at least four.

**Paused — zero restriction rank.** One route is to repeat the pair case with $K=K_0$ of dimension four. The [first step](subagents/zerorank_REPORT.md) extends the [outside projection lemma](subagents/twobase_REPORT.md) except when a four-dimensional region misses a parity class. The slices of such a region are classified. The [shapes of three or four groups](subagents/shapes_REPORT.md) that miss a class are listed too. The first unmet condition is an analogue of [Lemma 3 of the pair case](subagents/diamond_REPORT.md#3-opposite-degrees) for the flat ends with opposite degrees, and then the analysis of parity steps for the box and the cross. A proof must use that the group differences meet the span of the outside columns, since without this there are local obstructions. Sampling found none with it. After that the rules T, B, F and the certificate search may apply to the vertices of a hypersimplex in place of the square. Other ideas follow. All restricted slacks vanish identically. Degree is now free. Try to coordinate adjacent degrees using the fixed-degree parallelepiped lemma, or bypass degree rounding by [Lemma 4 and Theorem 5](subagents/fourplane_REPORT.md#6-a-second-approach-via-coordinate-splits). At an integral split $y$ on an exception, reduce both the attainable split differences and the full lattice of the minimal face direction space modulo two. Theorem 5 covers trivial intersection in every local dimension. For a segment, failure requires exactly two interior integral splits and each varying low count must be three, distributed as one and two. Try to force a better choice of split or handle a nonzero common parity directly. The recorded finite tests have limited local dimension. Seek exact higher-dimensional examples.

**General routes worth comparing.** [Theorem 15](subagents/nodecube_REPORT.md) reduces the general problem to a single rank-$m$ SBO matroid on $2m$ elements against a partition into $m$ pairs when all points are tested. [Fixed-demand exchanges](subagents/defect_REPORT.md) give the two face lattices separately. [Theorem 60](subagents/defects_REPORT.md) exposes the unrestricted zero-cost face. Check [KF-P](subagents/nine_REPORT.md) and [Theorem 54](subagents/transfer_REPORT.md) before assuming a single removable base or a bounded-dimensional transfer. Keep the JT network branch frozen at Theorem KE and avoid further rank-three case splits. Prioritise a general mechanism over another bounded census.

## 5. Verify the claim adversarially

- Distinguish **PROVED**, **COMPUTER-ASSISTED**, **EXACT** for a specified instance, **SAMPLING**, **HEURISTIC** and **CONJECTURE**. These are internal research results. Check every hypothesis, zero case, dualisation, divisibility step and termination argument. Audit whether signed exchanges preserve a feasible nonnegative remainder. Distinguish a saturated lattice from the span of a chosen generating list.
- Use integer or rational arithmetic for every certificate. Numerical software may propose candidates. Reconstruct the input, ranks and supports independently. Include the [opposite-pair control](code/peel2/k4.in), which fails IDP and is outside SBO, and [C10P](subagents/alln_REPORT.md), which has IDP and fails ICP outside the matroid chart. Explain exactly where each control is excluded.
- For a genuine counterexample use **two independent exact programs with no shared code**. Each must verify the two matroids and all required strong orderings, reconstruct all common bases, certify $w\in kQ$, and rule out every nonnegative integral decomposition with affinely independent support. Check the [degree](../higher/README.md), [ground size](../matroids/eight_elements.md), [rank](../matroids/rank_three.md) and [face dimension](subagents/alln_REPORT.md) results before searching. A conflict with an earlier theorem must be investigated.
- Run the [three-exception](code/threefree/README.md) and [four-exception](code/fourplane/README.md) replays plus the affected dependencies and new tests. Compare exact outputs against the committed files. Use timeouts, assertions enabled, temporary build directories and documented tool versions. Keep exploratory failures separate from proved facts.

## 6. Publish verified progress

Write a labelled proof and limitations in a new report under the [reports directory](subagents/README.md). Store replay code, commands and compact expected outputs in the matching [code directory](code/). Update the [report catalogue](subagents/README.md), [session index](README.md), [notebook](split_saturation.md), [research index](../RESEARCH_INDEX.md), [project proof guide](../README.md) and [repository overview](../../README.md). Keep the overview concise. If a manuscript changes, follow [the build and verification instructions](../VERIFICATION.md).

The owner authorises verified research updates to origin/main of EliotCassidy/Maths. Check the remote, review the staged diff and include only relevant changes. Exclude credentials, private paths, binaries and large scratch files. Never force-push. If main advanced, reconcile safely and rerun affected checks. Stage only the intended paths. Set `summary` to the precise verified result, then run

~~~sh
timeout 10 git diff --cached --stat
timeout 10 git diff --cached --check
timeout 20 git diff --cached
timeout 30 git commit -m "${summary:?Set the commit summary first}"
timeout 60 git push origin main
timeout 30 git ls-remote origin refs/heads/main
timeout 5 git rev-parse HEAD
timeout 5 git status -sb
~~~

Compare both hashes. Report the verified commit link, exact theorem, verification scope, limitations and the next unresolved step. If publication is blocked, retain a patch and explain the blocker. If no claim survives review, say so plainly and preserve the useful evidence.
