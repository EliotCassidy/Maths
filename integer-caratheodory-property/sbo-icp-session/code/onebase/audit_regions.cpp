// Independent audit of the enumeration in Lemma 1 of diamond_REPORT.md.
// Shares no code with diamond/classify.cpp.  No pruning by widths: every independent triple with degrees 0<=d1<=d2<=d3, total L<=6,
// the last reduced by a shear and every other entry at most 12 (the proved bound).
// Membership of a lattice point in the smallest region is decided directly: a point is outside
// iff for some f there is an integer slope l with f(v-p)-l*deg(v-p) <= -1 at all eight corners v.
// In a rigid miss of degrees (1,1,2) the two generators of degree one differ by (+-1,+-1).
#include <cstdio>
#include <cstdlib>
#include <set>
#include <array>
using namespace std;
struct V{int d,x,y;};
static int fl(int a,int b){return a>=0?a/b:-((-a+b-1)/b);} // floor, b>0
static bool outside(const V*c,V p){
  for(int A=-1;A<=1;A++)for(int B=-1;B<=1;B++){ if(!A&&!B)continue;
    int lo=-1000000,hi=1000000;bool ok=true;
    for(int s=0;s<8&&ok;s++){int D=c[s].d-p.d,F=A*(c[s].x-p.x)+B*(c[s].y-p.y)+1; // need l*D>=F
      if(D==0)ok=F<=0; else if(D>0){int q=-fl(-F,D);if(q>lo)lo=q;} else {int q=fl(-F,-D);if(q<hi)hi=q;}
      if(lo>hi)ok=false;}
    if(ok)return true;}
  return false;}
int main(int n,char**a){int part=atoi(a[1]),np=atoi(a[2]),L0=atoi(a[3]);const int B=12;long tot=0,miss=0,tube=0,rig=0;int cnt=0;
 for(int d3=1;d3<=L0;d3++)for(int d2=0;d2<=d3;d2++)for(int d1=0;d1<=d2;d1++){int L=d1+d2+d3;if(L<2||L>L0)continue;
 for(int x3=0;x3<d3;x3++)for(int y3=0;y3<d3;y3++)for(int p=-B;p<=B;p++){ if(cnt++%np!=part)continue;
  for(int q=-B;q<=B;q++){ if(!d1&&(p<0||(!p&&q<=0)))continue;
  for(int r=-B;r<=B;r++)for(int s=-B;s<=B;s++){ if(!d2&&(r<0||(!r&&s<=0)))continue; if(d1==d2&&(r<p||(r==p&&s<=q)))continue;
   V g[3]={{d1,p,q},{d2,r,s},{d3,x3,y3}};
   int det=d1*(s*0+r*y3-s*x3)-p*(d2*y3-s*d3)+q*(d2*x3-r*d3);if(!det)continue;tot++;
   V c[8];int got=0;for(int m=0;m<8;m++){c[m]={0,0,0};for(int i=0;i<3;i++)if(m>>i&1){c[m].d+=g[i].d;c[m].x+=g[i].x;c[m].y+=g[i].y;}
     got|=1<<((c[m].d&1)*4+(c[m].x&1)*2+(c[m].y&1));}
   // degree parities having an interior degree
   int want=(L>=3?255:0xF0); // L=2: only degree one is interior
   if((got&want)==want)continue;
   int x0=99,x1=-99,y0=99,y1=-99;for(auto&v:c){if(v.x<x0)x0=v.x;if(v.x>x1)x1=v.x;if(v.y<y0)y0=v.y;if(v.y>y1)y1=v.y;}
   // start near the centre: most cases finish there
   int cx=(x0+x1)/2,cy=(y0+y1)/2,M=max(x1-x0,y1-y0)/2+1;
   for(int R=0;R<=M&&(got&want)!=want;R++)for(int X=cx-R;X<=cx+R&&(got&want)!=want;X++)for(int Y=cy-R;Y<=cy+R;Y++){
     if(abs(X-cx)!=R&&abs(Y-cy)!=R)continue;
     for(int d=0;d<=L;d++){int b=1<<((d&1)*4+(X&1)*2+(Y&1));if((got&b)||!(want&b))continue; if(!outside(c,{d,X,Y}))got|=b;}}
   int ms=want&~got;if(!ms)continue;miss++;
   bool T=false;for(int z=0;z<3&&!T;z++){V e=g[z];if(!e.d||e.x%e.d||e.y%e.d)continue;int u=e.x/e.d,w=e.y/e.d;V S=g[(z+1)%3],t=g[(z+2)%3];
     int a1=S.x-u*S.d,a2=S.y-w*S.d,b1=t.x-u*t.d,b2=t.y-w*t.d;
     if(abs(a1)==1&&abs(a2)==1&&abs(b1)==1&&abs(b2)==1&&a1*b1+a2*b2==0){T=true;
       int al=0;for(int D=0;D<2;D++){int X=(a1+b1)/2+1+D*u,Y=(a2+b2)/2+1+D*w;al|=1<<(D*4+(X&1)*2+(Y&1));}
       if(ms&~al){printf("BAD CLASS\n");return 1;}}}
   int np2=((ms&15)!=0)+((ms&240)!=0);if(T){tube+=np2;continue;}
   int k[3],su=0;for(int i=0;i<3;i++){k[i]=(g[i].d&1)*4+(g[i].x&1)*2+(g[i].y&1);su^=k[i];}
   bool dg=(d3==2)&&((!d1&&!d2)||(d1==1&&d2==1));
   if(dg&&k[0]&&k[1]&&k[2]&&k[0]!=k[1]&&k[1]!=k[2]&&k[0]!=k[2]&&!su){rig+=np2; if(d1==1&&!(abs(g[0].x-g[1].x)%2==1&&abs(g[0].y-g[1].y)==abs(g[0].x-g[1].x)&&abs(g[0].x-g[1].x)==1)){puts("RIGID WITHOUT DIAGONAL");return 1;} continue;}
   printf("UNCLASSIFIED (%d;%d,%d)(%d;%d,%d)(%d;%d,%d) %x\n",d1,p,q,d2,r,s,d3,x3,y3,ms);return 1;
  }}}}
 printf("part %d triples %ld triples missing %ld, by parity: tube %ld rigid %ld\n",part,tot,miss,tube,rig);}
