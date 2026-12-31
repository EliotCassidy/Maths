#!/bin/sh
# Run from integer-caratheodory-property. Each archive builds on its own.
set -eu
work=$(timeout 5 mktemp -d "${TMPDIR:-/tmp}/icp-papers.XXXXXXXX")
echo "Build directory $work"
timeout 5 mkdir -p papers
build_paper() {
    name=$1
    source=$2
    shift 2
    dir="$work/$name"
    timeout 5 mkdir -p "$dir/src" "$dir/build"
    timeout 5 cp "theory/$source.tex" "$dir/src/main.tex"
    for extra in "$@"; do
        timeout 5 cp "theory/$extra" "$dir/src/"
    done
    (cd "$dir/src" && timeout 5 zip -X -q "$dir/source.zip" main.tex "$@")
    (cd "$dir/build" && timeout 5 unzip -q "$dir/source.zip" &&
        timeout 100 tectonic --keep-logs main.tex)
    if timeout 5 grep -Ei 'undefined (references|citations)|multiply defined|overfull|^! ' "$dir/build/main.log"; then
        exit 1
    fi
    if [ "$name" = branchings ] && timeout 5 grep -Ei 'warning:|underfull|missing character' "$dir/build/main.log"; then
        exit 1
    fi
    timeout 5 cp "$dir/build/main.pdf" "papers/$name.pdf"
    timeout 5 cp "$dir/source.zip" "papers/$name-arxiv.zip"
}
case ${1:-all} in
    all|branchings|common-bases) ;;
    *) echo "Usage: sh build-papers.sh [all|branchings|common-bases]" >&2; exit 2 ;;
esac
if [ "${1:-all}" != common-bases ]; then
    build_paper branchings completion
fi
if [ "${1:-all}" != branchings ]; then
    build_paper common-bases overlap oddcycles.tex shared6.tex
fi
