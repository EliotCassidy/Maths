from lib import *
import pickle, time
n=4; P=cube_pts(n); G=b_group(n); idx={v:i for i,v in enumerate(P)}
perm=[[idx[act(g,v)] for v in P] for g in G]
seen=set(); reps=[]
for m in range(1<<16):
    if m in seen: continue
    orb=set()
    for pm in perm:
        mm=0
        for i in range(16):
            if m>>i&1: mm|=1<<pm[i]
        orb.add(mm)
    seen|=orb
    reps.append((min(orb),len(orb)))
print('orbits',len(reps), 'total', sum(o for _,o in reps))
full=[]
for m,o in reps:
    V=[P[i] for i in range(16) if m>>i&1]
    if len(V)<5: continue
    if len(aff_data(V)[1])==4: full.append((m,o))
print('full-dim orbits',len(full))
t=time.time(); idp=[]; nonidp=[]
for m,o in full:
    V=[P[i] for i in range(16) if m>>i&1]
    ok,w=is_idp(V)
    (idp if ok else nonidp).append((m,o,w))
print('IDP',len(idp),'nonIDP',len(nonidp), time.time()-t)
pickle.dump(dict(reps=reps,full=full,idp=idp,nonidp=nonidp),open('enum4.pkl','wb'))
