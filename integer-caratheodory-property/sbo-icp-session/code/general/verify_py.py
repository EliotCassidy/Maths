"""Independent exact re-check of (PY) failure witnesses: at x, every vertex's ray exits Q first only through facets
at lattice distance >= 2.  Exact Fractions; facets from gpoly (exact, complete)."""
from fractions import Fraction as Fr
from gpoly import Poly
def check(V,x):
    Q=Poly(V); y=Q.ch.to_chart([Fr(t) for t in x]); assert y is not None, 'x not in aff Q'
    lin=lambda a,z: sum(Fr(ai)*zi for ai,zi in zip(a,z))
    assert all(lin(a,y)<b for a,b in Q.fac.values()), 'x not interior'
    worst=None
    for i,v in enumerate(Q.Y):
        best=None; hit=[]
        for F,(a,b) in Q.fac.items():
            sl=lin(a,[yi-vi for yi,vi in zip(y,v)])
            if sl<=0: continue
            s=(b-lin(a,v))/sl
            if best is None or s<best: best=s; hit=[b-lin(a,v)]
            elif s==best: hit.append(b-lin(a,v))
        if min(hit)==1: return False, i
    return True, None
if __name__=='__main__':
    from cands import cands
    W={0:['25/39','25/39','27/52','1','27/52','27/52','27/52','25/39','0'],4:['29/70','1','113/210','29/70','29/70','29/70','41/105','0','29/70'],
       7:['3/7','1','37/84','5/12','17/42','19/42','3/7','0','3/7'],9:['343/585','439/1170','257/585','163/390','242/585','79/195','328/585','0','19/45','74/195']}
    for idx,x in W.items():
        name,n,A,B=cands()[idx]; C=sorted(set(A)&set(B)); V=[tuple((b>>i)&1 for i in range(n)) for b in C]
        print(name,'PY fails at witness:',check(V,[Fr(t) for t in x]))
