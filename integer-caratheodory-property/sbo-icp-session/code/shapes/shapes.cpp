// PART OF THE PROOF of Theorems 1 and 2 in shapes_REPORT.md.  Exhaustive list, up to symmetry, of N=3 or 4 independent
// integral generators of given degrees whose smallest region misses a parity class.  Usage: shapes N Lmin Lmax file
// Bounds from the report: |D f(v)-d f(e)| <= 4D/len for the generator e of largest degree D.  Exact integers only.
#include "core.h"
typedef pair<long,long> Fr;
static bool lt(Fr a,Fr b){return a.first*b.second<b.first*a.second;}
// range of the coefficient of a generator of degree d on the degree s slice of its parallelogram with e
static Fr len(int d,int D,int s){if(s<0||s>d+D)return {0,1};if(d==0)return {1,1};return {min(d,s)-max(0,s-D),d};}
int main(int ac,char**av){assert(ac==5);const int N=atoi(av[1]),K=N-1;FILE*fo=fopen(av[4],"w");assert(fo&&(N==3||N==4));
 for(int L=atoi(av[2]);L<=atoi(av[3]);L++){vector<array<int,4>> dd;
  for(int a=0;a<=(N==4?L:0);a++)for(int b=a;b<=L;b++)for(int c=b;c<=L;c++){int D=L-a-b-c;if(D>=c)dd.push_back(N==4?array<int,4>{a,b,c,D}:array<int,4>{b,c,D,0});}
  for(auto&dg:dd){int D=dg[K];set<vector<V>> out;long npar=0;
   for(int par=0;par<2;par++){vector<int> ts;
    for(int t=2;t<=L-2;t++)if((t&1)==par)ts.push_back(t);
    if(ts.empty()&&L>=2&&par==1)ts.push_back(1);
    if(ts.empty()&&L==3&&par==0)ts.push_back(2);
    if(ts.empty()){ // no interior degree of this parity
     if(L==0&&par==1)continue;                 // all integral points have degree zero
     if(dg[K-1]>0){assert(L==2&&par==0);continue;} // degrees (0,1,1) and (0,0,1,1), treated by hand
     ts.push_back(par);}
    Fr best[3];int bt=-1;double bc=1e18;
    for(int t:ts){Fr l[3];double c=1;for(int i=0;i<K;i++){l[i]={0,1};for(int q=0;q<1<<K;q++){if(q>>i&1)continue;int s=t;for(int j=0;j<K;j++)if(q>>j&1)s-=dg[j];Fr x=len(dg[i],D,s);if(D==0)x={1,1};if(lt(l[i],x))l[i]=x;}if(!l[i].first){c=1e18;break;}c*=double(l[i].second)/l[i].first;}
     if(c<bc){bc=c;bt=t;for(int i=0;i<K;i++)best[i]=l[i];}}
    assert(bt>=0);int pm=0;for(int c=0;c<16;c++)if((c&1)==par)pm|=1<<c;npar++;
    set<vector<V>> F;
    if(D)for(int x=0;x<D;x++)for(int y=0;y<D;y++)for(int z=0;z<D;z++)F.insert(canon({V{D,x,y,z}}));
    else for(int x=-4;x<=4;x++)for(int y=-4;y<=4;y++)for(int z=-4;z<=4;z++){V v{0,x,y,z};if(v!=V{}&&ent({v})<=4)F.insert(canon({v}));}
    for(auto&fv:F){V e=fv[0];vector<V> c[3];
     for(int i=0;i<K;i++){int lo[8],hi[8];for(int s=1;s<8;s++){if(D){int a=dg[i]*f7(s,e),n=4L*D*best[i].second/best[i].first;lo[s]=-fdiv(-(a-n),D);hi[s]=fdiv(a+n,D);}else{lo[s]=-4;hi[s]=4;}}
      for(int x=lo[1];x<=hi[1];x++)for(int y=max(lo[2],lo[3]-x);y<=min(hi[2],hi[3]-x);y++)for(int z=max({lo[4],lo[5]-x,lo[6]-y,lo[7]-x-y});z<=min({hi[4],hi[5]-x,hi[6]-y,hi[7]-x-y});z++){V v{dg[i],x,y,z};if(v!=V{}&&orient(v)==v&&(missz({e,v})&pm))c[i].push_back(v);}}
     #pragma omp parallel for schedule(dynamic,1)
     for(size_t i=0;i<c[0].size();i++){const V&a=c[0][i];
      auto add=[&](const vector<V>&g){auto cn=canon(g);
       #pragma omp critical
       out.insert(cn);};
      if(N==3){for(auto&b:c[1]){if(dg[0]==dg[1]&&!(a<b))continue;vector<V> g{e,a,b};if(rk(g)==3&&(miss3(g)&pm))add(g);}continue;}
      vector<pair<int,int>> A,B;
      for(size_t j=0;j<c[1].size();j++){if(dg[0]==dg[1]&&!(a<c[1][j]))continue;int m=missz({e,a,c[1][j]});if(m&pm)A.push_back({(int)j,m});}
      if(!A.empty())for(size_t j=0;j<c[2].size();j++){if(dg[0]==dg[2]&&!(a<c[2][j]))continue;int m=missz({e,a,c[2][j]});if(m&pm)B.push_back({(int)j,m});}
      for(auto&p:A)for(auto&q:B){const V&b=c[1][p.first],&d=c[2][q.first];if(dg[1]==dg[2]&&!(b<d))continue;
       if(!(p.second&shiftm(p.second,cls(d))&q.second&shiftm(q.second,cls(b))&pm))continue;
       vector<V> g{e,a,b,d};if(det4(g)&&(missz(g)&pm))add(g);}}}}
   for(auto&g:out){for(V v:g)fprintf(fo,"%d %d %d %d ",v[0],v[1],v[2],v[3]);fprintf(fo,"\n");}}}
 fclose(fo);}
