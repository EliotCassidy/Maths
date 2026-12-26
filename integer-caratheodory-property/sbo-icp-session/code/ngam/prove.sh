#!/bin/sh
# prove.sh pairs.in peelp part parts timeout : run the exact prover ../peel2/peelp.cpp on each pair separately (duals taken when rank > n/2; WUC is invariant under duality)
T=$(mktemp); i=0; while read -r l; do if [ $((i % $4)) -eq $3 ]; then echo "$l" | python3 -c "
a=list(map(int,input().split())); n,k=a[:2]; A=a[2:2+k]; B=a[3+k:]; f=(1<<n)-1
if 2*bin(A[0]).count('1')>n: A=[f^b for b in A]; B=[f^b for b in B]
print(n,len(A),*A,len(B),*B)" > "$T"; s=$(date +%s); r=$(timeout $5 $2 2000000000 0 1 < "$T" | tail -1); echo "pair $i sec $(( $(date +%s)-s )) ${r:-TIMEOUT}"; fi; i=$((i+1)); done < $1
