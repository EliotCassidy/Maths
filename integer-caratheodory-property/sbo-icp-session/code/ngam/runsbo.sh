#!/bin/sh
# runsbo.sh pairs.in sbo-binary : exact SBO test of both matroids of every pair; prints a count of (matroid SBO) flags
python3 -c "
import sys
for l in open(sys.argv[1]):
    a=list(map(int,l.split())); n,k=a[:2]
    for M in (a[2:2+k],a[3+k:]): print(n,len(M),*M)
" $1 | $2 | awk '{print 'matroid',$6,'SBO',$8}' | sort | uniq -c
