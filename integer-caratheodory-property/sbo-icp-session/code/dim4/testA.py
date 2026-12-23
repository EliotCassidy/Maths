from lib import *
import time
VA=[tuple(int(c) for c in s) for s in "0000 0001 0010 0101 0110 0111 1011 1101".split()]
print(is_idp(VA))
for e in range(4):
    J=joins_at(VA,e); print(e, len(J), sorted(set(j[2] for j in J)))
    t=time.time(); print(' all joins cover?', uncovered_point(VA,[e],good_only=False)[0], ' good cover?', uncovered_point(VA,[e])[0], time.time()-t)
print('union', uncovered_point(VA,range(4)))
