"""With at least 7 elements in R, no special element has 6 critical lines avoiding the named elements (the model with t=6 makes the sixth impossible)."""
from general import *
for sd in (0,1):
    for z in (0,1):
        S,*_=build(2,7,6,1,0,1,0); S.add(Bool(f'ex{sd}{z}5')); print('side',sd,'special',z,'six extra critical lines:',S.check())
