#!/bin/sh
# dumppts.sh ../peel2/peelp.cpp out.cpp : copy of the prover that also prints (stderr) every LP vertex at which no single base works
# (support at least 9; "M": Rule 2 used, "G": Rule 2 fails at the smallest slack, Rule 1' used).  Format: tag k*r... scaled to integers k, w0..
sed -e 's/{ nmix++; vector<ll> lam/{ dump("M",C); nmix++; vector<ll> lam/' -e 's/if(bu<0){ expt=pt;/if(bu<0){ dump("G",C); expt=pt;/' \
 -e 's/^static int dfs(Dic d/static int R0=0; static void dump(const char*t,const Ctx\&C){ if(R!=R0||pc(C.S)<9) return; LL k=0; for(int i=0;i<n;i++) if(C.S>>i\&1) k+=pt[i]+pt[n]; fprintf(stderr,"%s %lld",t,(ll)k); for(int i=0;i<n;i++) fprintf(stderr," %lld",C.S>>i\&1?(ll)R*(pt[i]+pt[n]):0LL); fprintf(stderr,"\\n"); }\n&/' \
 -e 's/int t=check(A,B,pc(A\[0\]),true);/R0=pc(A[0]); &/' $1 > $2
