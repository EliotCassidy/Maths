# Two cores on opposite sides

[Proof and example](../../subagents/facing_REPORT.md). For the 18-element example run from this directory with assertions enabled.

```sh
timeout 120 python3 -B connected.py
```

This uses ../ngam/mlib.py for exact base operations and rational dimension and ../oct/local.py for strong orderings. The fixed shuffle affects only the order of the exhaustive separation test. Expected counts are 288 transversal bases, 9264 bases per 2-sum, 5136 common bases, dimension 17, eight product separations each, none common, and unrestricted counts 1 through 5.

Use the [TN checks](../twonet/README.md) unchanged. To rerun the independent dimension-six checker, use a temporary directory with space for the expanded certificate and build.

```sh
cd ../alln
out=$(mktemp -d)
timeout 120 c++ -O3 -std=c++17 -DD=6 chk.cpp -o "$out/check" &&
timeout 60 gzip -dc cert/d6.txt.gz > "$out/d6" &&
timeout 2400 "$out/check" "$out/d6" 0 1
```

Expect 3913 classes, zero simplices left without proof and ACCEPTED.
