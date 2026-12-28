#!/bin/sh
# mkcover.sh OUT: build the KF verifier without its cutoff of 55 common bases.
set -e
here=$(cd "$(dirname "$0")" && pwd)
old='if(i1>=12 \&\& countBits(A.bases\&y)>55) continue;'
test "$(grep -c "$old" "$here/../nine/cover.cpp")" = 1
sed -e "s/$old//" -e "s#\"../adaptive/cover.cpp\"#\"$here/../adaptive/cover.cpp\"#" "$here/../nine/cover.cpp" > "$1.cpp"
test "$(grep -c '>55' "$1.cpp")" = 0
c++ -O3 -std=c++17 "$1.cpp" -o "$1"
