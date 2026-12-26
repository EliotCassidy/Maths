// for each polytope: 2-IDP and 3-IDP, facets of all coordinate projections (max |normal entry|), and exact coverage of random points by unimodular simplices
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <set>
#include <map>
#include <random>
#include <string>
#include <numeric>
#include <algorithm>
using namespace std; typedef long long ll; typedef vector<int> Vi;
static ll det(vector<vector<ll>> a){int n=a.size(); ll s=1,pr=1; for(int k=0;k<n-1;k++){ if(!a[k][k]){int p=k+1; while(p<n&&!a[p][k]) p++; if(p==n) return 0; swap(a[p],a[k]); s=-s;} for(int i=k+1;i<n;i++) for(int j=k+1;j<n;j++) a[i][j]=(a[i][j]*a[k][k]-a[i][k]*a[k][j])/pr; pr=a[k][k];} return n?s*a[n-1][n-1]:1;}
int main(int c,char**v){ int np=atoi(v[1]); mt19937 g(atoi(v[2])); char nm[99]; int D,n; long tot=0,ntr=0,unc=0,faces=0,badidp=0,badf=0; map<int,long> hd; while(scanf("%98s %d %d",nm,&D,&n)==3){ Vi P(n); for(int&x:P) scanf("%d",&x); bool ctrl=nm[0]!='h'; 
  // IDP 2,3: every integral point of kP is found from simplices? use: h in kP integral <=> tested through simplices below
  vector<vector<int>> pts; vector<int> den; if(!strcmp(nm,"C10P")){pts.push_back({6,5,4,4,4}); den.push_back(10);} 
  for(int t=0;t<np;t++){ int k=(t%2)?D+1:min(n,2*D); vector<int> s(P); shuffle(s.begin(),s.end(),g); vector<int> p(D,0); int N=0; for(int i=0;i<k;i++){int w=1+g()%(t%3?9:3); N+=w; for(int j=0;j<D;j++) p[j]+=w*(s[i]>>j&1);} pts.push_back(p); den.push_back(N);} 
  if(!strcmp(nm,"K4")){pts.push_back({1,1,1}); den.push_back(2);} int m=pts.size(); vector<char> cov(m,0),first(m,0); // first: 1 unimodular first, 2 not
  set<Vi> h2,s2; int sel[8]; vector<Vi> grid; { int T=1; for(int j=0;j<D;j++) T*=3; for(int x=0;x<T;x++){Vi h; int y=x; for(int j=0;j<D;j++){h.push_back(y%3); y/=3;} grid.push_back(h);} } vector<char> in2(grid.size(),0),sp2(grid.size(),0); for(int a=0;a<n;a++) for(int b=a;b<n;b++){int x=0,q=1; for(int j=0;j<D;j++){x+=q*((P[a]>>j&1)+(P[b]>>j&1)); q*=3;} sp2[x]=1;}
  for(int i=0;i<=D;i++) sel[i]=i; for(;;){ vector<vector<ll>> A(D+1,vector<ll>(D+1)); for(int i=0;i<=D;i++){A[i][0]=1; for(int j=0;j<D;j++) A[i][j+1]=P[sel[i]]>>j&1;} ll d=det(A); if(d){ // adjugate by cofactors: b_i = det(row i replaced)
        vector<vector<ll>> co(D+1,vector<ll>(D+1)); for(int i=0;i<=D;i++) for(int j=0;j<=D;j++){vector<vector<ll>> M; for(int x=0;x<=D;x++) if(x!=i){vector<ll> r; for(int y=0;y<=D;y++) if(y!=j) r.push_back(A[x][y]); M.push_back(r);} co[i][j]=((i+j)&1?-1:1)*det(M)*(d<0?-1:1);} ll ad=llabs(d);
        for(int t=0;t<m;t++){ if(cov[t]&&first[t]) continue; bool ok=true; for(int i=0;i<=D&&ok;i++){ll b=co[i][0]*den[t]; for(int j=0;j<D;j++) b+=co[i][j+1]*pts[t][j]; if(b<0) ok=false;} if(ok){ if(!first[t]) first[t]=ad==1?1:2; if(ad==1) cov[t]=1; } }
        if(ad>1) for(size_t x=0;x<grid.size();x++) if(!in2[x]&&!sp2[x]){bool ok=true; for(int i=0;i<=D&&ok;i++){ll b=co[i][0]*2; for(int j=0;j<D;j++) b+=co[i][j+1]*grid[x][j]; if(b<0) ok=false;} if(ok) in2[x]=1;} }
     int i=D; while(i>=0&&sel[i]==n-1-(D-i)) i--; if(i<0) break; sel[i]++; for(int k=i+1;k<=D;k++) sel[k]=sel[k-1]+1; }
  int bi=0; for(size_t x=0;x<grid.size();x++) bi+=in2[x]&&!sp2[x]; 
  // facets of coordinate projections
  int mx=0; for(int I=1;I<(1<<D);I++){ Vi J; for(int j=0;j<D;j++) if(I>>j&1) J.push_back(j); int k=J.size(); if(k<3) continue; set<int> Q; for(int x:P) Q.insert(x&I); Vi q(Q.begin(),Q.end()); int N=q.size(); Vi z(k); iota(z.begin(),z.end(),0); if(N<k) continue; for(;;){ vector<ll> a(k); bool nz=false; ll gg=0; for(int j=0;j<k;j++){vector<vector<ll>> M; for(int r=1;r<k;r++){vector<ll> w; for(int y=0;y<k;y++) if(y!=j) w.push_back((q[z[r]]>>J[y]&1)-(q[z[0]]>>J[y]&1)); M.push_back(w);} a[j]=(j&1?-1:1)*det(M); gg=gcd(gg,llabs(a[j]));} if(gg){ ll big=0; for(ll&x:a){x/=gg; big=max(big,llabs(x));} if(big>mx){ bool p=false,ng=false; for(int x:q){ll s=0; for(int j=0;j<k;j++) s+=a[j]*((x>>J[j]&1)-(q[z[0]]>>J[j]&1)); if(s>0)p=true; if(s<0)ng=true;} if(!(p&&ng)) mx=big; } }
       int i=k-1; while(i>=0&&z[i]==N-k+i) i--; if(i<0) break; z[i]++; for(int y=i+1;y<k;y++) z[y]=z[y-1]+1; } }
  int u=0,nt=0,un=0; for(int t=0;t<m;t++){ u++; if(first[t]==2) nt++; if(!cov[t]) un++; if(!first[t]) printf("POINT OUTSIDE?\n"); }
  if(ctrl) printf("control %s: points %d non-trivial %d uncovered %d; bad degree-2 points %d; max normal entry of a facet of a coordinate projection %d\n",nm,u,nt,un,bi,mx); else {faces++; hd[D]++; tot+=u; ntr+=nt; unc+=un; badidp+=bi>0; badf+=mx>1; if(un||bi||mx>1) printf("ALARM %s D %d uncovered %d idp %d normal %d\n",nm,D,un,bi,mx);} }
 printf("faces %ld (",faces); for(auto&x:hd) printf(" dim%d:%ld",x.first,x.second); printf(" ) points %ld non-trivial %ld uncovered %ld; faces failing IDP2 %ld; faces with a projected normal >1: %ld\n",tot,ntr,unc,badidp,badf); }
