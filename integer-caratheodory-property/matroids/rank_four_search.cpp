// See rank_four.md. Adversarial climb for targets with no removable single base. Bounded evidence only.
// clang++ -O3 -std=c++17 -DNN=9 rank_four_search.cpp -o search && ./search SEED SECONDS RANK   (NN is the number of elements)
#include <random>
#include <set>
#include <unordered_set>
#include <functional>
#include <chrono>
#include <cmath>
// Exact cover proof. For a pair of matroids on 8 elements show that each rational target strictly inside all facets has
// a removal ending on a smaller face: one base with slack one at the first facet hit, or two bases with a unimodular
// 2x2 slack matrix. Branch on the failure of removals that work at a sample point. All linear algebra is integral.
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <iostream>
#include <thread>
#include <mutex>
#include <atomic>
#include <numeric>
#include <array>
#include <map>
#include <chrono>
using namespace std; typedef unsigned U; typedef long long ll; typedef __int128 I;
#define pc __builtin_popcount
#ifndef NN
#define NN 9
#endif
const int n=NN;int R=4;const U FULL=(1u<<NN)-1;
struct Mt{array<char,(1<<NN)> r;vector<U> F,comp;vector<U> B;};
bool conn(const array<char,(1<<NN)>&r,U lo,U S){auto f=[&](U x){return r[x|lo]-r[lo];};if(!S)return 0;U l=S&-S;for(U x=(S-1)&S;x;x=(x-1)&S)if((x&l)&&f(x)+f(S&~x)==f(S))return 0;return 1;}
Mt mk(const vector<U>&bb){Mt m;m.r.fill(0);m.B=bb;for(U x=0;x<(1u<<n);x++)for(U b:m.B)m.r[x]=max(m.r[x],(char)pc(x&b));
  U left=FULL;while(left){U l=left&-left,best=left;for(U x=left;x;x=(x-1)&left)if((x&l)&&m.r[x]+m.r[FULL&~x]==R&&pc(x)<pc(best))best=x;m.comp.push_back(best);left&=~best;}
  for(U C:m.comp)for(U x=(C-1)&C;x;x=(x-1)&C){bool fl=1;for(int e=0;e<n;e++)if(!(x>>e&1)&&m.r[x|1u<<e]==m.r[x])fl=0;if(fl&&conn(m.r,0,x)&&conn(m.r,x,C&~x))m.F.push_back(x);}return m;}
typedef array<ll,NN+1> Form;            // c0 + sum c_i u_i,  w_i = 1+u_i, everything multiplied by R
struct Row{array<ll,NN+2> a;int id;};  // a[0]+a[n+1]*eps constant, a[1..8] nonbasic columns
struct Over{};
ll chk(I x){if(x>(I)4e18||x<-(I)4e18)throw Over();return (ll)x;}
struct Dict{ll D=1;vector<Row> rows;array<int,NN+1> nb;int nid;
  void init(){rows.clear();D=1;for(int i=1;i<=n;i++)nb[i]=i;nid=n+1;}
  array<ll,NN+2> expr(const Form&f,ll eps){array<I,NN+2> v;v.fill(0);v[0]=(I)f[0]*D;v[n+1]=(I)eps*D;for(int j=1;j<=n;j++)if(nb[j]<=n)v[j]+=(I)f[nb[j]]*D;for(auto&r:rows)if(r.id<=n&&f[r.id])for(int j=0;j<n+2;j++)v[j]+=(I)f[r.id]*r.a[j];array<ll,NN+2> o;for(int j=0;j<n+2;j++)o[j]=chk(v[j]);return o;}
  void add(const Form&f,ll eps){Row r;r.a=expr(f,eps);r.id=nid++;rows.push_back(r);} // f+eps*epsilon>=0
  bool solve(){for(int it=0;;it++){int br=-1;for(int i=0;i<(int)rows.size();i++){auto&a=rows[i].a;if(a[0]<0||(a[0]==0&&a[n+1]<0))if(br<0||rows[i].id<rows[br].id)br=i;}if(br<0)return true;
      int bc=-1;for(int j=1;j<=n;j++)if(rows[br].a[j]>0&&(bc<0||nb[j]<nb[bc]))bc=j;if(bc<0)return false;pivot(br,bc);if(it>2000)throw Over();}}
  void pivot(int i,int j){ll p=rows[i].a[j];auto o=rows[i].a; // x_i=(o+...)/D ; solve for column j. p>0
    for(int k=0;k<(int)rows.size();k++)if(k!=i){auto&a=rows[k].a;ll q=a[j];for(int t=0;t<n+2;t++)if(t!=j)a[t]=chk(((I)a[t]*p-(I)q*o[t])/D);a[j]=q;}
    auto&a=rows[i].a;for(int t=0;t<n+2;t++)a[t]=t==j?D:-o[t];D=p;swap(rows[i].id,nb[j]);}
  void point(double*u,double eps){for(int j=0;j<=n;j++)u[j]=0;u[0]=1;for(auto&r:rows)if(r.id<=n)u[r.id]=(r.a[0]+eps*r.a[n+1])/(double)D;}};
struct Pair{vector<U> C;vector<Form> S;vector<vector<char>> d;int nf;vector<Form> eq;long nodes=0;long lim;int two=0;string fail;
  Pair(const Mt&A,const Mt&B){for(U x:A.B)if(binary_search(B.B.begin(),B.B.end(),x))C.push_back(x);
    auto form=[&](U x,int r){Form f;f[0]=r*n-R*pc(x);for(int i=0;i<n;i++)f[i+1]=r-(x>>i&1?R:0);return f;}; // R*(r k - w(x)), R k = 8+sum u
    for(int e=0;e<n;e++){Form f;f.fill(0);f[0]=R;f[e+1]=R;S.push_back(f);d.push_back({});for(U b:C)d.back().push_back(b>>e&1);}
    for(const Mt*M:{&A,&B}){for(U x:M->F){Form f=form(x,M->r[x]);if(find(S.begin(),S.end(),f)!=S.end())continue;S.push_back(f);d.push_back({});for(U b:C)d.back().push_back(M->r[x]-pc(x&b));}
      if(M->comp.size()>1)for(U c:M->comp)eq.push_back(form(c,M->r[c]));}
    nf=S.size();}
  static Form comb(const Form&a,ll x,const Form&b,ll y){Form f;ll g=0;for(int i=0;i<n+1;i++){f[i]=a[i]*x+b[i]*y;g=std::gcd(g,llabs(f[i]));}if(g>1)for(ll&z:f)z/=g;return f;}
  bool rec(Dict D){ // true if region covered
    if(!D.solve())return true;if(++nodes>lim){fail="nodes";return false;}
    double u[NN+1];D.point(u,1e-4);vector<double> s(nf);for(int i=0;i<nf;i++){double z=S[i][0];for(int j=1;j<n+1;j++)z+=S[i][j]*u[j];s[i]=z;}
    int bv=-1,bn=99;double mg=-1;for(int v=0;v<(int)C.size();v++){double m1=1e18;for(int i=0;i<nf;i++)if(d[i][v]==1)m1=min(m1,s[i]);int cnt=0;bool ok=1;double g=1e18;for(int i=0;i<nf;i++)if(d[i][v]>1){cnt++;if(s[i]<d[i][v]*m1-1e-9)ok=0;}if(ok&&cnt<bn){bn=cnt;bv=v;}}
    if(bv>=0){int v=bv;for(int g=0;g<nf;g++)if(d[g][v]>1){Dict E=D;for(int f=0;f<nf;f++)if(d[f][v]==1)E.add(comb(S[f],d[g][v],S[g],-1),-1);if(!rec(E))return false;}return true;}
    // two bases
    two++;int best=1e9,bU=0,bV=0,bF=0,bH=0;int m=C.size();
    for(int x=0;x<m;x++)for(int y=x+1;y<m;y++)for(int f=0;f<nf;f++){int a=d[f][x],b=d[f][y];if(!a&&!b)continue;for(int h=f+1;h<nf;h++){int c=d[h][x],e=d[h][y];int det=a*e-b*c;if(det!=1&&det!=-1)continue;double p=(e*s[f]-b*s[h])*det,q=(a*s[h]-c*s[f])*det;if(p<-1e-9||q<-1e-9)continue;bool ok=1;int cn=0;for(int g=0;g<nf&&ok;g++){int i=d[g][x],j=d[g][y];if(!i&&!j)continue;if(s[g]<i*p+j*q-1e-9)ok=0;cn++;}if(ok&&cn<best){best=cn;bU=x;bV=y;bF=f;bH=h;}}}
    if(best==1e9){fail="none";for(int j=1;j<n+1;j++)fail+=" "+to_string(1+u[j]);return false;}
    int x=bU,y=bV,f=bF,h=bH;ll a=d[f][x],b=d[f][y],c=d[h][x],e=d[h][y],det=a*e-b*c;Form p=comb0(S[f],e*det,S[h],-b*det),q=comb0(S[h],a*det,S[f],-c*det);
    vector<Form> cond={p,q};for(int g=0;g<nf;g++)if(g!=f&&g!=h&&(d[g][x]||d[g][y])){Form z=S[g];for(int i=0;i<n+1;i++)z[i]-=d[g][x]*p[i]+d[g][y]*q[i];cond.push_back(z);}
    Dict E=D;for(auto&z:cond){Form neg;ll G=0;for(int i=0;i<n+1;i++){neg[i]=-z[i];G=std::gcd(G,llabs(z[i]));}if(!G)continue;for(ll&t:neg)t/=G;Dict K=E;K.add(neg,-1);if(!rec(K))return false;for(ll&t:neg)t=-t;E.add(neg,0);if(!E.solve())return true;}
    return true;}
  static Form comb0(const Form&a,ll x,const Form&b,ll y){Form f;for(int i=0;i<n+1;i++)f[i]=a[i]*x+b[i]*y;return f;}
  bool run(long L){lim=L;Dict D;D.init();for(int i=n;i<nf;i++){Form f=S[i];f[0]-=R;D.add(f,0);}for(auto f:eq){D.add(f,0);for(ll&z:f)z=-z;D.add(f,0);}try{return rec(D);}catch(Over&){fail="overflow";return false;}}};

namespace G{

mt19937_64 rng;
int ri(int a){return rng()%a;} double rd(){return (rng()>>11)*(1.0/9007199254740992.0);}
struct Mat{int n,r; vector<char> b; vector<U> L;
  void lst(){L.clear();for(U x=0;x<(1u<<n);x++)if(b[x])L.push_back(x);} };
bool axioms(const Mat&M){ for(U A:M.L)for(U B:M.L){U a=A&~B;for(U x=a;x;x&=x-1){U e=x&-x;bool ok=0;for(U y=B&~A;y;y&=y-1)if(M.b[(A^e)|(y&-y)]){ok=1;break;}if(!ok)return 0;}}return 1;}
bool sbo(const Mat&M){
  for(size_t i=0;i<M.L.size();i++)for(size_t j=i+1;j<M.L.size();j++){
    U A=M.L[i],B=M.L[j];int a[8],c[8],d=0,q=0;for(U x=A&~B;x;x&=x-1)a[d++]=__builtin_ctz(x);for(U x=B&~A;x;x&=x-1)c[q++]=__builtin_ctz(x);
    if(d<=1)continue;
    vector<U> S(1<<d);S[0]=A;int used=0;
    function<bool(int)> go=[&](int k)->bool{ if(k==d)return true;
      for(int t=0;t<d;t++)if(!(used>>t&1)){U sw=(1u<<a[k])|(1u<<c[t]);bool ok=1;for(int s=0;s<(1<<k);s++){U z=S[s]^sw;if(!M.b[z]){ok=0;break;}S[s|(1<<k)]=z;}
        if(ok){used|=1<<t;if(go(k+1))return true;used&=~(1<<t);}}
      return false;};
    if(!go(0))return false;}
  return true;}
Mat paving(int n,int r,int tries,int maxh){ // random paving
  Mat M;M.n=n;M.r=r;vector<U> H;for(int t=0;t<tries;t++){int h=r+ri(maxh-r+1);if(h>=n)h=n-1;U x=0;while(__builtin_popcount(x)<h)x|=1u<<ri(n);bool ok=1;for(U y:H)if(__builtin_popcount(x&y)>r-2){ok=0;break;}if(ok)H.push_back(x);}
  M.b.assign(1u<<n,0);for(U x=0;x<(1u<<n);x++)if(__builtin_popcount(x)==r){bool ok=1;for(U y:H)if((x&~y)==0){ok=0;break;}M.b[x]=ok;}M.lst();return M;}
Mat dual(const Mat&M){Mat D;D.n=M.n;D.r=M.n-M.r;D.b.assign(1u<<M.n,0);U f=(1u<<M.n)-1;for(U x:M.L)D.b[f^x]=1;D.lst();return D;}
Mat trunc(const Mat&M){Mat D;D.n=M.n;D.r=M.r-1;D.b.assign(1u<<M.n,0);for(U x:M.L)for(U y=x;y;y&=y-1)D.b[x^(y&-y)]=1;D.lst();return D;}
Mat dsum(const Mat&A,const Mat&B){Mat D;D.n=A.n+B.n;D.r=A.r+B.r;D.b.assign(1u<<D.n,0);for(U x:A.L)for(U y:B.L)D.b[x|(y<<A.n)]=1;D.lst();return D;}
Mat induce(const Mat&N,int n,const vector<U>&adj){ // adj[e]=ports mask; bases: r-sets matchable onto a base of N
  Mat D;D.n=n;D.r=N.r;D.b.assign(1u<<n,0);
  // reach[x]= set of port sets matched by x
  function<void(int,U,U,int)> go; vector<set<U>> dummy;
  unordered_set<ll> seen;
  go=[&](int e,U x,U p,int c){ if(c==N.r){if(N.b[p])D.b[x]=1;return;} if(e==n||n-e<N.r-c)return; ll key=((ll)e<<50)|((ll)x<<25)|p;if(!seen.insert(key).second)return;
    go(e+1,x,p,c);for(U y=adj[e]&~p;y;y&=y-1)go(e+1,x|(1u<<e),p|(y&-y),c+1);};
  go(0,0,0,0);D.lst();return D;}
Mat uniform(int n,int r){Mat M;M.n=n;M.r=r;M.b.assign(1u<<n,0);for(U x=0;x<(1u<<n);x++)M.b[x]=__builtin_popcount(x)==r;M.lst();return M;}
Mat core(){ // SBO core, usually nongammoid
  for(;;){int t=ri(6);Mat M; if(t<=1)M=paving(6+ri(3),3,60,4);else if(t==2)M=paving(8,4,200,5);else if(t==3)M=paving(7,3,200,3);else if(t==4)M=dual(paving(7,3,100,4));else M=paving(9,3,200,4);
    if(M.L.size()<4)continue; if(sbo(M))return M;}}
Mat gen(int n,int r){
  for(int it=0;;it++){Mat N; int t=ri(5); N=core(); if(t==0){Mat G=uniform(2+ri(2),1);if(N.n+G.n<=12)N=dsum(N,G);} 
    if(ri(4)==0&&N.r>2)N=trunc(N);
    int nn=n; bool du=0; if(N.r!=r){ if(N.r==n-r)du=1; else if(N.r>r){while(N.r>r)N=trunc(N);} else {while(N.r<r&&N.n<14){Mat G=uniform(1+ri(3),1);N=dsum(N,G);} if(N.r!=r)continue;} }
    vector<U> adj(n,0); int dens=ri(4); vector<int> pm(max(N.n,n));iota(pm.begin(),pm.end(),0);shuffle(pm.begin(),pm.end(),rng);
    for(int e=0;e<n;e++){ int p=pm[e]; if(p>=N.n)p=ri(N.n); adj[e]|=1u<<p; if(ri(10)<dens*2)adj[e]|=1u<<ri(N.n); if(ri(10)<dens)adj[e]|=1u<<ri(N.n);}
    Mat D=induce(N,n,adj); if(D.L.size()<3)continue; if(du)D=dual(D); if(D.r!=r)continue; return D;}}

bool tighten(const Mat&M,Mat&D){ // cap a random set A
  D=M;int n=M.n;U a=0;int s=2+ri(n-2);while(__builtin_popcount(a)<s)a|=1u<<ri(n);int mx=0;for(U x:M.L)mx=max(mx,__builtin_popcount(x&a));if(mx<=1&&ri(2))return 0;for(U x:M.L)if(__builtin_popcount(x&a)==mx)D.b[x]=0;D.lst();return D.L.size()>=6&&D.L.size()<M.L.size()&&axioms(D)&&sbo(D);}
bool relax(const Mat&M,Mat&D){D=M;int n=M.n;for(int t=0;t<50;t++){U x=0;while(__builtin_popcount(x)<M.r)x|=1u<<ri(n);if(!D.b[x]){D.b[x]=1;D.lst();if(axioms(D)&&sbo(D))return 1;D=M;}}return 0;}

}

// score of a target: number of common bases whose removal ends exactly on a slack-one facet
struct Ev{int safe;bool valid;};
bool connected(const Mt&m){return m.comp.size()==1;}
Ev eval(Pair&P,const vector<ll>&w){int nf=P.nf;ll W=0;for(ll z:w)W+=z;vector<ll> s(nf);for(int i=0;i<nf;i++){ll z=P.S[i][0]; // S in terms of u=w-1, scaled by R
    for(int j=0;j<n;j++)z+=P.S[i][j+1]*(w[j]-1);s[i]=z;if(z<=0)return{0,false};}
  int c=0;for(size_t v=0;v<P.C.size();v++){ll m1=1e18;for(int i=0;i<nf;i++)if(P.d[i][v]==1)m1=min(m1,s[i]);bool ok=1;for(int i=0;i<nf&&ok;i++)if(P.d[i][v]>1&&s[i]<P.d[i][v]*m1)ok=0;c+=ok;}return{c,true};}
int main(int c,char**v){long seed=atol(v[1]);double secs=atof(v[2]);R=atoi(v[3]);auto&g=G::rng;g.seed(seed);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  long ev=0,zero=0,cov=0,none=0,lim=0,cl=0;map<int,int> h;
  while(el()<secs){cl++;G::Mat A=G::gen(n,R),B=G::gen(n,R);vector<ll> w(n,1);int cur=1e6,st=0,best=1e6;
    while(el()<secs&&st<250){G::Mat A2=A,B2=B;auto w2=w;int q=g()%8;if(q<5){G::Mat D;G::Mat&X=g()%2?A2:B2;if(!(q<4?G::tighten(X,D):G::relax(X,D))){st++;continue;}X=D;}else if(q<7){w2[g()%n]=1+g()%4;}else{fill(w2.begin(),w2.end(),1);}
      sort(A2.L.begin(),A2.L.end());sort(B2.L.begin(),B2.L.end());Mt a=mk(A2.L),b=mk(B2.L);st++;if(!connected(a)||!connected(b))continue;Pair P(a,b);if(P.C.size()<6)continue;bool fx=0;for(auto&d:P.d)if(*max_element(d.begin(),d.end())==0)fx=1;if(fx)continue;auto e=eval(P,w2);if(!e.valid)continue;ev++;
      if(e.safe<=cur||g()%25==0){if(e.safe<cur)st=0;cur=e.safe;A=A2;B=B2;w=w2;}best=min(best,e.safe);
      if(e.safe==0){zero++;bool r=P.run(4000);if(r)cov++;else if(P.fail.substr(0,4)=="none")none++;else lim++;
        if(!r||zero<=2){printf("TWO n=%d R=%d %s w=",n,R,r?"covered":P.fail.c_str());for(ll z:w2)printf("%lld ",z);printf("A=");for(U x:A2.L)printf("%u ",x);printf("B=");for(U x:B2.L)printf("%u ",x);puts("");fflush(stdout);}break;}}
    h[min(best,20)]++;}
  printf("n=%d R=%d seed %ld climbs %ld evals %ld zero %ld covered %ld none %ld limit %ld | best:",n,R,seed,cl,ev,zero,cov,none,lim);for(auto&q:h)printf(" %d:%d",q.first,q.second);puts("");}
