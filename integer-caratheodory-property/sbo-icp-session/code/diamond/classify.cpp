// Finite part of Lemma 1 in diamond_REPORT.md.  Integer arithmetic only.
// Lattice vectors (d,x,y).  A region is cut out by bounds f(x,y) <= l*d+c, with
// f in {0,+-x,+-y,+-(x+y),+-(x-y)} and integers l,c.
// Enumerate all independent integral triples with degrees 0<=d1<=d2<=d3, L=d1+d2+d3<=6,
// modulo integral shears (x,y)->(x,y)+d*(m,n).  For a parity class whose degree occurs
// strictly inside (0,L), decide whether the smallest region around the parallelepiped
// misses it.  All misses must have one of the three asserted shapes.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <vector>
using namespace std;
typedef array<int,3> V;
static const int F[8][2]={{1,0},{-1,0},{0,1},{0,-1},{1,1},{-1,-1},{1,-1},{-1,1}};
static int ev(const int*f,const V&v){return f[0]*v[1]+f[1]*v[2];}
static int det(const V&a,const V&b,const V&c){return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);}
// Is the f-width of the slice {s*u+t*v : 0<=s,t<=1, degree=tau} at most 2, f=x+y and x-y?
// The slice is a segment whose ends lie on the boundary of the unit square.
static bool thin(const V&u,const V&v,int tau){
  int a=u[0],b=v[0]; if(tau<0||tau>a+b)return true; if(a+b==0)return false;
  for(int k=4;k<8;k+=2){int p=ev(F[k],u),q=ev(F[k],v);
    // values over common denominator
    long den=(a?a:1)*(long)(b?b:1); vector<long> val;
    for(int s=0;s<2;s++)if(b){long n=tau-s*a; if(n>=0&&n<=b)val.push_back(s*p*den+n*(den/b)*q);}
    for(int t=0;t<2;t++)if(a){long n=tau-t*b; if(n>=0&&n<=a)val.push_back(t*q*den+n*(den/a)*p);}
    assert(!val.empty());
    if(*max_element(val.begin(),val.end())-*min_element(val.begin(),val.end())>2*den)return false;}
  return true;}
// classes hit at the interior degrees of parity par (bitmask over (x,y) mod 2)
static int hits(const V*g,int par){
  V v[8];int L=g[0][0]+g[1][0]+g[2][0];
  for(int s=0;s<8;s++)for(int i=0;i<3;i++){v[s][i]=0;for(int j=0;j<3;j++)if(s>>j&1)v[s][i]+=g[j][i];}
  int mask=0;
  for(int d=0;d<=L;d++){if((d&1)!=par)continue;int b[8];
    for(int f=0;f<8;f++){int lo=1<<30,hi=-(1<<30);for(int s=0;s<8;s++){int t=ev(F[f],v[s]);lo=min(lo,t);hi=max(hi,t);}
      int R=hi-lo; b[f]=1<<30; // slopes outside [-R,R] never improve the bound
      for(int l=-R;l<=R;l++){int m=-(1<<30);for(int s=0;s<8;s++)m=max(m,ev(F[f],v[s])-l*(v[s][0]-d));b[f]=min(b[f],m);}}
    for(int x=-b[1];x<=b[0];x++)for(int y=-b[3];y<=b[2];y++)
      if(x+y<=b[4]&&-x-y<=b[5]&&x-y<=b[6]&&y-x<=b[7])mask|=1<<((x&1)*2+(y&1));
    if(mask==15)break;}
  return mask;}
int main(int c,char**a){
  const int L0=6; long tested=0,cand=0; map<int,array<long,4>> tab;
  int part=c>2?atoi(a[1]):0,parts=c>2?atoi(a[2]):1;
  for(int d3=1;d3<=L0;d3++){ if(d3%parts!=part)continue;
   for(int d1=0;d1<=d3;d1++)for(int d2=d1;d2<=d3;d2++){int L=d1+d2+d3;if(L>L0||L<2)continue;
   for(int par=0;par<2;par++){ int in[8],ni=0;for(int d=1;d<L;d++)if((d&1)==par)in[ni++]=d; if(!ni)continue;
    for(int x=0;x<d3;x++)for(int y=0;y<d3;y++){V e3={d3,x,y}; const int B=40;
     auto list=[&](int di,int dj){vector<V> r;for(int p=-B;p<=B;p++)for(int q=-B;q<=B;q++){V u={di,p,q};
        if(di==0&&(p<0||(p==0&&q<=0)))continue;
        bool ok=true;
        for(int k=0;k<ni&&ok;k++)ok=thin(u,e3,in[k])&&thin(u,e3,in[k]-dj);
        if(ok){assert(abs(p)<B&&abs(q)<B);r.push_back(u);}}return r;};
     vector<V> P=list(d1,d2),Q=list(d2,d1);
     for(auto&u:P)for(auto&w:Q){if(d1==d2&&!(u<w))continue;int D=det(u,w,e3);if(!D)continue;cand++;
      bool ok=true;for(int k=0;k<ni&&ok;k++)ok=thin(u,w,in[k])&&thin(u,w,in[k]-d3);if(!ok)continue;
      tested++;V g[3]={u,w,e3};int h=hits(g,par);if(h==15)continue;
      // tube: one generator (c,c*m,c*n), c>0; the others have sheared parts +-(1,1), +-(1,-1)
      bool good=false;
      for(int z=0;z<3&&!good;z++){int cc=g[z][0];if(!cc||g[z][1]%cc||g[z][2]%cc)continue;int m=g[z][1]/cc,n=g[z][2]/cc;
        V s=g[(z+1)%3],t=g[(z+2)%3];int s1=s[1]-m*s[0],s2=s[2]-n*s[0],t1=t[1]-m*t[0],t2=t[2]-n*t[0];
        if(abs(s1)!=1||abs(s2)!=1||abs(t1)!=1||abs(t2)!=1||s1*s2*t1*t2!=-1)continue;
        // missing class: spatial part = half the spatial sum plus (1,1)
        int mx=(s1+t1)/2+1+par*m,my=(s2+t2)/2+1+par*n;
        assert((15&~h)==1<<((mx&1)*2+(my&1)));good=true;tab[L][0]++;}
      if(!good){ // the two rigid shapes: the three reductions are distinct, nonzero and sum to zero
        set<V> r;int sum[3]={0,0,0};for(auto&v:g){V q;for(int i=0;i<3;i++){q[i]=v[i]&1;sum[i]^=q[i];}r.insert(q);}
        assert(r.size()==3&&!r.count(V{0,0,0})&&!sum[0]&&!sum[1]&&!sum[2]);
        int t; if(d1==0&&d2==0&&d3==2)t=1;else{assert(d1==1&&d2==1&&d3==2);t=2;}
        assert(abs(D)==(t==1?2:4));tab[L][t]++;}
     }}}}}
  for(auto&t:tab)printf("L=%d tube %ld beta %ld gamma %ld\n",t.first,t.second[0],t.second[1],t.second[2]);
  printf("part %d/%d candidates %ld tested %ld, all misses classified\n",part,parts,cand,tested);}
