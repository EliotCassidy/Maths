# Points near a common base

Replay for the [report](../../subagents/local_REPORT.md). Python standard library only, about ten seconds.

```sh
sh run.sh | diff - results.txt
```

* [peel.py](peel.py) peels random points in exact arithmetic and writes certificates. It is not a verifier.
* [check.py](check.py) shares no code with it. It checks basis exchange, the weights, the convex combination, saturation by integer elimination, and which sets are common bases.
* [limits.py](limits.py) certifies the two limits in [limits.json](limits.json). It also runs the $M(K_4)$ control and rejects altered certificates.
* [search.cpp](search.cpp) is the floating-point search on random digraphs. It is sampling, not verification, and is not part of the replay. Use `g++ -O3 -std=c++17`, with arguments least nodes, most nodes, seed, seconds.

`dig.cpp` is the adversarial search for the digraph conjecture, in floating point. It is not part of the replay. Each size $n$ was run as `g++ -O3 -std=c++17 dig.cpp -o dig && ./dig n 55 n`. It stops by time.

`symmetric.py` is the exact test for the [symmetric report](../../subagents/symmetric_REPORT.md), about three seconds: `python3 -B symmetric.py | diff - symmetric.txt`.
