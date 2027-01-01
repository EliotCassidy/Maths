"""The checker must reject a certificate whose covering simplices are removed, and one with a false simplex."""
import json,sys,check
c=json.loads(open(sys.argv[1]).readline()); check.check(c); bad=0
for change in (lambda d:d.update(simplices=[]),lambda d:d["simplices"].append(d["B"])):
    d=json.loads(json.dumps(c)); change(d)
    try: check.check(d)
    except AssertionError: bad+=1
assert bad==2; print("altered certificates rejected:",bad)
