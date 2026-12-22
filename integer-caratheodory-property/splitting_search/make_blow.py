"""Write data/blow.txt: the eleven-element pair of ../matroids/split_obstruction.md with its target (k = 22)."""
import itertools as I
E='abcde'; old='abcdepq'
nonb={frozenset(t) for t in ('eab','ecd','pad','qbc')}
M=[frozenset(t) for t in I.combinations(old,3) if frozenset(t) not in nonb]
N=[frozenset((x,y,z)) for x in 'ac' for y in 'bd' for z in 'epq']
names=list('abcde')+['p1','p2','p3','q1','q2','q3']; ix={x:i for i,x in enumerate(names)}
def blow(Bs):
    out=set()
    for B in Bs:
        rest=[x for x in B if x in E]
        for P in I.combinations(['p1','p2','p3'],1+('p' in B)):
            for Q in I.combinations(['q1','q2','q3'],1+('q' in B)):
                out.add(sum(1<<ix[x] for x in rest+list(P)+list(Q)))
    return sorted(out)
b1,b2=blow(M),blow(N); w=[11,11,11,11,8,9,10,10,9,10,10]
assert sum(w)==5*22
open('data/blow.txt','w').write(f"11 5 22\n{' '.join(map(str,w))}\n{len(b1)} {' '.join(map(str,b1))}\n{len(b2)} {' '.join(map(str,b2))}\n")
