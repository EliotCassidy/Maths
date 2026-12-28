# Several weak nodes

[Report and proofs](../../subagents/multiweak_REPORT.md).

| file | purpose |
|---|---|
| `exact.py` | exact checks: the swap example, and the linear programs of section 4 in fractions |
| `examples.txt` | the five systems of section 4, the last one is the control M(K4) |
| `cert.cpp` | random test of Conjecture J by integer dynamic programming |
| `slack.cpp` | floating-point search for systems with small ratio |
| `sum.txt` | three systems in which the slacks add up to exactly 4s (Theorem 6) |
| `lemma.cpp` | integer test of Theorem 6, any number of nodes on one side |
| `both.py` | independent integer test of Theorem 6, with nodes on one side or on both |
| `weak.types` | the 32 weak rank-three types on 8 and 9 points: points, number of lines, line masks |

`exact.py` and `both.py` share no code with the C++ programs or with each other.

```sh
w=$(mktemp -d)
timeout 10 python3 exact.py swap               # every choice of forbidden lines leaves a solution
timeout 120 python3 exact.py lp examples.txt   # 7/3, 5/2, 5/2, 3, control 1
timeout 120 python3 exact.py sum sum.txt       # 4, 4, 4
timeout 60 python3 both.py 11 40 &             # stops with an assertion if Theorem 6 is violated
c++ -O3 -std=c++17 lemma.cpp -o "$w/lemma"
timeout 60 "$w/lemma" weak.types 701 40 2 0 1 & # seed, seconds, nodes, rank-one nodes, linked start
timeout 60 "$w/lemma" weak.types 702 40 3 0 1 & # exit code 1 if Theorem 6 is violated
c++ -O3 -std=c++17 cert.cpp -o "$w/cert"
c++ -O3 -std=c++17 slack.cpp -o "$w/slack"
timeout 90 "$w/cert" weak.types 1 60 2 0 1 &   # seed, seconds, nodes, rank-one nodes, linked start
timeout 90 "$w/cert" weak.types 2 60 3 0 1 &   # exit code 1 if a system without certificate is found
timeout 90 "$w/slack" weak.types 3 60 2 0 1 | tail -1 &
wait
```

A system is written as `e E kind K | n N l L lines … blocks …`. Lines are bit masks of points, `blocks` gives the block of N₂ for each point, and `kind` is 1 if g = y_e and 0 if g = 1 − y_e. `U1` is a node of rank one.
