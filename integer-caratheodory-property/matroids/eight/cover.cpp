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
const int n=8;int R=4;const U FULL=255;vector<U> T;
struct Mt{array<char,256> r;vector<U> F,comp;vector<U> B;};
bool conn(const array<char,256>&r,U lo,U S){auto f=[&](U x){return r[x|lo]-r[lo];};if(!S)return 0;U l=S&-S;for(U x=(S-1)&S;x;x=(x-1)&S)if((x&l)&&f(x)+f(S&~x)==f(S))return 0;return 1;}
Mt mk(const string&s){Mt m;m.r.fill(0);for(size_t i=0;i<T.size();i++)if(s[i]=='1')m.B.push_back(T[i]);for(U x=0;x<256;x++)for(U b:m.B)m.r[x]=max(m.r[x],(char)pc(x&b));
  U left=FULL;while(left){U l=left&-left,best=left;for(U x=left;x;x=(x-1)&left)if((x&l)&&m.r[x]+m.r[FULL&~x]==R&&pc(x)<pc(best))best=x;m.comp.push_back(best);left&=~best;}
  for(U C:m.comp)for(U x=(C-1)&C;x;x=(x-1)&C){bool fl=1;for(int e=0;e<n;e++)if(!(x>>e&1)&&m.r[x|1u<<e]==m.r[x])fl=0;if(fl&&conn(m.r,0,x)&&conn(m.r,x,C&~x))m.F.push_back(x);}return m;}
typedef array<ll,9> Form;            // c0 + sum c_i u_i,  w_i = 1+u_i, everything multiplied by R
struct Row{array<ll,10> a;int id;};  // a[0]+a[9]*eps constant, a[1..8] nonbasic columns
struct Over{};
ll chk(I x){if(x>(I)4e18||x<-(I)4e18)throw Over();return (ll)x;}
struct Dict{ll D=1;vector<Row> rows;array<int,9> nb;int nid;
  void init(){rows.clear();D=1;for(int i=1;i<=8;i++)nb[i]=i;nid=9;}
  array<ll,10> expr(const Form&f,ll eps){array<I,10> v;v.fill(0);v[0]=(I)f[0]*D;v[9]=(I)eps*D;for(int j=1;j<=8;j++)if(nb[j]<=8)v[j]+=(I)f[nb[j]]*D;for(auto&r:rows)if(r.id<=8&&f[r.id])for(int j=0;j<10;j++)v[j]+=(I)f[r.id]*r.a[j];array<ll,10> o;for(int j=0;j<10;j++)o[j]=chk(v[j]);return o;}
  void add(const Form&f,ll eps){Row r;r.a=expr(f,eps);r.id=nid++;rows.push_back(r);} // f+eps*epsilon>=0
  bool solve(){for(int it=0;;it++){int br=-1;for(int i=0;i<(int)rows.size();i++){auto&a=rows[i].a;if(a[0]<0||(a[0]==0&&a[9]<0))if(br<0||rows[i].id<rows[br].id)br=i;}if(br<0)return true;
      int bc=-1;for(int j=1;j<=8;j++)if(rows[br].a[j]>0&&(bc<0||nb[j]<nb[bc]))bc=j;if(bc<0)return false;pivot(br,bc);if(it>2000)throw Over();}}
  void pivot(int i,int j){ll p=rows[i].a[j];auto o=rows[i].a; // x_i=(o+...)/D ; solve for column j. p>0
    for(int k=0;k<(int)rows.size();k++)if(k!=i){auto&a=rows[k].a;ll q=a[j];for(int t=0;t<10;t++)if(t!=j){I z=(I)a[t]*p-(I)q*o[t];if(z%D)throw Over();a[t]=chk(z/D);};a[j]=q;}
    auto&a=rows[i].a;for(int t=0;t<10;t++)a[t]=t==j?D:-o[t];D=p;swap(rows[i].id,nb[j]);}
  void point(double*u,double eps){for(int j=0;j<=8;j++)u[j]=0;u[0]=1;for(auto&r:rows)if(r.id<=8)u[r.id]=(r.a[0]+eps*r.a[9])/(double)D;}};
struct Pair{vector<U> C;vector<Form> S;vector<vector<char>> d;int nf;vector<Form> eq;long nodes=0;long lim;int two=0;string fail;
  Pair(const Mt&A,const Mt&B){for(U x:A.B)if(binary_search(B.B.begin(),B.B.end(),x))C.push_back(x);
    auto form=[&](U x,int r){Form f;f[0]=r*8-R*pc(x);for(int i=0;i<8;i++)f[i+1]=r-(x>>i&1?R:0);return f;}; // R*(r k - w(x)), R k = 8+sum u
    for(int e=0;e<8;e++){Form f;f.fill(0);f[0]=R;f[e+1]=R;S.push_back(f);d.push_back({});for(U b:C)d.back().push_back(b>>e&1);}
    for(const Mt*M:{&A,&B}){for(U x:M->F){Form f=form(x,M->r[x]);if(find(S.begin(),S.end(),f)!=S.end())continue;S.push_back(f);d.push_back({});for(U b:C)d.back().push_back(M->r[x]-pc(x&b));}
      if(M->comp.size()>1)for(U c:M->comp)eq.push_back(form(c,M->r[c]));}
    nf=S.size();}
  static Form comb(const Form&a,ll x,const Form&b,ll y){Form f;ll g=0;for(int i=0;i<9;i++){f[i]=a[i]*x+b[i]*y;g=std::gcd(g,llabs(f[i]));}if(g>1)for(ll&z:f)z/=g;return f;}
  bool rec(Dict D){ // true if region covered
    if(!D.solve())return true;if(++nodes>lim){fail="nodes";return false;}
    double u[9];D.point(u,1e-4);vector<double> s(nf);for(int i=0;i<nf;i++){double z=S[i][0];for(int j=1;j<9;j++)z+=S[i][j]*u[j];s[i]=z;}
    int bv=-1,bn=99;double mg=-1;for(int v=0;v<(int)C.size();v++){double m1=1e18;for(int i=0;i<nf;i++)if(d[i][v]==1)m1=min(m1,s[i]);int cnt=0;bool ok=1;double g=1e18;for(int i=0;i<nf;i++)if(d[i][v]>1){cnt++;if(s[i]<d[i][v]*m1-1e-9)ok=0;}if(ok&&cnt<bn){bn=cnt;bv=v;}}
    if(bv>=0){int v=bv;for(int g=0;g<nf;g++)if(d[g][v]>1){Dict E=D;for(int f=0;f<nf;f++)if(d[f][v]==1)E.add(comb(S[f],d[g][v],S[g],-1),-1);if(!rec(E))return false;}return true;}
    // two bases
    two++;int best=1e9,bU=0,bV=0,bF=0,bH=0;int m=C.size();
    for(int x=0;x<m;x++)for(int y=x+1;y<m;y++)for(int f=0;f<nf;f++){int a=d[f][x],b=d[f][y];if(!a&&!b)continue;for(int h=f+1;h<nf;h++){int c=d[h][x],e=d[h][y];int det=a*e-b*c;if(det!=1&&det!=-1)continue;double p=(e*s[f]-b*s[h])*det,q=(a*s[h]-c*s[f])*det;if(p<-1e-9||q<-1e-9)continue;bool ok=1;int cn=0;for(int g=0;g<nf&&ok;g++){int i=d[g][x],j=d[g][y];if(!i&&!j)continue;if(s[g]<i*p+j*q-1e-9)ok=0;cn++;}if(ok&&cn<best){best=cn;bU=x;bV=y;bF=f;bH=h;}}}
    if(best==1e9){fail="none";for(int j=1;j<9;j++)fail+=" "+to_string(1+u[j]);return false;}
    int x=bU,y=bV,f=bF,h=bH;ll a=d[f][x],b=d[f][y],c=d[h][x],e=d[h][y],det=a*e-b*c;Form p=comb0(S[f],e*det,S[h],-b*det),q=comb0(S[h],a*det,S[f],-c*det);
    vector<Form> cond={p,q};for(int g=0;g<nf;g++)if(g!=f&&g!=h&&(d[g][x]||d[g][y])){Form z=S[g];for(int i=0;i<9;i++)z[i]-=d[g][x]*p[i]+d[g][y]*q[i];cond.push_back(z);}
    Dict E=D;for(auto&z:cond){Form neg;ll G=0;for(int i=0;i<9;i++){neg[i]=-z[i];G=std::gcd(G,llabs(z[i]));}if(!G)continue;for(ll&t:neg)t/=G;Dict K=E;K.add(neg,-1);if(!rec(K))return false;for(ll&t:neg)t=-t;E.add(neg,0);if(!E.solve())return true;}
    return true;}
  static Form comb0(const Form&a,ll x,const Form&b,ll y){Form f;for(int i=0;i<9;i++)f[i]=a[i]*x+b[i]*y;return f;}
  bool run(long L){lim=L;Dict D;D.init();for(int i=8;i<nf;i++){Form f=S[i];f[0]-=R;D.add(f,0);}for(auto f:eq){D.add(f,0);for(ll&z:f)z=-z;D.add(f,0);}try{return rec(D);}catch(Over&){fail="overflow";return false;}}};
int main(int c,char**v){double secs=atof(v[1]);long lim=atol(v[2]);int step=atoi(v[3]);if(c>4)R=atoi(v[4]);for(U x=0;x<256;x++)if(pc(x)==R)T.push_back(x);
  vector<string> L;string s;long k=0;while(getline(cin,s))if(s[0]!='#'&&k++%step==0)L.push_back(s);
  auto t0=chrono::steady_clock::now();atomic<long> nx(0),ok(0),bad(0),nd(0),tw(0),wt(0),mx(0);mutex mu;vector<thread> th;for(int t=0;t<8;t++)th.emplace_back([&]{map<string,Mt> cache;for(;;){long i=nx++;if(i>=(long)L.size())break;if(i%64==0&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()>secs){nx=1e15;break;}
      size_t K=T.size();string a=L[i].substr(0,K),b=L[i].substr(K+1,K);auto it=cache.find(a);if(it==cache.end())it=cache.emplace(a,mk(a)).first;Pair P(it->second,mk(b));bool r=P.run(lim);nd+=P.nodes;tw+=P.two;wt+=P.two>0;if(P.nodes>mx)mx=P.nodes;if(r)ok++;else{bad++;lock_guard<mutex> g(mu);printf("%s # %s\n",L[i].c_str(),P.fail.c_str());}}});
  for(auto&t:th)t.join();fprintf(stderr,"input %zu covered %ld unresolved %ld nodes %ld max %ld, pairs using two bases %ld, %.1fs\n",L.size(),ok.load(),bad.load(),nd.load(),mx.load(),wt.load(),chrono::duration<double>(chrono::steady_clock::now()-t0).count());}
