// cert weak.types SEED SECONDS NODES RANK1 PLANT: random exact test of Conjecture J (multiweak_REPORT.md).
// NODES simple rank-three nodes with one chosen long line each, RANK1 nodes of rank one, against a partition into
// 3*NODES+RANK1 blocks. Annealing finds systems in which no common base v with v_e = kind meets all chosen lines, then a
// walk through such systems starts. For each one a certificate (J, X_j, c) is searched. PLANT 1 starts from linked
// four-element patterns as in the swap example. All tests are integer minima computed by dynamic programming.
// Output: counts by certificate shape (per node . unused, m = T cut with a line, q = T minus two points, h = T minus one,
// T = all; then c), then the number of systems with a certificate and the number without.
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
    auto lemma=[&]()->int{ // 2: J,m with |w&X|>=|J|+[e side] ; 1: only >=|J| ; 0: none
      cands();int res=0;vector<vector<int>> Xs(t),Us(t);vector<vector<char>> Ks(t);string cur_(t,'.'),bestk;int bc=1e9;for(int i=0;i<t;i++){int T=((1<<N[i]->n)-1)&~ln[i];char kd='m';auto add=[&](int X){if(count(Xs[i].begin(),Xs[i].end(),X))return;Xs[i].push_back(X);Us[i].push_back(__builtin_popcount(T&~X));Ks[i].push_back(kd);};Xs[i].push_back(0);Us[i].push_back(0);Ks[i].push_back('.');
        for(int m:N[i]->l)if(m!=ln[i]&&(m&T))add(m&T);kd='q';for(int h=0;h<N[i]->n;h++)for(int k=0;k<h;k++)if((T>>h&1)&&(T>>k&1))add(T&~(1<<h)&~(1<<k));kd='T';add(T);kd='h';for(int h=0;h<N[i]->n;h++)if(T>>h&1)add(T&~(1<<h));}
      vector<vector<vector<signed char>>> D(5,vector<vector<signed char>>(nd+1,vector<signed char>(F+1)));
      for(int c=0;c<5;c++){for(auto&x:D[c][0])x=99;D[c][0][0]=0;}
      auto rec=[&](auto&self,int i,int need)->void{if(i==nd){if(need==-99)return;for(int c=max(need,0);c<5;c++)if(D[c][nd][F]>=0){int J=0,nm=0;for(char x:cur_){J+=x!='.';nm+=x=='T'||x=='h';}int z=nm*100+J*10+c;if(z<bc){bc=z;bestk=cur_;sort(bestk.begin(),bestk.end());bestk+=char('0'+c);}res=2;return;}return;}
        int ops=i<t?Xs[i].size():1;for(int o=0;o<ops;o++){int X=i<t?Xs[i][o]:0;for(int c=0;c<5;c++)fill(D[c][i+1].begin(),D[c][i+1].end(),99);
          for(auto&k:C[i]){int q=__builtin_popcount(k.b&X)-(o>0),es=(e>=off[i]&&e<off[i+1]&&int(k.b>>(e-off[i])&1)==kind);int co=F^k.S;for(int s=co;;s=(s-1)&co){if(D[0][i][s]<90)for(int c=0;c<5;c++)D[c][i+1][s|k.S]=min<int>(D[c][i+1][s|k.S],D[c][i][s]+q-c*es);if(!s)break;}}
          int nn=o?(need==-99?0:need)+2-Us[i][o]:need;if(i<t)cur_[i]=Ks[i][o];self(self,i+1,nn);}if(i<t)cur_[i]='.';};
      rec(rec,0,-99);if(res){stat[bestk]++;}return res;};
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
  for(auto&x:stat)printf(" %s:%ld",x.first.c_str(),x.second);puts("");printf("nodes %d rank-one nodes %d plant %d: starts %ld, systems with certificate %ld, WITHOUT %ld\n",t,r,plant,starts,cntr[2],cntr[0]+cntr[1]);return cntr[0]+cntr[1]>0;
}
