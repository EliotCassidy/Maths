import re, itertools
from lib13 import *
def pasch(X):
    # 4 triples pairwise meeting in exactly one point, on 6 points
    for Q in itertools.combinations(X,4):
        if all(pc(a&b)==1 for a,b in itertools.combinations(Q,2)) and pc(Q[0]|Q[1]|Q[2]|Q[3])==6: return True
    return False
fails={}
for l in open('logs/nb_n_73.log'):
    if l.startswith('SAT'):
        X=tuple(eval(l.split('X=')[1].split('x0=')[0])); fails[X]=fails.get(X,0)+1
print('failing instances',len(fails), 'sizes', sorted(len(X) for X in fails))
print('all have pasch', all(pasch(list(X)) for X in fails))
# random check: SBO <=> no pasch for single-block 7:3 codes
rng=random.Random(3); bad=0; tot=0
for it in range(400):
    X=random_code([(7,3)],rng,tries=rng.randint(3,60))
    inst=Inst([(7,3)],X); s=inst_sbo(inst)=='SBO'; tot+=1
    if s == pasch(X): bad+=1; print('mismatch',X,s)
print('SBO<=>no pasch mismatches',bad,'of',tot)
