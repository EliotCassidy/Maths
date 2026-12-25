# all pairs (M1, sigma M2) of loopless/coloopless-ish rank-3 matroids on 6 elements, up to isomorphism of the pair
import itertools,sys,collections
L=[l.split() for l in open('m6.txt')]; M=[(int(l[0]),tuple(map(int,l[2:]))) for l in L]
want=sys.argv[1]  # sbo / non
n=6; perms=list(itertools.permutations(range(n)))
tab=[[sum(1<<p[i] for i in range(n) if b>>i&1) for b in range(64)] for p in perms]
def act(t,B): return tuple(sorted(t[b] for b in B))
aut=[[t for t in tab if act(t,B)==tuple(sorted(B))] for _,B in M]
c=0
for i,(s1,A) in enumerate(M):
    for j in range(i,len(M)):
        s2,B=M[j]
        if (want=='sbo')!=(s1 and s2): continue
        orb=set(act(t,B) for t in tab); 
        while orb:
            X=orb.pop(); 
            for t in aut[i]: orb.discard(act(t,X))
            C=set(A)&set(X)
            if len(C)<4: continue
            u=0;a=63
            for x in C: u|=x;a&=x
            if u!=63 or a: continue
            print(6,len(A),*A,len(X),*X); c+=1
print(c,file=sys.stderr)
