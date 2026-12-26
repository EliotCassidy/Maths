"""Pieces for Theorem U5': for each pair of the file, the pairs T_j(A+e) x T_j(B+e), j = 3..r (j <= 2 and j = r+1 need no run: see report). One line each."""
import sys
from mlib import *
for l in open(sys.argv[1]):
    a=list(map(int,l.split())); n,A,B=a[0],a[2:2+a[1]],a[3+a[1]:]; r=pc(A[0])
    for j in range(3,r+1):
        X,Y=[trunc(sorted(b|1<<n for b in M),j) for M in (A,B)]; print(n+1,len(X),*X,len(Y),*Y)
