# Verification for the two preprints

[Proof guide and papers](README.md) · [Research archive](RESEARCH_INDEX.md) · [Checks for exceptional elements](#checks-for-exceptional-elements)

## Rebuild both PDFs

From this directory, with Tectonic, zip, unzip and GNU timeout installed, run

```sh
timeout 250 sh build-papers.sh
```

To rebuild one preprint, run `timeout 150 sh build-papers.sh branchings` or `timeout 150 sh build-papers.sh common-bases`. Both builds reject TeX warnings and box errors in the final log.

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
cd ../companion
timeout 15 python3 -B local.py > "$out/companion"
timeout 300 python3 -B audit.py >> "$out/companion"
timeout 5 diff -u results.txt "$out/companion"
cd ../whole
timeout 90 python3 -B check.py > "$out/whole"
timeout 90 python3 -B middle.py >> "$out/whole"
timeout 5 diff -u results.txt "$out/whole"
cd ../joint
timeout 30 python3 -B rows.py > "$out/joint"
timeout 90 python3 -B faces.py >> "$out/joint"
timeout 5 diff -u results.txt "$out/joint"
cd ../line
timeout 30 c++ -O3 -std=c++17 ../ngam/sbo.cpp -o "$out/sbo"
timeout 90 python3 -B replay.py "$out/sbo" > "$out/controls"
timeout 5 diff -u results.txt "$out/controls"
```

## Proofs and supplementary calculations

Both current papers have proofs independent of computation. Sections 9–11 of the companion replace the finite determinant calculation. See the [proof and audit](sbo-icp-session/subagents/joint_REPORT.md).

| Source | Scope |
|---|---|
| [Independent enumeration](sbo-icp-session/code/publication/README.md) | Supplementary. Reconstructs decorated columns from scratch, tests lower faces in two orders, compares the capacity theorem against all two-member packings on one multigraph and checks the layer allocation rule in three orders. See the [proof audit](sbo-icp-session/subagents/publication_REPORT.md). |
| [Branching checks](sbo-icp-session/code/growth/README.md) | Supplementary. Compare the rank and cut tests with direct enumeration and check all lower facets for four examples. |
| [Completion checks](sbo-icp-session/code/overlap/README.md) | Supplementary. Includes the original forest audit, the two-layer criterion, examples of the small-overlap triangulations and the two half triangles. |
| [Odd-cycle checks](sbo-icp-session/code/oddcycles/README.md) | Supplementary. Includes the two possible local exchange patterns in Theorem 8.2 and the main paper’s example with capacities. |
| [State removal](sbo-icp-session/code/whole/README.md) | Compares the removal formula against direct enumeration of bases and tests the switch lemma and earlier reductions. |
| [Six-symbol checks](sbo-icp-session/code/joint/README.md) | Checks the local rank inequalities on all four-element ranks and tests the projected matroid argument by exact enumeration. |
| [Four-element checker](sbo-icp-session/code/shared6/README.md) | Part of the earlier computer-assisted proof only. The verifier rebuilds the chain families and checks positivity, pivot closure and every required repair. |
| [Independent companion calculation](sbo-icp-session/code/companion/README.md) | Supplementary cross-check of the earlier finite proof. Regenerates the four-element ranks, templates, positive bases, pivots and repairs in Python using arbitrary-precision integers. See the [companion proof audit](sbo-icp-session/subagents/companion_REPORT.md). |
| [Earlier controls](sbo-icp-session/code/line/README.md) | The opposite-pair example fails integer decomposition. The ten-vertex lattice example distinguishes it from affine ICP. These serve as controls on the wider research project. |

The historical [four-element report](sbo-icp-session/subagents/shared6_REPORT.md) uses the numbering of [the original draft](https://github.com/EliotCassidy/Maths/blob/6046fc1/integer-caratheodory-property/theory/shared6.tex). The [preceding version](https://github.com/EliotCassidy/Maths/blob/f652a71/integer-caratheodory-property/theory/shared6.tex) and its [audit](sbo-icp-session/subagents/companion_REPORT.md) use Lemma 11.2 for the finite calculation. In the current text Lemma 9.2 is simultaneous removal, Lemma 10.1 is the switch, Lemma 11.1 classifies the tests and Lemma 11.2 treats complementary maxima. Theorem B and Corollary 12.1 keep their numbers.

## Checks for exceptional elements

The [three-exception theorem](sbo-icp-session/subagents/threefree_REPORT.md) and [four-exception criteria](sbo-icp-session/subagents/fourplane_REPORT.md) are separate research notes. Their hand proofs are supplemented by the following replays. Run from the project directory with the tools listed above.

```sh
set -eu
cd sbo-icp-session/code
out=$(timeout 5 mktemp -d)
timeout 30 c++ -O3 -std=c++17 ngam/sbo.cpp -o "$out/sbo"
for test in threefree fourplane
do
    (cd "$test" && timeout 60 python3 -B replay.py "$out/sbo") > "$out/$test"
    timeout 5 diff -u "$test/results.txt" "$out/$test"
done
```

The [pair-equation theorem](sbo-icp-session/subagents/diamond_REPORT.md) uses a finite enumeration as **part of its proof**. The [theorem for one annihilated base](sbo-icp-session/subagents/onebase_REPORT.md) relies on it, and its replay repeats the enumeration with separate code. The [reduction for two such bases](sbo-icp-session/subagents/twobase_REPORT.md) adds a second, smaller enumeration. The [theorem on adjacent bases](sbo-icp-session/subagents/adjacent_REPORT.md) is a hand proof based on that reduction, with a supplementary check. The [theorem for the whole pair case](sbo-icp-session/subagents/square_REPORT.md) uses 1,026 certificates, and [its checker](sbo-icp-session/code/square/check.cpp) is **part of the proof**. That replay also needs NumPy for the search. A second checker without shared code accepts the same certificates. In the [first step for zero restriction rank](sbo-icp-session/subagents/zerorank_REPORT.md), [slices.cpp](sbo-icp-session/code/zerorank/slices.cpp) is **part of the proof** and the searches for local obstructions are sampling. The [classification of shapes](sbo-icp-session/subagents/shapes_REPORT.md) uses three programs as **part of its proof**, and its replay takes about three minutes on four cores. Run from the project directory.

```sh
set -eu
cd sbo-icp-session/code/diamond
out=$(timeout 5 mktemp -d)
timeout 200 sh run.sh > "$out/diamond"
timeout 5 diff -u results.txt "$out/diamond"
cd ../onebase
timeout 400 sh run.sh > "$out/onebase"
timeout 5 diff -u results.txt "$out/onebase"
cd ../twobase
timeout 600 sh run.sh > "$out/twobase"
timeout 5 diff -u results.txt "$out/twobase"
cd ../adjacent
timeout 130 sh run.sh > "$out/adjacent"
timeout 5 diff -u results.txt "$out/adjacent"
cd ../square
timeout 900 sh run.sh > "$out/square"
timeout 5 diff -u results.txt "$out/square"
cd ../zerorank
timeout 900 sh run.sh > "$out/zerorank"
timeout 5 diff -u results.txt "$out/zerorank"
cd ../shapes
timeout 1500 sh run.sh > "$out/shapes"
timeout 5 diff -u results.txt "$out/shapes"
cd ../allpairs
timeout 300 sh run.sh > "$out/allpairs"
timeout 5 diff -u results.txt "$out/allpairs"
cd ../level
timeout 600 sh run.sh > "$out/level"
timeout 5 diff -u results.txt "$out/level"
cd ../local
timeout 120 sh run.sh > "$out/local"
timeout 5 diff -u results.txt "$out/local"
cd ../rounding
timeout 120 sh run.sh > "$out/rounding"
timeout 5 diff -u results.txt "$out/rounding"
cd ../onefamily
timeout 120 sh run.sh > "$out/onefamily"
timeout 5 diff -u results.txt "$out/onefamily"
cd ../cells
timeout 180 sh run.sh > "$out/cells"
timeout 5 diff -u results.txt "$out/cells"
```

[Pair-equation scope](sbo-icp-session/code/diamond/README.md) · [One annihilated base](sbo-icp-session/code/onebase/README.md) · [Two annihilated bases](sbo-icp-session/code/twobase/README.md) · [Adjacent bases](sbo-icp-session/code/adjacent/README.md) · [Whole pair case](sbo-icp-session/code/square/README.md) · [Zero restriction rank](sbo-icp-session/code/zerorank/README.md) · [Shapes](sbo-icp-session/code/shapes/README.md) · [All pairs at a point](sbo-icp-session/code/allpairs/README.md) and [Bad level](sbo-icp-session/code/level/README.md), which need `python-sat` · [Hardest search instances](sbo-icp-session/code/hunt/README.md) · [Points far from small faces](sbo-icp-session/code/deep/README.md) · [Points near a face](sbo-icp-session/code/nearface/README.md) · [Primitive cells](sbo-icp-session/code/cells/README.md), which also needs `python-sat` · [Near a common base](sbo-icp-session/code/local/README.md) · [Joint rounding](sbo-icp-session/code/rounding/README.md) · [Three-exception scope](sbo-icp-session/code/threefree/README.md) · [Four-exception scope](sbo-icp-session/code/fourplane/README.md) · [Earlier reduction](sbo-icp-session/code/uniformtail/README.md) · [Reserved layer](sbo-icp-session/code/reserve/README.md) · [Exchange lattices](sbo-icp-session/code/defect/README.md)

The four-exception replay enumerates bounded families and checks the quotient argument in binary coordinates. Its seven-element split examples have local dimension at most one. The proof of the split criterion in arbitrary dimension is in Theorem 5.
