"""Small end-to-end checks by evaluating the graph, independently of solving paths."""
from graph_checks import faceaudit,perfect,it,nx,Counter
def host(g,M):
    h=nx.complete_graph(len(g))
    for j,e in enumerate(g.edges()):
        a=j+len(g)
        h.add_edges_from([(a,x) for x in e])
    h.add_edges_from([(len(g)+i,len(g)+j) for i,j in M])
    return h
def matchings(pool):
    if not pool:yield [];return
    a,*rest=pool
    yield from matchings(rest)
    for b in rest:
        for L in matchings([x for x in rest if x!=b]):yield [(a,b)]+L
def direct(g,M):
    for k in range(3,len(g.edges())+1):
        for S in it.combinations(range(len(g.edges())),k):
            if any(i in S and j in S for i,j in M):continue
            f=nx.Graph([list(g.edges())[i] for i in S])
            if max(dict(f.degree()).values())>=3 or not nx.is_bipartite(f):return True
    return False
def chain(formula):
    variables=sorted(set(abs(x) for C in formula for x in C))
    g=nx.Graph()
    def new():
        v=len(g);g.add_node(v);return v
    s=a=new();W=[]
    for C in formula:
        end=new()
        for x in C:
            w=new();W.append((x,w));nx.add_path(g,[a,w,end])
        a=end
    b=t=new();Z=[b]
    for j in variables:
        end=new();Z.append(end)
        d=max(sum(x==l for x,w in W) for l in (j,-j))
        for l in (j,-j):
            core=[new() for _ in range(2*d-1)]
            Z.extend(core[1::2]);nx.add_path(g,[t]+core+[end])
            g.add_edges_from(zip([w for x,w in W if x==l],core[::2]))
        t=end
    q,c,p,r=[new() for _ in range(4)]
    g.add_edges_from([(q,z) for z in Z]+[(s,t),(a,b),(c,s),(c,t),(c,q),(p,c),(p,s),(r,a),(r,b)])
    return g
if __name__=='__main__':
    tot=Counter()
    for g in nx.graph_atlas_g():
        if not (1<=len(g)<=4 and len(g.edges())<=5):continue
        for M in matchings(list(range(len(g.edges())))):
            h=host(g,M)
            assert perfect(h)
            pred=direct(g,M)
            assert pred==bool(faceaudit(h)[1])
            tot[pred]+=1
    print('Matching hosts, by existence of obstruction',tot,flush=True)
    # Use small instances only: full face lattices grow very rapidly.
    for f in [((1,),),((1,),(-1,)),((1,-1),)]:
        g=chain(f)
        assert sum(nx.triangles(g).values())==12
        assert perfect(g)
        sat=any(all(l in C for C in f) for l in (1,-1))
        nf,b=faceaudit(g)
        print(f,len(g),nf,sat,len(b),flush=True)
        assert sat==bool(b)
