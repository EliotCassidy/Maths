# Verification for Theorems JT and JT+

[Proof and limitations](../../subagents/lanes_REPORT.md). Run from this directory. Use Python 3.10+ and a C++17 compiler with signed 128-bit arithmetic for the earlier routing checks. Enable assertions. No solver library is required.

```sh
work=$(mktemp -d)
(cd ../routing && timeout 880 sh run.sh) > "$work/stars"
timeout 5 diff -u ../routing/cover.txt "$work/stars"
timeout 20 python3 -B ../routing/verify.py > "$work/seeds"
timeout 5 diff -u ../routing/expected.txt "$work/seeds"
timeout 810 sh run.sh > "$work/cover"
timeout 5 diff -u cover.txt "$work/cover"
timeout 30 python3 -B connector.py > "$work/connector"
timeout 5 diff -u connector.txt "$work/connector"
timeout 30 python3 -B ring.py > "$work/ring"
timeout 5 diff -u ring.txt "$work/ring"
```

All diffs should be empty. Temporary compiler outputs stay outside the repository.

- [Routing verification](../routing/README.md) checks the seeds, including SBO, non-gammoid minors, product and level tests, and the two star covers. The new six-state calculation uses the [JS hub data](../switch/hub.py) and checks each group directly against the two seed lists.
- [inputs.py](inputs.py) builds the 198 columns, enumerates all facets by exact double description, checks the opposite sums and verifies the half-integral example. The two orders reverse the columns before facet enumeration. For each input the first line gives dimension of the cone, column count and facet count. The columns and inward normals follow, one vector per line.
- [cover.cpp](cover.cpp) cones from vertices to opposite facets and certifies every resulting simplex by integer inversion or recursive replacements. See [the proof and arithmetic audit](../../subagents/lanes_REPORT.md#4-a-six-state-certificate-and-a-fractional-maximum). [run.sh](run.sh) expects success in both orders of the same program and exit 1 for both negative controls. The latter counts cover only the search up to rejection. [Expected log](cover.txt).
- [connector.py](connector.py) compares the maximum double mass, all intermediate integer masses and the tables at the maximum with exhaustive flow multisets. It discards dominated cut expressions by literal inclusion. [Expected log](connector.txt).
- [ring.py](ring.py) compares physical transfers with the transition count and all block outputs for one and two shared hubs. It uses the JS templates with the two advancing arcs changed. [Expected matrix and counts](ring.txt). The proof of descent does not enumerate split-rigid representatives.
