// exact IDP test (k-normal for k <= d-1) using the TRUE facets of conv V.
// stdin per polytope: mask nf, then nf lines a_0..a_{d-1} b  (a.x <= b valid, facets of conv V)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int main(int argc,char**argv){ int d=atoi(argv[1]); int N=1<<d; int K=d-1; int B=K+1; int S=1; for(int j=0;j<d;j++) S*=B;
  vector<array<int,8>> C(S); vector<int> cmax(S);
  for(int y=0;y<S;y++){ int t=y; cmax[y]=0; for(int j=0;j<d;j++){C[y][j]=t%B;t/=B;cmax[y]=max(cmax[y],C[y][j]);} }
  U m; int nf; long tot=0,pass=0;
  while(scanf("%llu %d",&m,&nf)==2){ tot++; vector<array<long,9>> F(nf); for(auto&f:F){ for(int j=0;j<=d;j++) scanf("%ld",&f[j]); }
    vector<int> venc; for(int x=0;x<N;x++) if(m>>x&1){ int e=0,p=1; for(int j=0;j<d;j++){ if(x>>j&1) e+=p; p*=B;} venc.push_back(e);} 
    vector<char> cur(S,0),nxt(S,0); cur[0]=1; bool ok=true;
    for(int k=1;k<=K&&ok;k++){ fill(nxt.begin(),nxt.end(),0);
      for(int y=0;y<S;y++) if(cur[y]) for(int e:venc) nxt[y+e]=1;   // coords of y <= k-1, +1 each: <= k <= K, no overflow
      for(int y=0;y<S&&ok;y++){ if(cmax[y]>k||nxt[y]) continue; bool in=true;
        for(auto&f:F){ long s=0; for(int j=0;j<d;j++) s+=f[j]*C[y][j]; if(s>k*f[d]){in=false;break;} }
        if(in) ok=false; }
      swap(cur,nxt); }
    printf("%llu %d\n",m,ok?1:0); if(ok) pass++; }
  fprintf(stderr,"total %ld idp %ld\n",tot,pass); }
