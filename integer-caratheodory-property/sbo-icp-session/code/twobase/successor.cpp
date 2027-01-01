// Supplementary bounded check for Lemma 6 in twobase_REPORT.md.
// From every full-dimensional state (1 or 2 groups, 1 or 2 zero types) in a box, take every parity step;
// list successors with two zero types (1 group, or 2 groups) such that region(P u P') still misses a class.
#include "region.h"
#include <map>
#include <string>
int D,R,M,AM;long nst=0;map<string,long> out;map<string,string> ex;
static bool par(V a,V b){return !(a.x*b.y-a.y*b.x)&&!(a.d*b.x-a.x*b.d)&&!(a.d*b.y-a.y*b.d);}
// types: z[0..3] with multiplicities r (corner positions of a unit square containing the origin)
void go(const vector<V>&e,const V*z,const int*r){
  vector<V> g=e;for(int j=0;j<4;j++)if(r[j])g.push_back(r[j]*z[j]);
  auto P=zono({0,0,0},g);int m0=miss(P,255);if(!m0)return;nst++;
  V X={0,0,0};for(int j=0;j<4;j++)X=X+(r[j]/2)*z[j];
  int nt=0;for(int j=0;j<4;j++)nt+=r[j]>0;
  for(int J=1;J<(1<<e.size());J++)for(int E=0;E<16;E++){bool ok=true;V s={0,0,0};for(size_t i=0;i<e.size();i++)if(J>>i&1)s=s+e[i];
   for(int j=0;j<4;j++)if(E>>j&1){if(!r[j])ok=false;s=s+z[j];}if(!ok||cls(s)!=1)continue;
   V v={s.d/2,s.x/2,s.y/2};for(int j=0;j<4;j++)v=v+((r[j]-(E>>j&1))/2-r[j]/2)*z[j];
   V X2=X+v;bool full=J==(1<<e.size())-1;V keep={0,0,0};if(!full)for(size_t i=0;i<e.size();i++)if(!(J>>i&1))keep=keep+e[i];
   int a[4];for(a[0]=0;a[0]<=AM;a[0]++)for(a[1]=0;a[1]<=AM;a[1]++)for(a[2]=0;a[2]<=AM;a[2]++)for(a[3]=0;a[3]<=AM;a[3]++){
     int q[4],k=0;V base=X2,S={0,0,0};S=S-v;for(int j=0;j<4;j++){q[j]=r[j]-(E>>j&1)+2*a[j];k+=q[j]>0;base=base-(q[j]/2)*z[j];S=S+(q[j]/2-r[j]/2)*z[j];}
     if(k!=2)continue;
     // base = X' - zero part is the new sum of active doubles; S = sum of new differences on selected rows
     bool dep=false;for(int j=0;j<4;j++)if(q[j]&&full&&par(S,z[j]))dep=true;
     // groups: merged selected rows into one group (plus the kept one)
     if(dep)continue; vector<V> n={S};if(!full)n.push_back(keep);
     V zz[2];int t=0;for(int j=0;j<4;j++)if(q[j])zz[t++]=z[j];
     if(!full){bool b=false;for(int i=0;i<2;i++)b|=!det(S,keep,zz[i]);if(b)continue;}
     for(int j=0;j<4;j++)if(q[j])n.push_back(q[j]*z[j]);
     auto Q=zono(base,n);auto U=P;U.insert(U.end(),Q.begin(),Q.end());
     if(!miss(U,m0))continue;
     bool fd=full?det(S,zz[0],zz[1])!=0:true;
     char b[300],c[600];sprintf(b,"from n=%zu types=%d  to n=%d two types %s",e.size(),nt,full?1:2,fd?"FULL":"PLANE");out[b]++;
     if(out[b]<=4){int w=sprintf(c,"   e:");for(auto&p:e)w+=sprintf(c+w,"(%d;%d,%d)",p.d,p.x,p.y);w+=sprintf(c+w," r=%d,%d,%d,%d z3sp=(%d,%d) J%d E%d v=(%d;%d,%d) q=%d,%d,%d,%d e'=(%d;%d,%d)\n",r[0],r[1],r[2],r[3],z[3].x,z[3].y,J,E,v.d,v.x,v.y,q[0],q[1],q[2],q[3],S.d,S.x,S.y);ex[b]+=c;}
   }}}
int main(int n,char**a){int part=atoi(a[1]),np=atoi(a[2]);D=atoi(a[3]);R=atoi(a[4]);M=atoi(a[5]);AM=atoi(a[6]);long cnt=0;
 for(int sx=1;sx>=-1;sx-=2)for(int sy=1;sy>=-1;sy-=2){V z[4]={{1,0,0},{1,sx,0},{1,0,sy},{1,sx,sy}};
  // two groups, one type z0 ; two groups two types z0,z3 ; one group z0+zj
  for(int d=-D;d<=D;d++)for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++){if(cnt++%np!=part)continue;V e1={d,x,y};
   for(int r=1;r<=M;r++)for(int j=1;j<4;j++)for(int s=1;s<=M;s++){int q[4]={r,0,0,0};q[j]=s;if(det(e1,z[0],z[j]))go({e1},z,q);}
   if(!x&&!y)continue;
   for(int e=-D;e<=D;e++)for(int u=-R;u<=R;u++)for(int w=-R;w<=R;w++){V e2={e,u,w};if(!det(e1,e2,z[0]))continue;if(make_pair(make_pair(d,x),y)>make_pair(make_pair(e,u),w))continue;
     for(int r=1;r<=M;r++){int q[4]={r,0,0,0};go({e1,e2},z,q);} int q[4]={1,0,0,1};if(det(e1,e2,z[3]))go({e1,e2},z,q);}
  }}
 printf("states %ld\n",nst);for(auto&p:out)printf("%s: %ld\n%s",p.first.c_str(),p.second,ex[p.first].c_str());}
