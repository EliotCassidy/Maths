# Slabs in dimension seven

Code for the [report](../../subagents/slab7_REPORT.md). All arithmetic is exact. Provers and checkers share no code.

| File | Purpose |
|---|---|
| `slabcov.cpp` | Prover for the slab cases |
| `chkslab.cpp` | Checker for its certificates. It lists the cases itself and compares orbit sizes with the number of all pairs |
| `allcov.cpp` | Prover for all classes of simplices, a second proof of Theorem D6 |
| `chkall.cpp` | Checker for it |
| `merge.py` | Joins certificates of the same slabs |
| `tamper.py` | Damages a certificate. The checker must refuse |
| `spread.cpp` | Experiment on the growth of the proved part. It proves nothing |
| `d5.txt`, `d7.txt.gz`, `d7.log` | Certificates for dimensions five and seven (seven is **incomplete**), and the checker's output |

Replay, about two minutes on four threads:

```bash
g++ -O3 -std=c++17 -pthread -DD=7 chkslab.cpp -o chkslab7 && gunzip -k d7.txt.gz && ./chkslab7 4 d7.txt | diff - d7.log
g++ -O3 -std=c++17 -pthread -DD=5 chkslab.cpp -o chkslab5 && ./chkslab5 4 d5.txt && python3 tamper.py ./chkslab5 d5.txt
g++ -O3 -march=native -std=c++17 -pthread -DD=6 allcov.cpp -o allcov6 && ./allcov6 4 100 2 d6.txt
g++ -O3 -std=c++17 -pthread -DD=6 chkall.cpp -o chkall6 && ./chkall6 4 d6.txt
```

Certificate: `S m b h` opens a slab. `C`, the points of a simplex and a number of nodes open a tree. Each node is `0` for a covered leaf, or a type (1 sum of bases, 2 hyperplane, 5 height one), a label, the number of branches, and for each branch the number of new points, the points and the child. The last node is the root.
