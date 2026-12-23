import subprocess, itertools, os
HERE=os.path.dirname(os.path.abspath(__file__))
def sbo(bases,n):
    inp="%d %d\n"%(n,len(bases))+" ".join(map(str,bases))+"\n"
    out=subprocess.run([os.path.join(HERE,'sbo')],input=inp,capture_output=True,text=True).stdout.strip()
    return out
