// Exact check of M_i = N_i + (class of two elements) with disjoint classes {a,b}, {c,d}, on q+4 elements, in every degree.
// Only the grid positions of the q other elements matter, see twin_classes.md. Compile with -DNN=8, 9, ... Usage: ./grid SECONDS [STRIDE]
// CONTROL=1 in the environment also admits the forbidden M(K4) pattern, for which some pairs must stay unresolved.
// Exact cover proof, as in ../eight/cover.cpp. Show that each rational target strictly inside all facets has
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
#include <set>
#include <functional>
using namespace std; typedef unsigned U; typedef long long ll; typedef __int128 I;
#define pc __builtin_popcount
#ifndef NN
#define NN 9
#endif
const int n=NN;int R=4;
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
struct Pair{Pair(){}vector<U> C;vector<Form> S;vector<vector<char>> d;int nf;vector<Form> eq;long nodes=0;long lim;int two=0;string fail;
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



// position of r on one side: 0 parallel to special 0, 1 parallel to special 1, 2 on the line of both, else (i,j) lines through each
const int q=n-4;typedef array<signed char,2*q> St; // i[r],j[r]; -1 loop, 0 common line, >0 other lines
struct Side{vector<array<bool,2>> ok;vector<pair<U,array<int,3>>> F;}; // F: set in R, coefficient of specials 0/1, rank
int main(int c,char**v){R=4;double secs=atof(v[1]);long stride=c>2?atol(v[2]):1;vector<St> all;
  auto norm=[&](St s){for(int t=0;t<2;t++){int m[32]={0},k=0;for(int r=0;r<q;r++){auto&x=s[t*q+r];if(x>0){if(!m[(int)x])m[(int)x]=++k;x=m[(int)x];}}}return s;};
  auto grid=[&](const St&s){for(int a=0;a<q;a++)for(int b=0;b<q;b++)for(int d=0;d<q;d++)if(s[a]>0&&s[d]>0&&s[b]==s[a]&&s[q+b]!=s[q+a]&&s[q+d]==s[q+a]&&s[d]!=s[a])for(int e=0;e<q;e++)if(s[e]==s[d]&&s[q+e]==s[q+b])return true;return false;};
  {St s;s.fill(0);function<void(int,int,int)> go=[&](int r,int I,int J){if(r==q){if(getenv("CONTROL")||!grid(s))all.push_back(s);return;}
      s[r]=-1;s[q+r]=0;go(r+1,I,J);s[r]=0;s[q+r]=-1;go(r+1,I,J);s[r]=0;s[q+r]=0;go(r+1,I,J);for(int i=1;i<=I+1;i++)for(int j=1;j<=J+1;j++){s[r]=i;s[q+r]=j;go(r+1,max(I,i),max(J,j));}s[r]=s[q+r]=0;};go(0,0,0);}
  auto sw=[&](const St&s){St o;for(int r=0;r<q;r++){o[r]=s[q+r];o[q+r]=s[r];}return norm(o);};
  vector<St> lab,rep;{set<St> done;for(auto&s:all){St z=sw(s);if(!(z<s))lab.push_back(s);if(done.count(s))continue;rep.push_back(s);for(int t=0;t<2;t++){const St&x=t?z:s;vector<int> p(q);iota(p.begin(),p.end(),0);do{St o;for(int r=0;r<q;r++){o[p[r]]=x[r];o[q+p[r]]=x[q+r];}done.insert(norm(o));}while(next_permutation(p.begin(),p.end()));}}}
  fprintf(stderr,"q=%d positions %zu, modulo swap %zu, representatives %zu\n",q,all.size(),lab.size(),rep.size());
  vector<U> prs;for(int a=0;a<q;a++)for(int b=a+1;b<q;b++)prs.push_back(1u<<a|1u<<b);
  auto side=[&](const St&s){Side o;for(U x:prs){int a=__builtin_ctz(x),b=31-__builtin_clz(x);array<bool,2> k;for(int t=0;t<2;t++){int i=s[t*q+a],j=s[t*q+b];k[t]=i>=0&&j>=0&&i!=j;}o.ok.push_back(k);}
    U Z=0;set<U> cls;for(int r=0;r<q;r++){if(s[r]<=0&&s[q+r]<=0)Z|=1u<<r;else{U k=0;for(int t=0;t<q;t++)if(s[t]==s[r]&&s[q+t]==s[q+r])k|=1u<<t;cls.insert(k);}}if(Z)cls.insert(Z);for(U k:cls)o.F.push_back({k,{0,0,1}});
    for(int t=0;t<2;t++){U par=0;for(int r=0;r<q;r++)if(s[t*q+r]<0)par|=1u<<r;if(par)o.F.push_back({par,{t==0,t==1,1}});for(int i=1;i<=q;i++){U L=0;for(int r=0;r<q;r++)if(s[t*q+r]==i)L|=1u<<r;if(L)o.F.push_back({L|par,{t==0,t==1,2}});}}return o;};
  vector<Side> S2;for(auto&s:lab)S2.push_back(side(s));
  auto t0=chrono::steady_clock::now();atomic<long> nx(0),np(0),sk(0),ok(0),bad(0),two(0),nd(0),mx(0);mutex mu;vector<thread> th;long tot=(long)rep.size()*lab.size();
  for(int t=0;t<8;t++)th.emplace_back([&]{long li=-1;Side A;for(;;){long i=nx.fetch_add(stride);if(i>=tot)break;if((i/stride)%4096==0&&chrono::duration<double>(chrono::steady_clock::now()-t0).count()>secs){if(nx.exchange(2e18)<tot)fprintf(stderr,"TIMEOUT at %ld of %ld\n",i,tot);break;}long ri=i/lab.size();if(ri!=li){A=side(rep[ri]);li=ri;}const Side&B=S2[i%lab.size()];np++;
      // element order: R, side one specials (q,q+1), side two specials (q+2,q+3)
      Pair P;vector<Form> zero;for(size_t e=0;e<prs.size();e++)for(int x=0;x<2;x++)if(A.ok[e][x])for(int y=0;y<2;y++)if(B.ok[e][y])P.C.push_back(prs[e]|1u<<(q+x)|4u<<(q+y));
      if(P.C.empty()){sk++;continue;}bool fx=0;auto form=[&](U x,int r){Form f;f[0]=r*n-R*pc(x);for(int i=0;i<n;i++)f[i+1]=r-(x>>i&1?R:0);return f;};
      for(int e=0;e<n;e++){Form f;f.fill(0);f[0]=R;f[e+1]=R;P.S.push_back(f);P.d.push_back({});bool a0=0,a1=0;for(U b:P.C){bool z=b>>e&1;P.d.back().push_back(z);(z?a1:a0)=1;}if(!a0||!a1)fx=1;}
      for(int sd=0;sd<2&&!fx;sd++)for(auto&f:(sd?B:A).F){U x=f.first;for(int t=0;t<2;t++)if(f.second[t])x|=1u<<(q+2*sd+t);int r=f.second[2],m=0;Form g=form(x,r);if(find(P.S.begin(),P.S.end(),g)!=P.S.end()||find(zero.begin(),zero.end(),g)!=zero.end())continue;P.S.push_back(g);P.d.push_back({});for(U b:P.C){int z=r-pc(b&x);P.d.back().push_back(z);m=max(m,z);if(z<0)abort();}if(!m){P.S.pop_back();P.d.pop_back();zero.push_back(g);}}
      if(fx){sk++;continue;}P.eq={form((1u<<q)-1,2),form(3u<<q,1),form(12u<<q,1)};for(auto&g:zero)P.eq.push_back(g); // tight on every common base: an equality
     P.nf=P.S.size();
      bool r=P.run(20000);nd+=P.nodes;long w=mx;while(P.nodes>w&&!mx.compare_exchange_weak(w,P.nodes));if(P.two)two++;if(r)ok++;else bad++;
      if(!r||P.two){lock_guard<mutex> g(mu);printf("%s",r?"TWO":"BAD");for(const St*s:{&rep[ri],&lab[i%lab.size()]}){printf(" |");for(int r=0;r<q;r++)printf(" %d,%d",(*s)[r],(*s)[q+r]);}puts("");}}});
  for(auto&t:th)t.join();fprintf(stderr,"pairs %ld reducible %ld covered %ld needing two bases %ld unresolved %ld nodes %ld max %ld\n",np.load(),sk.load(),ok.load(),two.load(),bad.load(),nd.load(),mx.load());return bad.load()!=0;}
