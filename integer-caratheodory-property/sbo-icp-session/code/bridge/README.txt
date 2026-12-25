Bridge agent scripts (see subagents/bridge_REPORT.md). They expect to run next to copies of
code/families/{famlib.py,gpoly.py,zfast.py,mats.py,exactchk.py,fam.cpp,sbo.cpp,trans.cpp} with binaries
fam, fam2 (= fam), sbo, trans, gs compiled:  c++ -O2 -std=c++17 -I<dir with bits/stdc++.h> -o fam fam.cpp ; cp fam fam2 ;
c++ -O2 -o sbo sbo.cpp ; c++ -O2 -std=c++17 -I. -o trans trans.cpp ; c++ -O2 -std=c++17 -I. -o gs gs.cpp
(the HERE / sys.path lines point to the scratch dir w14; adjust).  realize14.py needs logs/ for seeds.py.
