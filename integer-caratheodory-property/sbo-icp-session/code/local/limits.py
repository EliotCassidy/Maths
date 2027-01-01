"""Exact limits of the method for cycles of four or more exchanges, plus controls."""
import json,itertools,subprocess,sys,random
from fractions import Fraction as Q
def rank(V):
    A=[[Q(t) for t in r] for r in V]; k=0
    for c in range(len(A[0]) if A else 0):
        p=next((i for i in range(k,len(A)) if A[i][c]),None)
        if p is None: continue
        A[k],A[p]=A[p],A[k]
        for i in range(k+1,len(A)):
            f=A[i][c]/A[k][c]
            if f: A[i]=[s-f*t for s,t in zip(A[i],A[k])]
        k+=1
    return k
def solve(V,x):     # coefficients of x in the rows of V, and |det|
    n=len(V); A=[[Q(V[j][i]) for j in range(n)]+[Q(x[i])] for i in range(n)]; d=Q(1)
    for c in range(n):
        p=next((i for i in range(c,n) if A[i][c]),None)
        if p is None: return None,0
        A[c],A[p]=A[p],A[c]; d*=A[c][c]; A[c]=[t/A[c][c] for t in A[c]]
        for i in range(n):
            if i!=c and A[i][c]: f=A[i][c]; A[i]=[s-f*t for s,t in zip(A[i],A[c])]
    return [r[-1] for r in A],abs(d)
def cycles(out):
    n=len(out); R=[]
    def go(s,P):
        for w in range(s,n):
            if out[P[-1]]>>w&1:
                if w==s: R.append((sum(1<<t for t in P),frozenset(zip(P,P[1:]+[s]))))
                elif w not in P: go(s,P+[w])
    for s in range(n): go(s,[s])
    return R
def irreducible(out):
    C=cycles(out); S={w for w,_ in C}; red=set()
    for W in range(1,1<<len(out)):
        x=(W-1)&W
        while x:
            if x in S and W^x in S: S.add(W); red.add(W); break
            x=(x-1)&W
    return sorted({w for w,_ in C}-red),C,red
vec=lambda w,n:[w>>i&1 for i in range(n)]
if __name__=="__main__":
    d=json.load(open("limits.json"))
    # 1. every irreducible set has distance two or more from some facet
    out=d["no_unit"]; n=len(out); H,C,red=irreducible(out); D=rank([vec(h,n) for h in H]); hit=set()
    assert not any(out[i]>>j&1 and out[j]>>i&1 for i in range(n) for j in range(n))
    for part in (range(n//2),range(n//2,n)):
        for k in range(1,n//2+1):
            for S in itertools.combinations(part,k):
                N=0
                for a in S: N|=out[a]
                val={h:bin(h&N).count("1")-sum(h>>a&1 for a in S) for h in H}; assert min(val.values())>=0
                face=[vec(h,n) for h in H if val[h]==0]
                if 1 in val.values() and max(val.values())>1 and face and rank(face)==D-1: hit|={h for h in H if val[h]>1}
    assert hit==set(H); print("no unit set: nodes",n,"no two-cycle, irreducible sets",len(H),"all at distance two or more from a facet")
    # 2. a point for which no flow supported on irreducible cycles works
    out,x=d["no_flow"]; n=len(out); x=[Q(t) for t in x]; H,C,red=irreducible(out); bad=[a for w,a in C if w in red]; arcs={}
    for w,a in C: arcs.setdefault(w,[]).append(a)
    cover=0
    for b in itertools.combinations(H,n):
        c,det=solve([vec(h,n) for h in b],x)
        if det==1 and min(c)>0:
            cover+=1
            for ch in itertools.product(*[arcs[h] for h in b]): assert any(q<=frozenset().union(*ch) for q in bad)
    assert cover; print("no flow: digraph on",n,"nodes, the point lies in",cover,"unimodular cones of irreducible sets, each with a reducible cycle in every union of cycles")
    # 3. controls: M(K4) with opposite pairs, then altered certificates
    E=list(itertools.combinations(range(4),2)); tri=[{(0,1),(0,2),(1,2)},{(0,1),(0,3),(1,3)},{(0,2),(0,3),(2,3)},{(1,2),(1,3),(2,3)}]
    B1=[sum(1<<E.index(e) for e in T) for T in itertools.combinations(E,3) if set(T) not in tri]
    B2=[sum(1<<E.index(e) for e in T) for T in itertools.combinations(E,3) if len({min(e,tuple(sorted(set(range(4))-set(e)))) for e in T})==3]
    from peel import peel
    v=sum(1<<E.index((0,i)) for i in (1,2,3)); x=[Q(3,4) if v>>e&1 else Q(1,4) for e in range(6)]
    base=dict(n=6,B1=B1,B2=B2,v=v,x=[str(t) for t in x],W=[[W,str(t)] for W,t,k in peel(B1,B2,v,x,6)])
    run=lambda c:subprocess.run([sys.executable,"-B","check.py"],input=json.dumps(c)+"\n",capture_output=True,text=True)
    r=run(base); assert r.returncode==0 and "covered by common bases': 0" in r.stdout; print("M(K4) with opposite pairs: reported as not covered, one set of three exchanges that does not split")
    lines=[json.loads(l) for l in subprocess.run([sys.executable,"-B","peel.py","7","20"],capture_output=True,text=True).stdout.splitlines()]; rng=random.Random(5); no=0
    for c in lines:
        i=rng.randrange(len(c["W"])); kind=rng.randrange(3)
        if kind==0: c["W"][i][0]^=3
        elif kind==1: c["W"][i][1]=str(Q(c["W"][i][1])/2)
        else: del c["W"][i]
        no+=run(c).returncode!=0
    print("altered certificates rejected:",no,"of",len(lines)); assert no==len(lines)
