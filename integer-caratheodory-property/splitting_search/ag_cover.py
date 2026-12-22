"""Facts used in the proof that no gammoid cover exists for AG(2,3) at w = (1,...,1), k = 3.
Points of AG(2,3) are Z_3^2, lines are the 12 affine lines."""
import itertools as I
P=[(x,y) for x in range(3) for y in range(3)]
L=set()
for p,q in I.combinations(P,2):
    r=((-p[0]-q[0])%3,(-p[1]-q[1])%3); L.add(frozenset([p,q,r]))
assert len(L)==12
third=lambda p,q:next(iter(next(l for l in L if p in l and q in l)-{p,q}))
# (i) a line l together with a point x off l and the third points of the lines xy (y in l) has 7 points
ok1=all(len(set(l)|{x}|{third(x,y) for y in l})==7 for l in L for x in P if x not in l)
# (ii) for distinct p,q with s the third point of pq, the lines through p and through q other than pqs
#      pair up the remaining six points; the union of the two matchings is connected (one 6-cycle)
ok2=True
for p,q in I.combinations(P,2):
    s=third(p,q); rest=[x for x in P if x not in (p,q,s)]
    adj={x:{third(p,x),third(q,x)} for x in rest}
    seen={rest[0]}; st=[rest[0]]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    ok2&=len(seen)==6
print('(i) line plus point spans 7 points:',ok1,' (ii) the two matchings form one 6-cycle for every pair:',ok2)
