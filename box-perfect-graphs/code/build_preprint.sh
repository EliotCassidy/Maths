#!/bin/sh
# Use --only-cached for an offline build with a populated Tectonic cache.
set -eu
cd "$(dirname "$0")/../paper"
d=$(mktemp -d)
echo "Build logs and test extraction in $d"
build() {
    tectonic --keep-intermediates --keep-logs "$@" main.tex
    if grep -E 'Warning:|Overfull|Underfull|Missing character' main.log; then
        echo "Check TeX diagnostics in $PWD/main.log" >&2
        exit 1
    fi
}
mkdir "$d/source" "$d/test"
cp main.tex references.bib "$d/source/"
mkdir "$d/source/figures"
cp figures/j.tex figures/contraction.tex figures/forks.tex "$d/source/figures/"
(
    cd "$d/source"
    build "$@"
    zip -X ../box-perfect-arxiv.zip main.tex references.bib main.bbl figures/*.tex
)
(
    cd "$d/test"
    unzip -q ../box-perfect-arxiv.zip
    build "$@"
    cmp main.bbl ../source/main.bbl
    cmp main.aux ../source/main.aux
)
cp "$d/source/main.pdf" "$d/source/main.bbl" "$d/box-perfect-arxiv.zip" .
