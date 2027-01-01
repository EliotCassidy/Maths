// Supplementary bounded check of the four state types and their parity steps in onebase_REPORT.md.
// States have two differences and rho copies of one annihilated base z=(1;0,0).
#include <cstdio>
#include <cstdlib>
#include <algorithm>
using namespace std;
struct V{int d,x,y;};
static int fl(int a,int b){return a>=0?a/b:-((-a+b-1)/b);}
static bool outside(const V*c,V p){for(int A=-1;A<=1;A++)for(int B=-1;B<=1;B++){if(!A&&!B)continue;int lo=-1000000,hi=1000000;bool ok=true;
 for(int s=0;s<8&&ok;s++){int D=c[s].d-p.d,F=A*(c[s].x-p.x)+B*(c[s].y-p.y)+1;if(!D)ok=F<=0;else if(D>0)lo=max(lo,-fl(-F,D));else hi=min(hi,fl(F*-1,-D));if(lo>hi)ok=false;}if(ok)return true;}return false;}
static bool diag(int x,int y){return abs(x)==1&&abs(y)==1;}
static bool odd(int a){return a&1;}
int main(int n,char**a){int part=atoi(a[1]),np=atoi(a[2]),D=atoi(a[3]),R=atoi(a[4]),M=atoi(a[5]);long tot=0,t[6]={0},cnt=0;long steps=0;
 for(int r=1;r<=M;r++)for(int d=-D;d<=D;d++)for(int x=-R;x<=R;x++)for(int y=-R;y<=R;y++){if(cnt++%np!=part)continue;
 for(int e=-D;e<=D;e++)for(int u=-R;u<=R;u++)for(int w=-R;w<=R;w++){ if(x*w==y*u)continue;tot++;
  V g[3]={{d,x,y},{e,u,w},{r,0,0}},c[8];int got=0;int lo=0,hi=0,x0=0,x1=0,y0=0,y1=0;
  for(int m=0;m<8;m++){c[m]={0,0,0};for(int i=0;i<3;i++)if(m>>i&1){c[m].d+=g[i].d;c[m].x+=g[i].x;c[m].y+=g[i].y;}
   got|=1<<((c[m].d&1)*4+(c[m].x&1)*2+(c[m].y&1));lo=min(lo,c[m].d);hi=max(hi,c[m].d);x0=min(x0,c[m].x);x1=max(x1,c[m].x);y0=min(y0,c[m].y);y1=max(y1,c[m].y);}
  for(int dd=lo;dd<=hi&&got!=255;dd++)for(int X=x0;X<=x1&&got!=255;X++)for(int Y=y0;Y<=y1;Y++){int b=1<<((dd&1)*4+(X&1)*2+(Y&1));if(!(got&b)&&!outside(c,{dd,X,Y}))got|=b;}
  if(got==255)continue;
  // types
  bool T1=diag(x,y)&&diag(u,w)&&x*u+y*w==0;
  auto ax=[&](V p,V q){ // p=c(1;n), n diagonal, q=(b;b n+eta), eta the other diagonal
    if(r!=1||!p.d||p.x%p.d||p.y%p.d)return false;int n1=p.x/p.d,n2=p.y/p.d;if(!diag(n1,n2))return false;int h=q.x-q.d*n1,k=q.y-q.d*n2;return diag(h,k)&&h*n1+k*n2==0;};
  bool T2=ax(g[0],g[1])||ax(g[1],g[0]);
  auto t3=[&](V p,V q){ if(r!=1||abs(p.d)!=1||q.d)return false; bool al=!q.x||!q.y||abs(q.x)==abs(q.y);if(!al)return false;int k=max(abs(q.x),abs(q.y));int v1=q.x/k,v2=q.y/k;
    bool z=!odd(p.x)&&!odd(p.y),v=!odd(p.x-v1)&&!odd(p.y-v2);return z||v;};
  bool T3=t3(g[0],g[1])||t3(g[1],g[0]);
  auto t4=[&](V p,V q){return r==1&&abs(p.d)==1&&abs(q.d)==2&&!odd(p.x-q.x)&&!odd(p.y-q.y)&&(odd(p.x)||odd(p.y));};
  bool T4=t4(g[0],g[1])||t4(g[1],g[0]);
  if(!(T1||T2||T3||T4)){printf("UNTYPED (%d;%d,%d)(%d;%d,%d) rho %d\n",d,x,y,e,u,w,r);return 1;}
  t[T1?1:T2?2:T3?3:4]++;
  if(r>=2&&!T1){puts("rho>=2 not T1");return 1;}
  // a unit total is impossible in every type
  if(abs(x+u)+abs(y+w)==1){printf("UNIT TOTAL (%d;%d,%d)(%d;%d,%d)\n",d,x,y,e,u,w);return 1;}
  // after shortening: types 2,3(+),4 consume z in every relation; steps odd in types 1,2,3(+)
  bool sh=T1||T4||(T2&&((ax(g[0],g[1])&&abs(d)==1)||(ax(g[1],g[0])&&abs(e)==1)))||(T3&&((!e&&max(abs(u),abs(w))==1&&d==1)||(!d&&max(abs(x),abs(y))==1&&e==1)));
  if(sh&&!T1)for(int J=1;J<4;J++)for(int ep=0;ep<2;ep++){int q0=(J&1)*d+(J>>1)*e+ep,q1=(J&1)*x+(J>>1)*u,q2=(J&1)*y+(J>>1)*w;
    if(odd(q0)||odd(q1)||odd(q2))continue;steps++;if(!ep){puts("relation without z");return 1;}
    bool ev=!odd(q0/2)&&!odd(q1/2)&&!odd(q2/2);if(ev&&!(T4&&J==3)){puts("even step");return 1;}}
 }}
 printf("part %d states %ld types %ld %ld %ld %ld steps %ld\n",part,tot,t[1],t[2],t[3],t[4],steps);}
