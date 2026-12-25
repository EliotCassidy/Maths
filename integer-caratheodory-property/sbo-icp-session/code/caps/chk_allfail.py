from lib13 import *
from confs import pasch
for X in ([163, 92, 102, 105, 153, 83, 172, 150],[101, 149, 83, 106, 172, 163, 154, 92]):
    inst=Inst([(4,2),(2,1),(2,1)],X)
    r,p=py_query(inst,strong=False); print('PY weak', r, 'pasch', pasch(X,inst.r), inst_sbo(inst))
    if r=='sat':
        r2,p2=py_query(inst,strong=True); print(' strong',r2,[str(c) for c in p2] if p2 else '')
