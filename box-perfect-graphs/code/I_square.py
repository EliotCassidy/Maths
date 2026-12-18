import random, numpy as np, itertools
from k4f_lib import equimodular
rng=random.Random(1); found=0; tested=0
def reg(rows): return equimodular([list(r) for r in rows])
for it in range(200000):
    n=rng.randint(3,6)
    a,u,w=[np.array([rng.randint(-2,2) for _ in range(n)]) for _ in range(3)]
    if np.linalg.matrix_rank(np.array([a,u,w]))<3: continue
    if reg([a,u,w]): continue
    tested+=1
    if reg([a,u]) and reg([a+u,w]) and reg([a+w,u]) and reg([a,w]):
        found+=1
        if found<=5: print("square counterexample a,b,c,d:",a,a+u,a+u+w,a+w)
print(tested,found)
