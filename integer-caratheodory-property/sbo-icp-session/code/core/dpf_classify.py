import sys, json, glob
sys.path.insert(0,'/private/tmp/claude-501/s/818939804822/scratchpad/w16')
import mops, t_core
def popc(x): return bin(x).count('1')
from collections import Counter
C=Counter()
for fn in sys.argv[1:]:
    for f in json.load(open(fn)):
        FB=f['FB']; CH=mops.circuit_hyperplanes(f['M1'],9); XN=[H for H in CH if H in set(FB)]
        free=[j for j in range(9) if len(set((b>>j)&1 for b in FB))==2]; col=[j for j in range(9) if all(b>>j&1 for b in FB)]
        r=popc(FB[0])-len(col)
        C[(len(free), r, len(XN), len(FB), t_core.dimV(FB,9))]+=1
for k,v in sorted(C.items()): print('free=%d rank=%d caps=%d bases=%d dim=%d'%k, v)
