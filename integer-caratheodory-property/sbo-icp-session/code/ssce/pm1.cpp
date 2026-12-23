// enumerate orbits (under B_d) of full-dim subsets V of the d-cube (d<=5) whose convex hull has only 0/±1 facet normals.
#include <bits/stdc++.h>
using namespace std; typedef unsigned U; typedef long long ll;
int d, N; vector<array<array<U,256>,4>> LUT;
U canon(U m){ U best=~0u; for(auto&L:LUT){ U a=L[0][m&255]|L[1][(m>>8)&255]|L[2][(m>>16)&255]|L[3][(m>>24)&255]; if(a<best)best=a;} return best; }
int rankmask(U m, int sub){ vector<array<double,8>> R; int p0=-1; for(int i=0;i<N;i++) if(m>>i&1){ if(p0<0){p0=i;continue;} array<double,8> v; for(int j=0;j<d;j++) v[j]=((i>>j)&1)-((p0>>j)&1); R.push_back(v);} 
  int r=0; for(int c=0;c<d&&r<(int)R.size();c++){ int p=-1; for(int i=r;i<(int)R.size();i++) if(fabs(R[i][c])>1e-9){p=i;break;} if(p<0)continue; swap(R[p],R[r]);
    for(int i=0;i<(int)R.size();i++) if(i!=r&&fabs(R[i][c])>1e-9){ double f=R[i][c]/R[r][c]; for(int j=0;j<d;j++) R[i][j]-=f*R[r][j]; } r++; }
  return r; }
ll det(vector<vector<ll>> A){ int n=A.size(); ll s=1,prev=1; for(int k=0;k<n-1;k++){ if(!A[k][k]){ int w=-1; for(int i=k+1;i<n;i++) if(A[i][k]){w=i;break;} if(w<0) return 0; swap(A[k],A[w]); s=-s;} for(int i=k+1;i<n;i++) for(int j=k+1;j<n;j++) A[i][j]=(A[i][j]*A[k][k]-A[i][k]*A[k][j])/prev; prev=A[k][k]; } return s*A[n-1][n-1]; }
struct HP{ U on, below, above; bool pm1; };
int main(int argc,char**argv){ d=atoi(argv[1]); N=1<<d; U full=(N==32)?~0u:((1u<<N)-1);
  vector<int> perm(d); iota(perm.begin(),perm.end(),0);
  do{ for(int f=0;f<N;f++){ array<array<U,256>,4> L{}; for(int b=0;b<4;b++) for(int v=0;v<256;v++){ U m=0; for(int i=0;i<8;i++){ int x=8*b+i; if(x>=N) break; if(v>>i&1){ int y=0; for(int j=0;j<d;j++) if(x>>perm[j]&1) y|=1<<j; y^=f; m|=1u<<y; } } L[b][v]=m; } LUT.push_back(L);} } while(next_permutation(perm.begin(),perm.end()));
  // hyperplanes through d affinely independent cube points
  map<vector<ll>,int> seenH; vector<HP> HPs;
  vector<int> c(d); iota(c.begin(),c.end(),0);
  while(true){
    // normal: a_j = cofactor of [x_i - x_0] matrix (d-1 rows, d cols)
    vector<vector<ll>> D(d-1, vector<ll>(d)); for(int i=1;i<d;i++) for(int j=0;j<d;j++) D[i-1][j]=((c[i]>>j)&1)-((c[0]>>j)&1);
    vector<ll> a(d); bool nz=false; for(int j=0;j<d;j++){ vector<vector<ll>> M; for(int i=0;i<d-1;i++){ vector<ll> r; for(int k=0;k<d;k++) if(k!=j) r.push_back(D[i][k]); M.push_back(r);} a[j]=((j%2)?-1:1)*det(M); if(a[j]) nz=true; }
    if(nz){ ll g=0; for(ll x:a) g=__gcd(g,llabs(x)); for(ll&x:a) x/=g; int fnz=0; while(!a[fnz]) fnz++; if(a[fnz]<0) for(ll&x:a) x=-x; ll b=0; for(int j=0;j<d;j++) if(c[0]>>j&1) b+=a[j];
      vector<ll> key=a; key.push_back(b); if(!seenH.count(key)){ seenH[key]=1; HP h{0,0,0,true}; for(ll x:a) if(llabs(x)>1) h.pm1=false; for(int x=0;x<N;x++){ ll s=0; for(int j=0;j<d;j++) if(x>>j&1) s+=a[j]; if(s==b) h.on|=1u<<x; else if(s<b) h.below|=1u<<x; else h.above|=1u<<x; } HPs.push_back(h);} }
    int i=d-1; while(i>=0&&c[i]==N-d+i) i--; if(i<0) break; c[i]++; for(int j=i+1;j<d;j++) c[j]=c[j-1]+1; }
  vector<HP> bad; for(auto&h:HPs) if(!h.pm1) bad.push_back(h);
  fprintf(stderr,"hyperplanes %zu non-pm1 %zu\n",HPs.size(),bad.size());
  unordered_set<U> seen; vector<U> fr; U c0=canon(full); seen.insert(c0); fr.push_back(c0); long npass=0;
  while(!fr.empty()){ vector<U> nw;
    for(U m:fr){
      // test
      bool ok=true; for(auto&h:bad){ U on=m&h.on; if(__builtin_popcount(on)<d) continue; if((m&h.above)&&(m&h.below)) continue; if(rankmask(on,0)==d-1){ ok=false; break; } }
      if(ok){ printf("%u\n",m); npass++; }
      for(int x=0;x<N;x++) if(m>>x&1){ U c2=m&~(1u<<x); if(__builtin_popcount(c2)<=d) continue; U cc=canon(c2); if(seen.count(cc)) continue; if(rankmask(cc,0)<d) continue; seen.insert(cc); nw.push_back(cc);} }
    fr=nw; fprintf(stderr,"level %zu total %zu pass %ld\n",fr.size(),seen.size(),npass); }
}
