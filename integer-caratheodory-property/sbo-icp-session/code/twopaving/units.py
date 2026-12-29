#!/usr/bin/env python3
"""Second implementation of the abstract test. Shares no code with units.cpp.
Traces are frozensets, adjacency is tested on sets, and the covering problem is
solved as 2-SAT by strongly connected components."""
import sys
from itertools import combinations, combinations_with_replacement as cwr, product
sys.setrecursionlimit(10**6)
def twosat(n, clauses):
    g=[[] for _ in range(2*n)]
    for a,b in clauses:
        g[a^1].append(b); g[b^1].append(a)
    num=[0]*(2*n); low=[0]*(2*n); comp=[-1]*(2*n); st=[]; t=[0]; c=[0]
    def go(v):
        t[0]+=1; num[v]=low[v]=t[0]; st.append(v)
        for w in g[v]:
            if not num[w]: go(w); low[v]=min(low[v],low[w])
            elif comp[w]<0: low[v]=min(low[v],num[w])
        if low[v]==num[v]:
            while True:
                w=st.pop(); comp[w]=c[0]
                if w==v: break
            c[0]+=1
    for v in range(2*n):
        if not num[v]: go(v)
    return all(comp[2*i]!=comp[2*i+1] for i in range(n))
def subsets(m): return [frozenset(c) for i in range(m+1) for c in combinations(range(m),i)]
def run(PA,PB,KM,slack=None,central=None):
    total=cover=0
    for k,na,nb in product(range(KM+1),range(PA+1),range(PB+1)):
        states=[]
        for I in subsets(k):
            for J in subsets(k):
                if len(I)!=len(J): continue
                half=frozenset([('i',x) for x in range(k) if x not in I]+[('j',x) for x in J])
                for P in subsets(na):
                    for Q in subsets(nb):
                        a=half|{('new' if x in P else 'old',x) for x in range(na)}
                        b=half|{('new' if x in Q else 'old',x) for x in range(nb)}
                        states.append((P,Q,I,J,a,b))
        A=sorted({s[4] for s in states},key=sorted); B=sorted({s[5] for s in states},key=sorted)
        ia={a:i for i,a in enumerate(A)}; ib={b:len(A)+i for i,b in enumerate(B)}
        base=[(2*ix[x]+1,2*ix[y]+1) for S,ix in ((A,ia),(B,ib)) for x,y in combinations(S,2) if len(x-y)==1]
        n=len(A)+len(B); start=states[0]
        assert not(start[0] or start[1] or start[2])
        end=next(s for s in states if len(s[0])==na and len(s[1])==nb and len(s[2])==k)
        base+=[(2*ia[s[4]]+1,)*2 for s in (start,end)]+[(2*ib[s[5]]+1,)*2 for s in (start,end)]
        halves=list(product((0,1),(0,1)))
        for ca in cwr((-1,0,1),na):
            for cb in cwr((-1,0,1),nb):
                for ci in cwr(halves,k):
                    for cj in cwr(halves,k):
                        def cost(s):
                            return (sum(ca[x] for x in s[0])+sum(ci[x][0] for x in s[2])-sum(cj[x][0] for x in s[3]),
                                    sum(cb[x] for x in s[1])+sum(ci[x][1] for x in s[2])-sum(cj[x][1] for x in s[3]))
                        H,L=cost(end); costs=[cost(s) for s in states]
                        tests=[]
                        if central is None:
                            for D in range(1,-H+1):
                                if L>=D+slack+1: tests.append([s for s,(h,l) in zip(states,costs) if h<=-D and l<=D+slack])
                        elif H>=central[0] and L<=central[1]-1:
                            for part,size in enumerate((na,nb,k,k)):
                                for x in range(size):
                                    tests.append([s for s,(h,l) in zip(states,costs) if x in s[part] and h<central[0] and l<central[1]])
                        for region in tests:
                            total+=1
                            cover+=twosat(n,base+[(2*ia[s[4]],2*ib[s[5]]) for s in region])
    print(f"pureA<={PA} pureB<={PB} halves<={KM}", f"slack={slack}" if central is None else f"central a={central[0]} b={central[1]}", f": patterns {total}, coverable {cover}",flush=True)
a=list(map(int,sys.argv[1:4])); r=sys.argv[4:]
run(*a,central=(int(r[1]),int(r[2]))) if r[0]=='central' else run(*a,slack=int(r[0]))
