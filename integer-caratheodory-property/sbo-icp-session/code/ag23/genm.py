"""all loopless rank-3 matroids on n elements up to isomorphism (orbits under adjacent transpositions); strict SBO flag; output verif input lines"""
import sys,itertools,os
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,C)
from sbo_strict import is_sbo,is_matroid
n=int(sys.argv[1])
def parts(x,cls):
    if x==n:
        if len(cls)>=3: yield [tuple(c) for c in cls]
        return
    for i in range(len(cls)):
        cls[i].append(x); yield from parts(x+1,cls); cls[i].pop()
    cls.append([x]); yield from parts(x+1,cls); cls.pop()
def spaces(k):
    out=[]; cand=[c for s in range(3,k) for c in itertools.combinations(range(k),s)]
    def rec(i,L):
        if i==len(cand): out.append(list(L)); return
        rec(i+1,L)
        if all(len(set(cand[i])&set(l))<=1 for l in L): L.append(cand[i]); rec(i+1,L); L.pop()
    rec(0,[]); return out
sp={k:spaces(k) for k in range(3,n+1)}
allN=set()
for cls in parts(0,[]):
    for L in sp[len(cls)]: allN.add((frozenset(frozenset(c) for c in cls),frozenset(frozenset(x for i in l for x in cls[i]) for l in L)))
print(n,'labelled',len(allN),file=sys.stderr)
def ap(M,i):
    f=lambda S: frozenset((i+1 if x==i else i if x==i+1 else x) for x in S)
    return (frozenset(map(f,M[0])),frozenset(map(f,M[1])))
left=set(allN); reps=0; nsbo=0
for M in sorted(allN,key=lambda M:(-len(M[0]),len(M[1]),sorted(map(sorted,M[1])),sorted(map(sorted,M[0])))):
    if M not in left: continue
    st=[M]; left.discard(M)
    while st:
        a=st.pop()
        for i in range(n-1):
            b=ap(a,i)
            if b in left: left.discard(b); st.append(b)
    m=lambda S: sum(1<<x for x in S)
    B=[m(v) for v in itertools.combinations(range(n),3) if all(len(set(v)&c)<2 for c in M[0]) and not any(set(v)<=l for l in M[1])]
    assert is_matroid(B,n); sb=is_sbo(B,n); reps+=1; nsbo+=sb
    print(int(sb),n,len(M[0]),*sorted(map(m,M[0])),len(M[1]),*sorted(map(m,M[1])))
print('iso types',reps,'sbo',nsbo,file=sys.stderr)
