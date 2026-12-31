# Verification for the two preprints

[Back to the papers](README.md) · [Research archive](RESEARCH_INDEX.md)

## Rebuild both PDFs

From this directory, with Tectonic, zip, unzip and GNU timeout installed, run

```sh
timeout 250 sh build-papers.sh
```

To rebuild only the main preprint, run `timeout 150 sh build-papers.sh branchings`. The main build rejects TeX warnings and box errors in the final log.

[The build script](build-papers.sh) creates each source archive from a clean directory, unpacks it and compiles the unpacked copy. The main source is [completion.tex](theory/completion.tex). The companion is [overlap.tex](theory/overlap.tex) with [oddcycles.tex](theory/oddcycles.tex) and [shared6.tex](theory/shared6.tex). The latter two files are sections of the companion. Each archive uses the entry point `main.tex`. A populated Tectonic cache or network access for TeX dependencies is needed. The PDF metadata and typesetting can vary with the installed TeX bundle.

## Reproduce the checks

Use Python 3.10+ without optimization and a C++17 compiler with 128-bit integer support. Run from this directory. Leave assertions enabled. These commands create temporary output outside the checkout.

```sh
set -eu
cd sbo-icp-session/code
out=$(timeout 5 mktemp -d)
cd publication
timeout 120 python3 -B audit.py > "$out/publication"
timeout 5 diff -u results.txt "$out/publication"
cd ../growth
timeout 90 python3 -B replay.py > "$out/growth"
timeout 30 python3 -B packing.py >> "$out/growth"
timeout 5 diff -u results.txt "$out/growth"
cd ../overlap
timeout 90 python3 -B criterion.py > "$out/overlap"
timeout 30 python3 -B states.py >> "$out/overlap"
timeout 120 python3 -B lift.py >> "$out/overlap"
timeout 90 python3 -B blocks.py >> "$out/overlap"
timeout 120 python3 -B audit.py >> "$out/overlap"
timeout 5 diff -u results.txt "$out/overlap"
cd ../oddcycles
timeout 30 python3 -B check.py > "$out/cycles"
timeout 5 diff -u results.txt "$out/cycles"
cd ../shared6
timeout 960 sh run.sh > "$out/shared6"
timeout 5 diff -u results.txt "$out/shared6"
cd ../line
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$out/sbo"
timeout 90 python3 -B replay.py "$out/sbo" > "$out/controls"
timeout 5 diff -u results.txt "$out/controls"
```

## Which claims depend on computation?

| Source | Scope |
|---|---|
| [Independent enumeration](sbo-icp-session/code/publication/README.md) | Supplementary. Reconstructs decorated columns from scratch, tests lower faces in two orders, compares the capacity theorem against all two-member packings on one multigraph and checks the layer allocation rule in three orders. See the [proof audit](sbo-icp-session/subagents/publication_REPORT.md). |
| [Branching checks](sbo-icp-session/code/growth/README.md) | Supplementary. Compare the rank and cut tests with direct enumeration and check all lower facets for four examples. |
| [Completion checks](sbo-icp-session/code/overlap/README.md) | Supplementary. Includes the original forest audit, the two-layer criterion, examples of the small-overlap triangulations and the two half triangles. |
| [Odd-cycle checks](sbo-icp-session/code/oddcycles/README.md) | Supplementary. Includes the two possible local exchange patterns in Theorem 9 and the main paper’s example with capacities. |
| [Four-element checker](sbo-icp-session/code/shared6/README.md) | **Part of the proof.** Lemma 13 is used by Theorem 10 and Corollary 14 of the companion. The verifier rebuilds the chain families and checks positivity, pivot closure and every required repair. |
| [Earlier controls](sbo-icp-session/code/line/README.md) | The opposite-pair example fails integer decomposition. The ten-vertex lattice example distinguishes it from affine ICP. These serve as controls on the wider research project. |

The historical [four-element report](sbo-icp-session/subagents/shared6_REPORT.md) uses the numbering of [the original draft](https://github.com/EliotCassidy/Maths/blob/6046fc1/integer-caratheodory-property/theory/shared6.tex). The current companion uses Theorem 10, Lemmas 11–13 and Corollary 14 for the excluded-minor theorem, pairing reduction, blocking argument, finite calculation and block extension. The recovery step is now Lemma 8.
