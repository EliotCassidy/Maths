"""Small input tests. Build chains from the paper and compare all bad-face supports
with all truth-table supports without assuming the equivalence in Section 10."""
from verify import *
def check(form):
    terms=sum(form,())
    variables=sorted(set(map(abs,terms)))
    g=nx.Graph()
    c,p,q,r,s=range(5)
    gen=iter(range(5,10000))
    junction=[s];W=[]
    for clause in form:
        u=junction[-1];v=next(gen);junction.append(v);W.append([])
        for x in clause:
            w=next(gen)
            W[-1].append((w,x))
            nx.add_path(g,[u,w,v])
    a=junction[-1]
    b=next(gen);join=[b];Z=[b];Y={};routes={}
    for x in variables:
        d=max(terms.count(x),terms.count(-x))
        t=next(gen)
        for setting in (x,-x):
            path=[join[-1]]+[next(gen) for i in range(2*d-1)]+[t]
            nx.add_path(g,path)
            routes[setting]=set(path)
            Y[-setting]=iter(path[1::2])
            Z.extend(path[2::2])
        join.append(t)
    for row in W:
        for w,x in row:g.add_edge(w,next(Y[x]))
    g.add_edges_from([(q,v) for v in Z])
    for tri in [(c,s,t),(c,s,p),(c,t,q),(a,b,r)]:
        g.add_edges_from(choose(tri,2))
    assert perfect(g) and sum(nx.triangles(g).values())==12
    assert nx.is_bipartite(g.subgraph(set(g)-{c,r}))
    assert max(g.degree(v) for v in g if v!=q)<=6
    expect=set()
    for assignment in product(*[(i,-i) for i in variables]):
        valid=[[w for w,x in row if x in assignment] for row in W]
        for chosen in product(*valid):
            expect.add(frozenset({c,p,q,r}.union(junction,chosen,*(routes[i] for i in assignment))))
    faces=list(bad(g))
    supp={frozenset.union(*S) for S,_,_ in faces}
    assert {s for s in supp if not any(t<s for t in supp)}==expect
    print(form,len(g),len(faces),len(expect),flush=True)
for instance in [((1,),),((1,),(-1,)),((1,-1),),((1,1),),((1,2),),((1,),(-2,)),((1,1),(-1,)),((1,2),(-1,)),((1,-1,1),)]:
    check(instance)
