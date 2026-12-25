# Box-perfect graphs

Eliot Cassidy · Université Paris Dauphine–PSL

Two standalone preprints for discussion. Start with the **[recognition paper](recognition/recognition.pdf)** for the Cameron–Edmonds question. The [companion](extensions/extensions.pdf) asks which minimal obstructions can be built from matrices.

| Preprint | Read | Source | arXiv files |
|---|---|---|---|
| Characterisation and recognition complexity of box-perfect graphs | [PDF · 26 pages](recognition/recognition.pdf) | [LaTeX](recognition/main.tex) | [ZIP](recognition/recognition-arxiv.zip) |
| Unit extensions and minimal obstructions to box-perfection | [PDF · 19 pages](extensions/extensions.pdf) | [LaTeX](extensions/main.tex) | [ZIP](extensions/extensions-arxiv.zip) |

## What to read first

**Recognition.** Theorem A gives short, graph-theoretic certificates of non-box-perfection. Theorem 3.5 characterises minimality by the vertices forced into stable transversals. Sections 4 and 5 specialise the characterisation to chordal and $K_4$-free perfect graphs. Recognition is polynomial on chordal graphs and coNP-complete on weakly chordal graphs. Among $K_4$-free perfect graphs, at most three triangles guarantee box-perfection, while recognition with exactly four is coNP-complete (Theorem 7.1). The bounded-degree question remains open.

**Extensions.** Sections 3–5 distinguish the minimum number of unit columns from the minimum positive number. Theorem 6.4 gives two infinite families of minimal obstructions. Proposition 6.5 shows that even an optimal extension can contain a smaller obstruction. The ten-vertex graph $J$ in Theorem 7.2 refutes the proposed generation rule with a bad-face condition on splits. The rule with unrestricted splits remains open.

## Verification

[Download the verification bundle](replication/box-perfect-replication.zip) · [Run the checks](replication/README.md) · [Search logs and earlier experiments](REPLICATION.md)

The bundle includes the original check programs, test inputs, logs and a SHA-256 manifest. The [MIT licence](code/LICENSE) applies to original code only. Both preprints cite the same [fixed snapshot](https://github.com/EliotCassidy/Maths/tree/16aebb76c7e49a9f7d24dd69202341dabcf4bbe9/box-perfect-graphs/replication).

## Building the preprints

From this directory, with Tectonic, zip and unzip installed, run

```sh
sh code/build_preprint.sh
```

With a populated Tectonic cache, append `--only-cached` for offline use. The script builds each PDF, packages the TeX, figures, bibliography and generated BBL, then rebuilds from an empty directory and compares references. It updates the deliverables only after both archives pass.

Each paper can also be built on its own by extracting its ZIP and running `tectonic main.tex` in the extracted directory.

## Revision history

The [revision note](audit/second-round.md) maps the previous manuscript to the two papers and explains the scope of the claims. The reviews in this repository are internal and AI-assisted. The preprints await independent review. Earlier [working notes](notes/) and [literature files](papers/) are separate from the distribution archives.
