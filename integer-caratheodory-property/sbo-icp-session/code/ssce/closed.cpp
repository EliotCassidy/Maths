// BFS over 0/±1-closed full-dim subsets of the d-cube (d<=5), up to the hyperoctahedral group.
#include <bits/stdc++.h>
using namespace std; typedef unsigned U;
int d, N; vector<array<array<U,256>,4>> LUT;
U canon(U m){ U best=~0u; for(auto&L:LUT){ U a=L[0][m&255]|L[1][(m>>8)&255]|L[2][(m>>16)&255]|L[3][(m>>24)&255]; if(a<best)best=a;} return best; }
int rankpts(U m){ // rank of affine hull over doubles
  vector<array<double,8>> R; int p0=-1; for(int i=0;i<N;i++) if(m>>i&1){ if(p0<0){p0=i;continue;} array<double,8> v; for(int j=0;j<d;j++) v[j]=((i>>j)&1)-((p0>>j)&1); R.push_back(v);} 
  int r=0; for(int c=0;c<d&&r<(int)R.size();c++){ int p=-1; for(int i=r;i<(int)R.size();i++) if(fabs(R[i][c])>1e-9){p=i;break;} if(p<0)continue; swap(R[p],R[r]);
    for(int i=0;i<(int)R.size();i++) if(i!=r&&fabs(R[i][c])>1e-9){ double f=R[i][c]/R[r][c]; for(int j=0;j<d;j++) R[i][j]-=f*R[r][j]; } r++; }
  return r; }
int main(int argc,char**argv){ d=atoi(argv[1]); N=1<<d; 
  vector<int> perm(d); iota(perm.begin(),perm.end(),0);
  do{ for(int f=0;f<N;f++){ array<array<U,256>,4> L{}; for(int b=0;b<4;b++) for(int v=0;v<256;v++){ U m=0; for(int i=0;i<8;i++){ int x=8*b+i; if(x>=N) break; if(v>>i&1){ int y=0; for(int j=0;j<d;j++) if(x>>perm[j]&1) y|=1<<j; y^=f; m|=1u<<y; } } L[b][v]=m; } LUT.push_back(L);} } while(next_permutation(perm.begin(),perm.end()));
  vector<U> H; set<U> hs; U full = (N==32)?~0u:((1u<<N)-1);
  for(int code=0; code<(int)pow(3,d); code++){ int c=code; int a[8]; bool nz=false; for(int j=0;j<d;j++){ a[j]=c%3-1; c/=3; if(a[j]) nz=true; } if(!nz) continue;
    int mn=1e9,mx=-1e9; vector<int> val(N); for(int x=0;x<N;x++){ int s=0; for(int j=0;j<d;j++) if(x>>j&1) s+=a[j]; val[x]=s; mn=min(mn,s); mx=max(mx,s);} 
    for(int b=mn;b<mx;b++){ U m=0; for(int x=0;x<N;x++) if(val[x]<=b) m|=1u<<x; hs.insert(m);} }
  H.assign(hs.begin(),hs.end()); fprintf(stderr,"halfspaces %zu groups %zu\n",H.size(),LUT.size());
  unordered_set<U> seen; vector<U> fr; U c0=canon(full); seen.insert(c0); fr.push_back(c0);
  while(!fr.empty()){ vector<U> nw; for(U m:fr){ unordered_set<U> loc; for(U h:H){ U c=m&h; if(c==m||__builtin_popcount(c)<=d) continue; if(!loc.insert(c).second) continue; U cc=canon(c); if(seen.count(cc)) continue; if(rankpts(cc)<d) continue; seen.insert(cc); nw.push_back(cc);} }
    fr=nw; fprintf(stderr,"level %zu total %zu\n",fr.size(),seen.size()); }
  for(U m:seen) printf("%u\n",m);
}
