// filter: read masks (d-cube subsets with all facets 0/±1), output those that are IDP (k-normal for k<=d-1)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U;
int main(int argc,char**argv){ int d=atoi(argv[1]); int N=1<<d; int K=d-1;
  vector<array<int,8>> A; for(int code=0;code<(int)pow(3,d);code++){ int c=code; array<int,8> a{}; bool nz=false; for(int j=0;j<d;j++){ a[j]=c%3-1; c/=3; if(a[j]) nz=true;} if(nz) A.push_back(a); }
  U m; long tot=0, pass=0;
  int B=K+1; int S=1; for(int j=0;j<d;j++) S*=B; // grid (K+1)^d, coordinates 0..K
  vector<int> AV((size_t)S*A.size()); vector<int> cmax(S);
  for(int y=0;y<S;y++){ int t=y,c[8]; cmax[y]=0; for(int j=0;j<d;j++){c[j]=t%B;t/=B; cmax[y]=max(cmax[y],c[j]);} for(size_t i=0;i<A.size();i++){int s=0; for(int j=0;j<d;j++) s+=A[i][j]*c[j]; AV[(size_t)y*A.size()+i]=s;} }
  while(scanf("%llu",&m)==1){ tot++;
    vector<int> V; for(int x=0;x<N;x++) if(m>>x&1) V.push_back(x);
    vector<int> bmax(A.size(),-1000); for(size_t i=0;i<A.size();i++) for(int x:V){ int s=0; for(int j=0;j<d;j++) if(x>>j&1) s+=A[i][j]; bmax[i]=max(bmax[i],s);} 
    // sums: cur[k] bitset over grid; encode point y (coords<=K) as sum y_j B^j
    vector<char> cur(S,0), nxt(S,0); cur[0]=1; bool ok=true;
    vector<int> venc; for(int x:V){ int e=0,p=1; for(int j=0;j<d;j++){ if(x>>j&1) e+=p; p*=B;} venc.push_back(e); }
    for(int k=1;k<=K&&ok;k++){ fill(nxt.begin(),nxt.end(),0);
      for(int y=0;y<S;y++) if(cur[y]){ // decode to check coords < k so adding stays in grid (coords <= k-1 already)
          for(int e:venc) nxt[y+e]=1; }
      // all lattice points of kQ: y with coords<=k
      for(int y=0;y<S&&ok;y++){ if(cmax[y]>k||nxt[y]) continue;
        bool inside=true; const int* av=&AV[(size_t)y*A.size()]; for(size_t i=0;i<A.size();i++){ if(av[i]>k*bmax[i]){inside=false;break;} }
        if(inside && !nxt[y]) ok=false; }
      swap(cur,nxt); }
    if(ok){ printf("%llu\n",m); pass++; }
  }
  fprintf(stderr,"total %ld idp %ld\n",tot,pass);
}
