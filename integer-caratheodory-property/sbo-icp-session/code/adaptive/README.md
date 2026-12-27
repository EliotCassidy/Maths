# Adaptive coordinate proof for G

[Theorem JA and arithmetic audit](../../subagents/adaptive_REPORT.md). From this directory use Python 3.10+ and a C++17 compiler supporting signed 128-bit integers. Enable assertions in both languages. No solver library is needed. First run the [marked checks](../marked/README.md) to verify the matroids and the cyclic-flat input.

```sh
work=$(mktemp -d)
timeout 30 c++ -std=c++17 -O3 -Wall -Wextra cover.cpp -o "$work/cover"
timeout 20 python3 -B input.py > "$work/G"
timeout 600 "$work/cover" 1 13 0 1 < "$work/G" > "$work/out"
diff -u ordinary.txt "$work/out"
timeout 20 python3 -B input.py --reverse > "$work/R"
timeout 600 "$work/cover" 1 13 0 1 < "$work/R" > "$work/reverse"
diff -u reversed.txt "$work/reverse"
timeout 20 python3 -B example.py
```

All cover commands above should exit zero with every failure count zero. The degree-54 example should end with support 8 and index 1. For the negative control the following cover command **must exit 1** and report 12 failed domains at q = 6.

```sh
timeout 15 python3 -B input.py --graphic > "$work/K4"
timeout 15 "$work/cover" 1 6 0 1 < "$work/K4"
```

The arguments are the inclusive minimum and maximum numbers of varying coordinates, then a zero-based shard number and the number of shards. Use 0 1 for an unpartitioned run. The two logs were obtained by concatenating runs for 1–8 and separately 9, 10, 11, 12 and 13, each with 0 1. The input begins with ground size, rank, vertex count and bound count, followed by vertex masks and then pairs of subset masks and upper bounds. The input must describe exactly the convex hull of those vertices by the bounds, boxes and rank equation. The program itself does not test that premise. It is established for G in the report.
