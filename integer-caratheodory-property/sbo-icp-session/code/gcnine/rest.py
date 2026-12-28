"""rest.py SORTED FREE GCFILES...: types of SORTED without a GC certificate, in the same order."""
import sys
free = open(sys.argv[2]).read().split(); done = set()
for f in sys.argv[3:]:
    for l in open(f):
        t = l.split()
        if l[0] != ' ' and t[2] == 'GC': done.add(free[int(t[0])])
for s in open(sys.argv[1]).read().split():
    if s not in done: print(s)
