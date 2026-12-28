// lemma weak.types SEED SECONDS NODES RANK1 PLANT: exact integer test of Theorem 6 of multiweak_REPORT.md on all common
// bases of random systems without a good base, nodes on one side. Same system search as cert.cpp. Exit code 1 on a violation.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <fstream>
#include <ctime>
#include <cstring>
#include <map>
#include <string>
using namespace std;typedef unsigned long long u64;
struct Ty{int n;vector<int> l,B;};
struct Cand{int S,b;};
int main(int c,char**a){
  vector<Ty> ty;{ifstream f(a[1]);int n,k;while(f>>n>>k){Ty t;t.n=n;t.l.resize(k);for(auto&x:t.l)f>>x;for(int v=0;v<1<<n;v++)if(__builtin_popcount(v)==3){bool ok=true;for(int l:t.l)if((v&l)==v)ok=false;if(ok)t.B.push_back(v);}ty.push_back(t);}}
  mt19937 rng(atoi(a[2]));double lim=atof(a[3]);int t=atoi(a[4]),r=atoi(a[5]),plant=atoi(a[6]);clock_t t0=clock();auto now=[&]{return double(clock()-t0)/CLOCKS_PER_SEC;};
  int R=3*t+r,F=(1<<R)-1;long cntr[3]={};map<string,long> stat;int shown[3]={};long starts=0;auto rnd=[&](int k){return int(rng()%k);};
  while(now()<lim){
    starts++;vector<const Ty*> N(t);vector<int> ln(t),off(t+r+1);int E=0;vector<int> bl;vector<vector<int>> term(t);
    for(int i=0;i<t;i++){off[i]=E;for(;;){N[i]=&ty[rnd(ty.size())];if(t>2&&N[i]->n>8&&rnd(3))continue;ln[i]=N[i]->l[rnd(N[i]->l.size())];
        vector<vector<int>> op;int l=ln[i];for(int m:N[i]->l)for(int k:N[i]->l)if(m!=l&&k!=l&&m!=k&&(m&k)&&!(m&k&l)&&(m&l)&&(k&l)){int u=__builtin_ctz(m&k);int A=m&~l&~(1<<u),B=k&~l&~(1<<u);if(A&&B)op.push_back({u,__builtin_ctz(m&l),__builtin_ctz(k&l),__builtin_ctz(A),__builtin_ctz(B)});}
        if(op.empty())continue;term[i]=op[rnd(op.size())];break;}E+=N[i]->n;}
    for(int j=0;j<r;j++){off[t+j]=E;E+=2+rnd(3);}off[t+r]=E;if(E>62)continue;bl.resize(E);for(int&x:bl)x=rnd(R);
    if(plant){vector<int> tm;for(int i=0;i<t;i++){bl[off[i]+term[i][0]]=i;for(int k=1;k<5;k++)tm.push_back(off[i]+term[i][k]);}shuffle(tm.begin(),tm.end(),rng);for(size_t k=0;k<tm.size();k++)bl[tm[k]]=t+k/2;}
    int nd=t+r;vector<int> K0(E);int e=rnd(E),kind=rnd(3)!=0;
    vector<vector<Cand>> C(nd);
    auto cands=[&]{for(int i=0;i<nd;i++){C[i].clear();if(i<t){for(int B:N[i]->B){int q=0;bool ok=true;for(int m=B;m;m&=m-1){int b=1<<bl[off[i]+__builtin_ctz(m)];if(q&b){ok=false;break;}q|=b;}if(ok)C[i].push_back({q,B});}}else for(int h=off[i];h<off[i+1];h++)C[i].push_back({1<<bl[h],1<<(h-off[i])});}};
    vector<vector<double>> L(nd+1,vector<double>(F+1)),Q(nd+1,vector<double>(F+1));
    auto cost=[&]()->double{cands(); // log of number of good bases + coverage
      auto run=[&](bool goodonly,vector<vector<double>>&D){for(auto&v:D)fill(v.begin(),v.end(),0.);D[0][0]=1;for(int i=0;i<nd;i++)for(auto&k:C[i]){if(goodonly){if(i<t&&!(k.b&ln[i]))continue;if(e>=off[i]&&e<off[i+1]&&((k.b>>(e-off[i])&1)!=kind))continue;}int co=F^k.S;for(int s=co;;s=(s-1)&co){if(D[i][s]>0)D[i+1][s|k.S]+=D[i][s];if(!s)break;}}return D[nd][F];};
      double g=run(true,Q),al=run(false,L);if(al==0)return 100;
      // coverage by backward pass
      auto&U=Q;for(auto&v:U)fill(v.begin(),v.end(),0.);U[nd][0]=1;int miss=0;for(int i=nd-1;i>=0;i--){int cv=0;for(auto&k:C[i]){int co=F^k.S;bool hit=false;for(int s=co;;s=(s-1)&co){if(U[i+1][s]>0){U[i][s|k.S]=1;if(!hit&&L[i][co^s]>0)hit=true;}if(!s)break;}if(hit)cv|=k.b;}miss+=off[i+1]-off[i]-__builtin_popcount(cv);}
      return log(1+g)+3*miss;};
    auto lemma=[&]()->int{ cands(); // enumerate all common bases (small systems)
      vector<vector<int>> W;vector<int> cu(nd);
      auto rc=[&](auto&self,int i,int S)->void{if(W.size()>4000)return;if(i==nd){W.push_back(cu);return;}for(auto&k:C[i])if(!(k.S&S)){cu[i]=k.b;self(self,i+1,S|k.S);}};rc(rc,0,0);
      if(W.size()>4000)return 2;
      int ei=0;while(!(e>=off[ei]&&e<off[ei+1]))ei++;auto es=[&](const vector<int>&v){return int(v[ei]>>(e-off[ei])&1)==kind;};
      vector<vector<int>> Fm(t);int phi=99;for(int ps=0;ps<2;ps++)for(auto&v:W)if(es(v)){int c=0,j=0;for(int i=0;i<t;i++)if(!(v[i]&ln[i]))c++,j=i;if(!ps)phi=min(phi,c);else if(phi==1&&c==1&&!count(Fm[j].begin(),Fm[j].end(),v[j]))Fm[j].push_back(v[j]);}
      vector<int> ms;for(auto&u:W)if(es(u)){int m=0;for(int i=0;i<t;i++)if(!(u[i]&ln[i]))m|=1<<i;ms.push_back(m);}
      if(ms.empty())return 2;
      int J=0;for(int k=1;k<=t&&!J;k++)for(int c=1;c<1<<t;c++)if(__builtin_popcount(c)==k){bool all=true;for(int m:ms)if(!(m&c)){all=false;break;}if(all){J=c;break;}}
      auto Ex=[&](const vector<int>&v){int z=0;for(int i=0;i<t;i++)if(J>>i&1)z+=2-__builtin_popcount(v[i]&ln[i]);return z;};
      string pre="nodes in J: "+to_string(__builtin_popcount(J))+" | ";bool Z=false;for(auto&u:W)if(Ex(u)==0)Z=true;
      if(!Z)stat[pre+"no tight base"]++;
      else for(int j=0;j<t;j++)if(J>>j&1){int T=((1<<N[j]->n)-1)&~ln[j];
        bool star=__builtin_popcount(T)>=5;for(int m:N[j]->l)if(m!=ln[j]&&(m&ln[j])&&__builtin_popcount(m&T)>=3)star=false;
        if(!star){stat[pre+"node without (*), not tested"]++;continue;}
        bool ok=false;for(int a=T;a&&!ok;a&=a-1)for(int b=a&(a-1);b&&!ok;b&=b-1){int K=(a&-a)|(b&-b);bool g=true;for(auto&u:W)if(__builtin_popcount(u[j]&T&~K)>Ex(u)-int(es(u))){g=false;break;}if(g)ok=true;}
        stat[pre+(ok?"pair K found":"THEOREM 6 VIOLATED")]++;}
      return 2;};
    double cur=cost();bool isob=false;int IT=t<=2?1500:t==3?1500:900,stall=0;
    for(int it=0;it<IT+3000&&now()<lim;it++){
      if(!isob&&cur<=1e-9){isob=true;stall=0;}
      if(!isob&&it>IT)break;if(isob&&++stall>60)break;
      if(isob){int q=lemma();cntr[q]++;if(q<2&&shown[q]<2){shown[q]++;printf("LEMMA%d e %d kind %d",q,e,kind);for(int i=0;i<t;i++){printf(" | n %d l %d lines",N[i]->n,ln[i]);for(int l:N[i]->l)printf(" %d",l);printf(" blocks");for(int h=off[i];h<off[i+1];h++)printf(" %d",bl[h]);}for(int j=0;j<r;j++){printf(" | U1 blocks");for(int h=off[t+j];h<off[t+j+1];h++)printf(" %d",bl[h]);}puts("");fflush(stdout);}}
      auto sv=bl;int se=e,sk=kind;int k=rnd(10);if(k<5)bl[rnd(E)]=rnd(R);else if(k<8)swap(bl[rnd(E)],bl[rnd(E)]);else if(k<9){bl[rnd(E)]=rnd(R);bl[rnd(E)]=rnd(R);}else e=rnd(E),kind=rnd(3)!=0;
      double q=cost();
      if(!isob){if(q<=cur||exp((cur-q)/(.15+.8*(IT-it)/IT))*4294967296.0>rng())cur=q;else{bl=sv;e=se;kind=sk;}}
      else if(q>1e-9){bl=sv;e=se;kind=sk;}
    }
  }
  for(auto&x:stat)printf("   %s : %ld\n",x.first.c_str(),x.second);printf("nodes %d rank-one nodes %d plant %d: starts %ld\n",t,r,plant,starts);for(auto&k:stat)if(k.first.find("VIOLATED")!=string::npos)return 1;return 0;
}
