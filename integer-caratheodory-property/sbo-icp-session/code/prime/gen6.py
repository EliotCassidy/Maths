import gen,sys,real
from multiprocessing import Pool
if __name__=="__main__":
    S,ix,C=real.setup(6); gen.setup=lambda r:(S,ix,C)
    secs,sd=int(sys.argv[1]),int(sys.argv[2])
    with Pool(4) as P: R=P.map(gen.go,[(sd*10+i,6,secs,9,20) for i in range(4)])
    for V in sorted(set().union(*R)):
        if len(V)>=7: print(*V)
