# Box-perfect graphs

Eliot Cassidy · Université Paris Dauphine–PSL

Two standalone preprints for discussion. Start with the **[recognition paper](recognition/recognition.pdf)** for the Cameron–Edmonds question. The [companion](extensions/extensions.pdf) asks which minimal obstructions can be built from matrices.

| Preprint | Read | Source | arXiv files |
|---|---|---|---|
| Characterisation and recognition complexity of box-perfect graphs | [PDF · 26 pages](recognition/recognition.pdf) | [LaTeX](recognition/main.tex) | [ZIP](recognition/recognition-arxiv.zip) |
| Unit extensions and minimal obstructions to box-perfection | [PDF · 21 pages](extensions/extensions.pdf) | [LaTeX](extensions/main.tex) | [ZIP](extensions/extensions-arxiv.zip) |

## What to read first

**Recognition.** Theorem A answers a forbidden-configuration formulation of the characterisation problem attributed to Cameron and Edmonds (1982). Its certificates use cliques, marked vertices and stable sets, together with odd holes and odd antiholes for imperfect graphs. Theorem 3.5 characterises minimality by the vertices forced into stable transversals. Sections 4 and 5 specialise the characterisation to chordal and $K_4$-free perfect graphs. Recognition is polynomial on chordal graphs and coNP-complete on weakly chordal graphs. Among $K_4$-free perfect graphs, at most three triangles guarantee box-perfection, while recognition with exactly four is coNP-complete (Theorem 7.1). The minimality criterion can require testing exponentially many pairs.

**Extensions.** For a binary minimally non-totally unimodular matrix of order $m$, Theorem 3.4 shows that every feasible set of four distinct unit columns contains a feasible triple. Thus neither the unrestricted minimum $r(A)$ nor the positive minimum $r^+(A)$ can equal four. Theorem 5.9 shows that all sizes from $r^+(A)$ through $m$ occur. Theorem 6.4 gives two infinite families of minimal obstructions. Proposition 6.5 shows that even an optimal extension can contain a smaller obstruction. The ten-vertex graph $J$ in Theorem 7.2 refutes the proposed generation rule with a bad-face condition on splits.

## Open questions

- Is recognition still coNP-hard on $K_4$-free perfect graphs of bounded maximum degree?
- Can minimal obstructions be generated without testing every admissible pair? Does the proposed generation rule hold with unrestricted splits?
- Do the maximum-weight rows at fixed order determine $r^+$? For maximum row weight $w$, is $r^+ \le w+1$ always, with $r^+=\max(3,w-1)$ at odd orders?
- For which matrices does every optimal positive extension give a minimal obstruction?

Section 8 of each paper gives the precise questions.

## Verification

[Download the verification bundle](replication/box-perfect-replication.zip) · [Run the checks](replication/README.md) · [Search logs and earlier experiments](REPLICATION.md)

The bundle includes the original check programs, test inputs, logs and a SHA-256 manifest. The [MIT licence](code/LICENSE) applies to original code only. Both preprints cite the same [fixed snapshot](https://github.com/EliotCassidy/Maths/tree/013b637f77ba5224fdb1acbef2c4e7a9262d6ba4/box-perfect-graphs/replication).

## Building the preprints

From this directory, with Tectonic, zip and unzip installed, run

```sh
sh code/build_preprint.sh
```

With a populated Tectonic cache, append `--only-cached` for offline use. The script builds each PDF, packages the TeX, figures, bibliography and generated BBL, then rebuilds from an empty directory and compares references. It updates the deliverables only after both archives pass.

Each paper can also be built on its own by extracting its ZIP and running `tectonic main.tex` in the extracted directory.

## Revision history

The [latest revision](audit/post-split.md) records the new proofs, corrected hypotheses and finite checks. The [split note](audit/second-round.md) maps the previous manuscript to the two papers and explains the scope of the claims. The reviews in this repository are internal and AI-assisted. The preprints await independent review. Earlier [working notes](notes/) and [literature files](papers/) are separate from the distribution archives.
