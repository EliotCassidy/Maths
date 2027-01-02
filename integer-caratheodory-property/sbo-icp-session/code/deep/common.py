"""Nodes and common bases. A problem has nodes, and each node element is a variable or its complement."""
ND={}
for l in [*open("nodes.txt"),*open("extra.txt")]:
    t=l.split(); k=int(t[3]); ND[t[0]]=(int(t[1]),int(t[2]),list(map(int,t[4:4+k])))
def common(names,var,m):
    out=[];off=0;cons=[]
    for s in names:
        n,r,B=ND[s]; cons.append([({var[off+e][0]:(b>>e&1)^var[off+e][1] for e in range(n)}) if all(((b>>e&1)^var[off+e][1])==((b>>f&1)^var[off+f][1]) for e in range(n) for f in range(e) if var[off+e][0]==var[off+f][0]) else None for b in B]); off+=n
    cur=[{}]
    for C in cons: cur=[{**a,**c} for a in cur for c in C if c is not None and all(a.get(j,v)==v for j,v in c.items())]
    return [tuple(c[j] for j in range(m)) for c in cur]
