from plib import *
spec=[(2,1)]*3
# element 2j = '0' of block j, 2j+1 = '1'
def pt(bits): return sum(1<<(2*j+b) for j,b in enumerate(bits))
X=[pt(b) for b in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]]
inst=Inst(spec,X); print(inst.fulldim(), len(inst.V))
print(py_query(inst,strong=True))
spec=[(2,1)]*4
X=[pt(b+(0,)) for b in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]]
inst=Inst(spec,X); print(inst.fulldim(), len(inst.V)); print(py_query(inst,strong=True))
spec=[(3,1),(2,1),(2,1)]
def pt3(bits): return (1<<bits[0])|(1<<(3+bits[1]))|(1<<(5+bits[2]))
X=[pt3(b) for b in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]]
inst=Inst(spec,X); print(inst.fulldim(), len(inst.V)); print(py_query(inst,strong=True))
