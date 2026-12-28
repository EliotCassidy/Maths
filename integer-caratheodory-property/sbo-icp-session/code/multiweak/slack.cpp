// slack weak.types SEED SECONDS NODES RANK1 PLANT: floating-point search for a small value of min max_i delta_i/s over
// systems without a good base (see multiweak_REPORT.md). Up to two critical lines per node. Column generation with a
// dynamic program for pricing. The values are HEURISTIC; exact.py recomputes a printed system in exact arithmetic.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <fstream>
#include <ctime>
#include <cstring>
using namespace std;typedef unsigned long long u64;
struct Ty{int n;vector<int> l,B;};
struct Cand{int S,b;};
int main(int c,char**a){
  vector<Ty> ty;{ifstream f(a[1]);int n,k;while(f>>n>>k){Ty t;t.n=n;t.l.resize(k);for(auto&x:t.l)f>>x;for(int v=0;v<1<<n;v++)if(__builtin_popcount(v)==3){bool ok=true;for(int l:t.l)if((v&l)==v)ok=false;if(ok)t.B.push_back(v);}ty.push_back(t);}}
  mt19937 rng(atoi(a[2]));double lim=atof(a[3]);int t=atoi(a[4]),r=atoi(a[5]),plant=atoi(a[6]);clock_t t0=clock();auto now=[&]{return double(clock()-t0)/CLOCKS_PER_SEC;};
  int R=3*t+r,F=(1<<R)-1;double best=1e9;long starts=0,lps=0,iters=0;auto rnd=[&](int k){return int(rng()%k);};
  while(now()<lim){
    starts++;vector<const Ty*> N(t);vector<int> ln(t),l2(t,0),off(t+r+1);int E=0;vector<int> bl;vector<vector<int>> term(t);
    for(int i=0;i<t;i++){off[i]=E;for(;;){N[i]=&ty[rnd(ty.size())];if(t>2&&N[i]->n>8&&rnd(3))continue;ln[i]=N[i]->l[rnd(N[i]->l.size())];
        vector<vector<int>> op;int l=ln[i];for(int m:N[i]->l)for(int k:N[i]->l)if(m!=l&&k!=l&&m!=k&&(m&k)&&!(m&k&l)&&(m&l)&&(k&l)){int u=__builtin_ctz(m&k);int A=m&~l&~(1<<u),B=k&~l&~(1<<u);if(A&&B)op.push_back({u,__builtin_ctz(m&l),__builtin_ctz(k&l),__builtin_ctz(A),__builtin_ctz(B)});}
        if(op.empty())continue;l2[i]=0;{vector<int> z;int al=(1<<N[i]->n)-1;for(int m:N[i]->l)if(m!=l&&(m&l)&&__builtin_popcount(al&~(m|l))==2)z.push_back(m);if(z.size()&&rnd(4))l2[i]=z[rnd(z.size())];else if(rnd(4))continue;}term[i]=op[rnd(op.size())];break;}E+=N[i]->n;}
    for(int j=0;j<r;j++){off[t+j]=E;E+=2+rnd(3);}off[t+r]=E;if(E>62)continue;bl.resize(E);for(int&x:bl)x=rnd(R);
    if(plant){vector<int> tm;for(int i=0;i<t;i++){bl[off[i]+term[i][0]]=i;for(int k=1;k<5;k++)tm.push_back(off[i]+term[i][k]);}shuffle(tm.begin(),tm.end(),rng);for(size_t k=0;k<tm.size();k++)bl[tm[k]]=t+k/2;}
    int nd=t+r;vector<int> K0(E);int e=rnd(E),kind=rnd(3)!=0;
    vector<vector<Cand>> C(nd);
    auto cands=[&]{for(int i=0;i<nd;i++){C[i].clear();if(i<t){for(int B:N[i]->B){int q=0;bool ok=true;for(int m=B;m;m&=m-1){int b=1<<bl[off[i]+__builtin_ctz(m)];if(q&b){ok=false;break;}q|=b;}if(ok)C[i].push_back({q,B});}}else for(int h=off[i];h<off[i+1];h++)C[i].push_back({1<<bl[h],1<<(h-off[i])});}};
    vector<vector<double>> L(nd+1,vector<double>(F+1)),Q(nd+1,vector<double>(F+1));
    auto cost=[&]()->double{cands(); // log of number of good bases + coverage
      auto run=[&](bool goodonly,vector<vector<double>>&D){for(auto&v:D)fill(v.begin(),v.end(),0.);D[0][0]=1;for(int i=0;i<nd;i++)for(auto&k:C[i]){if(goodonly){if(i<t&&(!(k.b&ln[i])||(l2[i]&&!(k.b&l2[i]))))continue;if(e>=off[i]&&e<off[i+1]&&((k.b>>(e-off[i])&1)!=kind))continue;}int co=F^k.S;for(int s=co;;s=(s-1)&co){if(D[i][s]>0)D[i+1][s|k.S]+=D[i][s];if(!s)break;}}return D[nd][F];};
      double g=run(true,Q),al=run(false,L);if(al==0)return 100;
      // coverage by backward pass
      auto&U=Q;for(auto&v:U)fill(v.begin(),v.end(),0.);U[nd][0]=1;int miss=0;for(int i=nd-1;i>=0;i--){int cv=0;for(auto&k:C[i]){int co=F^k.S;bool hit=false;for(int s=co;;s=(s-1)&co){if(U[i+1][s]>0){U[i][s|k.S]=1;if(!hit&&L[i][co^s]>0)hit=true;}if(!s)break;}if(hit)cv|=k.b;}miss+=off[i+1]-off[i]-__builtin_popcount(cv);}
      return log(1+g)+3*miss;};
    vector<double> dl;u64 dummy=0;(void)dummy;
    auto lp=[&](double stop)->double{ // min D; rows: x_h>=1, W-x_h>=1, g-side mass<=1, delta_i-D<=0
      int m=2*E+1+2*t;const double P=300;vector<vector<double>> Bi(m,vector<double>(m,0));vector<double> xb(m),cb(m);vector<int> bs(m,-3); // -3 artificial,-1 slack, -2 D, >=0 col
      for(int i=0;i<m;i++)Bi[i][i]=1;for(int i=0;i<2*E;i++){xb[i]=1+1e-6*(1+(i*37%101));cb[i]=P;}xb[2*E]=1;for(int i=0;i<2*t;i++)xb[2*E+1+i]=1e-7*(i+1);
      vector<double> y(m),col(m),d(m);double obj=0;
      vector<double> bw;vector<vector<double>> V(nd+1,vector<double>(F+1));
      for(int it=0;it<2500;it++){iters++;
        fill(y.begin(),y.end(),0.);for(int i=0;i<m;i++)if(cb[i]!=0)for(int j=0;j<m;j++)y[j]+=cb[i]*Bi[i][j];
        double br=-1e-6;int typ=0,id=0; // entering with reduced cost c - y A <0
        for(int h=0;h<2*E;h++)if(y[h]<br)br=y[h],typ=1,id=h;           // surplus: column -1, cost 0 -> rc = y_h
        for(int h=2*E;h<m;h++)if(-y[h]<br)br=-y[h],typ=2,id=h;          // slack
        {double rc=1;for(int i=0;i<2*t;i++)rc+=y[2*E+1+i];if(rc<br)br=rc,typ=3;}
        u64 vb=0;
        {double base=0;for(int h=0;h<E;h++)base+=y[E+h];if(!kind)base+=y[2*E];
          const double NG=-1e17;for(auto&v:V)fill(v.begin(),v.end(),-1e18);V[0][0]=base;
          vector<vector<double>> W(nd);for(int i=0;i<nd;i++){W[i].resize(C[i].size());for(size_t k=0;k<C[i].size();k++){double z=0;for(int b=C[i][k].b;b;b&=b-1){int h=off[i]+__builtin_ctz(b);z+=y[h]-y[E+h];if(h==e)z+=kind?y[2*E]:-y[2*E];}if(i<t)z+=y[2*E+1+i]*(2-__builtin_popcount(C[i][k].b&ln[i]));if(i<t&&l2[i])z+=y[2*E+1+t+i]*(2-__builtin_popcount(C[i][k].b&l2[i]));W[i][k]=z;}
            for(size_t k=0;k<C[i].size();k++){int S=C[i][k].S,co=F^S;double z=W[i][k];for(int s=co;;s=(s-1)&co){if(V[i][s]>NG&&V[i][s]+z>V[i+1][s|S])V[i+1][s|S]=V[i][s]+z;if(!s)break;}}}
          double z=V[nd][F];if(-z<br&&z>1e-6){br=-z;typ=4;int S=F;for(int i=nd-1;i>=0;i--){bool f=false;for(size_t k=0;k<C[i].size()&&!f;k++)if((C[i][k].S&S)==C[i][k].S&&V[i][S^C[i][k].S]>NG&&fabs(V[i][S^C[i][k].S]+W[i][k]-V[i+1][S])<1e-9*(1+fabs(z))){vb|=u64(C[i][k].b)<<off[i];S^=C[i][k].S;f=true;}if(!f)return 2e3;}}}
        obj=0;double art=0;for(int i=0;i<m;i++){obj+=cb[i]*xb[i];if(bs[i]==-3&&i<2*E)art+=xb[i];}
        if(!typ){if(art>1e-3)return 1e3;return obj;}
        fill(col.begin(),col.end(),0.);double cj=0;if(typ==1)col[id]=-1;else if(typ==2)col[id]=1;else if(typ==3){cj=1;for(int i=0;i<2*t;i++)col[2*E+1+i]=-1;}
        else{for(int h=0;h<E;h++)col[(vb>>h&1)?h:E+h]=1;if(int(vb>>e&1)==kind)col[2*E]=1;for(int i=0;i<t;i++){int q=int(vb>>off[i]&((1<<N[i]->n)-1));col[2*E+1+i]=2-__builtin_popcount(q&ln[i]);if(l2[i])col[2*E+1+t+i]=2-__builtin_popcount(q&l2[i]);}}
        for(int i=0;i<m;i++){double z=0;for(int j=0;j<m;j++)z+=Bi[i][j]*col[j];d[i]=z;}
        int p=-1;double rr=1e18;for(int i=0;i<m;i++)if(d[i]>1e-8){double z=xb[i]/d[i];if(z<rr-1e-12||(z<rr+1e-12&&p>=0&&d[i]>d[p]))rr=z,p=i;}if(p<0)return 3e3;
        double z=1/d[p];for(int j=0;j<m;j++)Bi[p][j]*=z;xb[p]*=z;for(int i=0;i<m;i++)if(i!=p&&fabs(d[i])>1e-13){double f=d[i];for(int j=0;j<m;j++)Bi[i][j]-=f*Bi[p][j];xb[i]-=f*xb[p];}
        cb[p]=cj;bs[p]=typ==3?-2:typ==4?0:-1;
      }
      (void)stop;return 4e3;};
    double cur=cost(),val=1e9;bool isob=false;int IT=t<=2?1500:t==3?1500:900,stall=0;
    for(int it=0;it<IT+3000&&now()<lim;it++){
      if(!isob&&cur<=1e-9){isob=true;lps++;val=lp(0);stall=0;}
      if(!isob&&it>IT)break;if(isob&&++stall>(t>3?120:250))break;
      if(isob&&val<best-1e-4){best=val;printf("ratio %.4f e %d kind %d",val,e,kind);for(int i=0;i<t;i++){printf(" | n %d l %d l2 %d lines",N[i]->n,ln[i],l2[i]);for(int l:N[i]->l)printf(" %d",l);printf(" blocks");for(int h=off[i];h<off[i+1];h++)printf(" %d",bl[h]);}for(int j=0;j<r;j++){printf(" | U1 blocks");for(int h=off[t+j];h<off[t+j+1];h++)printf(" %d",bl[h]);}puts("");fflush(stdout);}
      auto sv=bl;int se=e,sk=kind;int k=rnd(10);if(k<5)bl[rnd(E)]=rnd(R);else if(k<8)swap(bl[rnd(E)],bl[rnd(E)]);else if(k<9){bl[rnd(E)]=rnd(R);bl[rnd(E)]=rnd(R);}else e=rnd(E),kind=rnd(3)!=0;
      double q=cost();
      if(!isob){if(q<=cur||exp((cur-q)/(.15+.8*(IT-it)/IT))*4294967296.0>rng())cur=q;else{bl=sv;e=se;kind=sk;}}
      else{bool ac=false;if(q<=1e-9){lps++;cands();double v=lp(0);if(v<val-1e-6)stall=0;if(v<=val||exp((val-v)/.05)*4294967296.0>rng()){ac=true;val=v;}}if(!ac){bl=sv;e=se;kind=sk;}}
    }
  }
  printf("nodes %d rank-one nodes %d plant %d: starts %ld, linear programs %ld, smallest value %.5f\n",t,r,plant,starts,lps,best);
}
