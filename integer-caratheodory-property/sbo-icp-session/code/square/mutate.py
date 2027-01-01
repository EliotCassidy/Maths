"""The checker should reject damaged certificates.  Dropping a redundant step leaves a valid proof, which it accepts.  Usage: python3 mutate.py CHECKER certificates.txt"""
import random, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

L = open(sys.argv[2]).read().split("\n")[:-1]
heads = [i for i, x in enumerate(L) if x[0] == "C"] + [len(L)]
rnd = random.Random(1)


def run(t):
    return subprocess.run([sys.argv[1]], input="\n".join(t) + "\n", capture_output=True, text=True).stdout


jobs = []
for kind in ("drop step", "blocking claim", "drop case"):
    for _ in range(12):
        t = L[:]
        if kind == "drop case":
            i = rnd.randrange(len(heads) - 1); del t[heads[i]:heads[i + 1]]
        elif kind == "drop step":
            i = rnd.choice([i for i, x in enumerate(L) if x[0] in "1S"]); del t[i]
        else:                                   # claim at once that the base point gives a forbidden triple
            i = rnd.choice([i for i in range(len(heads) - 1) if L[heads[i] + 1][0] == "S"])
            t[heads[i] + 1:heads[i + 1]] = ["0 B 0 0 0 " + " ".join("0" * len(L[heads[i]].split()[1]))]
        jobs.append((kind, t))
with ThreadPoolExecutor(4) as ex: res = list(ex.map(lambda j: (j[0], run(j[1])), jobs))
for kind in ("drop step", "blocking claim", "drop case"):
    r = [x for k, x in res if k == kind]
    print("damaged certificates,", kind + ":", sum("REJECTED" in x for x in r), "of", len(r), "rejected")
