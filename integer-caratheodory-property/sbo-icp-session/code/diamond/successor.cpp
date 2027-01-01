// Supplementary test of Lemma 5 in diamond_REPORT.md, in a bounded range.
// For every tube state with |a|,|b|,|c|<=4, c odd, take the forced parity step and every
// three-difference successor with entries at most 2 in absolute value (those not fixed by the sum).
// Report the successors for which the region around both parallelepipeds still misses a class.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <vector>
using namespace std; typedef array<int,3> V;
int F[8][2]={{1,0},{-1,0},{0,1},{0,-1},{1,1},{-1,-1},{1,-1},{-1,1}};
// integer-affine closure of a point set; returns mask of missing classes
int miss(const vector<V>&v){int lo=99,hi=-99;for(auto&p:v)lo=min(lo,p[0]),hi=max(hi,p[0]);int mask=0;
 static int tp[8][128];for(int f=0;f<8;f++)for(int d=lo;d<=hi;d++)tp[f][d-lo]=-1000000;
 for(auto&p:v)for(int f=0;f<8;f++){int&t=tp[f][p[0]-lo];t=max(t,F[f][0]*p[1]+F[f][1]*p[2]);}
 for(int d=lo;d<=hi;d++){int b[8];for(int f=0;f<8;f++){b[f]=1e9;for(int a=-24;a<=24;a++){int m=-1e9;for(int e=lo;e<=hi;e++)if(tp[f][e-lo]>-1000000)m=max(m,tp[f][e-lo]-a*(e-d));b[f]=min(b[f],m);}}
  for(int x=-b[1];x<=b[0];x++)for(int y=-b[3];y<=b[2];y++)if(x+y<=b[4]&&-x-y<=b[5]&&x-y<=b[6]&&y-x<=b[7])mask|=1<<((d&1)*4+(x&1)*2+(y&1));
  if(mask==255)return 0;}
 return 255&~mask;}
int cls(const V&p){return (p[0]&1)*4+(p[1]&1)*2+(p[2]&1);}
vector<V> Z(V X,const V*g){vector<V> r;for(int s=0;s<8;s++){V p=X;for(int j=0;j<3;j++)if(s>>j&1)for(int i=0;i<3;i++)p[i]+=g[j][i];r.push_back(p);}return r;}
int det(V a,V b,V c){return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]);}
// every presentation as a tube has axis degree +-1, and there is one
bool tube1(const V*g){bool any=false;for(int z=0;z<3;z++){int c=g[z][0];if(!c||g[z][1]%c||g[z][2]%c)continue;int m=g[z][1]/c,n=g[z][2]/c;V s=g[(z+1)%3],t=g[(z+2)%3];
 int s1=s[1]-m*s[0],s2=s[2]-n*s[0],t1=t[1]-m*t[0],t2=t[2]-n*t[0];if(abs(s1)==1&&abs(s2)==1&&abs(t1)==1&&abs(t2)==1&&s1*s2*t1*t2==-1){if(abs(c)!=1)return false;any=true;}}return any;}
int main(int ac,char**av){int part=atoi(av[1]),np=atoi(av[2]),R=atoi(av[3]),A=atoi(av[4]);
 vector<V> vec;for(int d=-R;d<=R;d++)for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++)if(d||x||y)vec.push_back({d,x,y});
 long tested=0,found=0;set<V> from;bool axis=true;
 for(int a=-A;a<=A;a++)for(int b=-A;b<=A;b++)for(int c=-A;c<=A;c++){ if(!(c&1))continue; if(((a+A)*31+(b+A)*7+c+A)%np!=part)continue;
  V e[3]={{a,1,1},{b,1,-1},{c,0,0}};auto T=Z({0,0,0},e);int m=miss(T);if(!m){puts("no miss?");continue;}
  bool two=((a+b)%2==0);int s=two?(a+b)/2:(a+b+c)/2; V X={s,1,0},S={-s,-1,0};
  for(auto&u:vec){
   auto tryit=[&](V w,V z){ if(!det(u,w,z))return; V g[3]={u,w,z};auto Q=Z(X,g);int k=m;for(auto&p:Q)k&=~(1<<cls(p));if(!k)return; tested++;
     vector<V> U=T;U.insert(U.end(),Q.begin(),Q.end()); if(miss(U)){found++;from.insert({a,b,c});if(two)axis=false;axis=axis&&tube1(g);}};
   if(two){V w;for(int i=0;i<3;i++)w[i]=S[i]-u[i];if(u<w)tryit(w,e[2]);}
   else for(auto&w:vec){if(!(u<w))continue;V z;for(int i=0;i<3;i++)z[i]=S[i]-u[i]-w[i];if(!(w<z))continue;tryit(w,z);}
  }}
 printf("part %d tested %ld found %ld, successor axis degree always 1: %s\n",part,tested,found,axis?"yes":"no");for(auto&p:from)printf("  from (a,b,c)=(%d,%d,%d)\n",p[0],p[1],p[2]);}
