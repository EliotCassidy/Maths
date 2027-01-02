import sys,numpy as np
n=int(sys.argv[2]); mx=int(sys.argv[3]); seen=set()
for l in open(sys.argv[1]):
    F=list(map(int,l.split()))
    if n+1<=len(F)<=mx and np.linalg.matrix_rank([[X>>i&1 for i in range(n)]+[1] for X in F])==n+1: print(*F)
