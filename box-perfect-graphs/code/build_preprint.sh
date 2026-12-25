#!/bin/sh
# Use --only-cached for an offline build with a populated Tectonic cache.
set -eu
cd "$(dirname "$0")/.."
d=$(mktemp -d)
echo "Build logs and test extraction in $d"
build() {
    tectonic --keep-intermediates --keep-logs "$@" main.tex
    if grep -E 'Warning:|Overfull|Underfull|Missing character' main.log; then
        echo "Check TeX diagnostics in $PWD/main.log" >&2
        exit 1
    fi
}
for paper in recognition extensions; do
    mkdir -p "$d/$paper/source/figures" "$d/$paper/test"
    cp "$paper/main.tex" "$paper/references.bib" "$d/$paper/source/"
    cp "$paper"/figures/*.tex "$d/$paper/source/figures/"
    (
        cd "$d/$paper/source"
        build "$@"
        zip -X ../arxiv.zip main.tex references.bib main.bbl figures/*.tex
    )
    (
        cd "$d/$paper/test"
        unzip -q ../arxiv.zip
        build "$@"
        cmp main.bbl ../source/main.bbl
        cmp main.aux ../source/main.aux
    )
done
for paper in recognition extensions; do
    cp "$d/$paper/source/main.bbl" "$paper/"
    cp "$d/$paper/source/main.pdf" "$paper/$paper.pdf"
    cp "$d/$paper/arxiv.zip" "$paper/$paper-arxiv.zip"
done
