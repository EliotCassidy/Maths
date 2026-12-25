# all matroids rank 3 on 6 elements up to iso (built by brute force over bases families via single-element extension), SBO flag
import sys,itertools
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w18/lib'); sys.path.insert(0,'/Users/cassidy/Documents/Maths/sbo-icp-session/code')
import seeds16,cert; from sbo_strict import is_sbo
def canon(B,n): return min(tuple(sorted(sum(1<<p[i] for i in range(n) if b>>i&1) for b in B)) for p in itertools.permutations(range(n)))
def allext(B,n):
    R=cert.rank_table(B,n);r=bin(B[0]).count('1');Hs=seeds16.hyperplanes(B,n,R); seen=set()
    st=[frozenset()]; 
    while st:
        L=st.pop()
        if L in seen: continue
        seen.add(L)
        for H in Hs:
            if H not in L: st.append(frozenset(seeds16.linear_closure(set(L)|{H},Hs,R,r)))
    return [seeds16.extend(B,n,set(L),R) for L in seen]
r=int(sys.argv[1]);N=int(sys.argv[2])
cur={(sum(1<<i for i in range(r)),)}
for n in range(r,N):
    nxt=set()
    for B in cur:
        for X in allext(list(B),n): nxt.add(canon(X,n+1))
        nxt.add(canon(list(B),n+1))
    cur=nxt; print(n+1,len(cur),file=sys.stderr)
for B in sorted(cur): print(int(is_sbo(list(B),N)),len(B),*B)
