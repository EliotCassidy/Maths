# Box-perfect graphs

Eliot Cassidy · Université Paris Dauphine–PSL

Two standalone preprints for discussion. Start with the **[recognition paper](recognition/recognition.pdf)** for the Cameron–Edmonds question. The [companion](extensions/extensions.pdf) asks which minimal obstructions can be built from matrices.

| Preprint | Read | Source | arXiv files |
|---|---|---|---|
| Characterisation and recognition complexity of box-perfect graphs | [PDF · 27 pages](recognition/recognition.pdf) | [LaTeX](recognition/main.tex) | [ZIP](recognition/recognition-arxiv.zip) |
| Unit extensions and minimal obstructions to box-perfection | [PDF · 23 pages](extensions/extensions.pdf) | [LaTeX](extensions/main.tex) | [ZIP](extensions/extensions-arxiv.zip) |

## What to read first

**Recognition.** Theorem A answers a forbidden-configuration formulation of the characterisation problem attributed to Cameron and Edmonds (1982). Its certificates use cliques, marked vertices and stable sets, together with odd holes and odd antiholes for imperfect graphs. Theorem 3.5 characterises minimality by the vertices forced into stable transversals. Sections 4 and 5 specialise the characterisation to chordal and $K_4$-free perfect graphs. Recognition is polynomial on chordal graphs and coNP-complete on weakly chordal graphs. Among $K_4$-free perfect graphs, at most three triangles guarantee box-perfection, while recognition with exactly four is coNP-complete (Theorem 7.1). The minimality criterion can require testing exponentially many pairs.

**Extensions.** Which sets of distinct unit columns can be added to a binary minimally non-TU matrix so that the resulting rows define a face of a perfect graph’s stable-set polytope? Theorem 5.9 characterises every nonempty feasible set by the affine span of the uncovered rows of packings. Every superset is feasible. One can require the displayed rows to be exactly the tight maximal cliques, possibly by changing the host graph. The empty set behaves differently.

For an odd cycle, count the distances in edge positions between consecutive selected edges, including the return to the first edge. **At least three distances must be odd, and this suffices** (Theorem 5.10). Corollary 5.11 tests a prescribed nonempty set in linear time in cyclic order and in polynomial time in general. Theorem 3.4 reduces any feasible set of four units to a feasible triple, so neither minimum can be four.

Theorem 6.4 gives two infinite families of minimal obstructions. An optimal extension can still contain a smaller obstruction (Proposition 6.5). The ten-vertex graph $J$ in Theorem 7.2 refutes the proposed generation rule with a bad-face condition on splits.

## Open questions

- Is recognition still coNP-hard on $K_4$-free perfect graphs of bounded maximum degree?
- Can minimal obstructions be generated without testing every admissible pair? Does the proposed generation rule hold with unrestricted splits?
- Can the minimum positive number $r^+(A)$ of unit columns be computed in polynomial time?
- Do the maximum-weight rows at fixed order determine $r^+$? For maximum row weight $w$, is $r^+ \le w+1$ always, with $r^+=\max(3,w-1)$ at odd orders?
- For which matrices does every optimal positive extension give a minimal obstruction?

Section 8 of each paper gives the precise questions.

## Verification

[Download the verification bundle](replication/box-perfect-replication.zip) · [Run the checks](replication/README.md) · [Search logs and earlier experiments](REPLICATION.md)

The bundle includes the original check programs, test inputs, logs and a SHA-256 manifest. The [MIT licence](code/LICENSE) applies to original code only. Both preprints cite the same [fixed snapshot](https://github.com/EliotCassidy/Maths/tree/33b48a8fab31cbb7b2ebf8d523b46edff7eeec2f/box-perfect-graphs/replication).

## Building the preprints

From this directory, with Tectonic, zip and unzip installed, run

```sh
sh code/build_preprint.sh
```

With a populated Tectonic cache, append `--only-cached` for offline use. The script builds each PDF, packages the TeX, figures, bibliography and generated BBL, then rebuilds from an empty directory and compares references. It updates the deliverables only after both archives pass.

Each paper can also be built on its own by extracting its ZIP and running `tectonic main.tex` in the extracted directory.

## Revision history

The [latest revision](audit/positive-feasibility.md) records the new proofs, attributions and finite checks. The [previous revision](audit/post-split.md) covers the interval theorem and earlier corrections. The [split note](audit/second-round.md) maps the previous manuscript to the two papers and explains the scope of the claims. The reviews in this repository are internal and AI-assisted. The preprints await independent review. Earlier [working notes](notes/) and [literature files](papers/) are separate from the distribution archives.
