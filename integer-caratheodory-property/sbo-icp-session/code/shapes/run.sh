set -eu
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
g++ -O3 -std=c++17 -UNDEBUG ../zerorank/slices.cpp -o "$d/slices"
g++ -O3 -march=native -fopenmp -std=c++17 -UNDEBUG shapes.cpp -o "$d/shapes"
timeout 60 "$d/slices" 7 "$d/regions" > /dev/null
timeout 300 python3 -B slopes.py "$d/regions"
timeout 600 "$d/shapes" 3 0 12 "$d/three"
timeout 600 "$d/shapes" 4 1 12 "$d/four"
timeout 600 python3 -B families.py 12 "$d/four" "$d/three"
