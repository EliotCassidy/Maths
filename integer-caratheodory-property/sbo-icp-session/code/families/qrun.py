import sys, time, subprocess, os, fcntl
q = sys.argv[1]
while True:
    with open(q, 'a+') as f:
        fcntl.flock(f, fcntl.LOCK_EX); f.seek(0); L = f.read().split('\n'); L = [x for x in L if x.strip()]
        cmd = L[0] if L else None
        if cmd and cmd != 'STOP': f.seek(0); f.truncate(); f.write('\n'.join(L[1:]) + ('\n' if L[1:] else ''))
        fcntl.flock(f, fcntl.LOCK_UN)
    if cmd == 'STOP': break
    if not cmd: time.sleep(20); continue
    print(time.strftime('%H:%M:%S'), 'RUN', cmd, flush=True)
    subprocess.run(cmd, shell=True)
    print(time.strftime('%H:%M:%S'), 'END', cmd, flush=True)
