"""N=7 with the moves of nw2: which (weights, pattern set) cases have to be ASSUMED so that everything else is won?"""
import itertools; import nw2; from nw2 import *
def st(txt): return [tuple(map(int,x)) for x in txt.split()]
A=canon((1,1,1,2,2),st('00101 00110 01011 01100 10011 10100 11001 11010')); B=canon((1,1,1,2,2),st('00111 01011 01101 01110 10001 10010 10100 11000'))
class T(Solver):
    asm=set(); used=set()
    def move(s,m,S,W,dep):
        q=canon(m,S)
        if q in s.asm: s.used.add(q); return (('assumed',),q)
        return super().move(m,S,W,dep)
P=[x for x in itertools.product((0,1),repeat=7) if 2<=sum(x)<=5]
for name,asm in (('A',{A}),('B',{B}),('A,B',{A,B})):
    s=T(7,60); s.asm=asm; s.used=set()
    for d in range(1,12):
        r=s.win([1]*7,P,d)
        if r: break
    print('assume',name,'->','WIN depth %d'%d if r else 'open','nodes',s.nodes,'used',len(s.used))
def run(asm):
    s=T(7,60); s.asm=set(asm); s.used=set(); r=False
    for d in range(1,13):
        r=s.win([1]*7,P,d)
        if r: break
    return r,s
asm=set()
while True:
    r,s=run(asm)
    if r: break
    c=sorted({canon(k[0],S) for (k,S) in s.fail}-asm,key=lambda q:(len(q[0]),len(q[1]))); 
    if not c: print('stuck'); break
    asm.add(c[0])
for q in sorted(asm,key=lambda q:-len(q[1])):
    if run(asm-{q})[0]: asm.discard(q)
print('sufficient assumptions',len(asm)); 
for q in asm: print('  weights',q[0],'patterns',' '.join(''.join(map(str,x)) for x in q[1]))
