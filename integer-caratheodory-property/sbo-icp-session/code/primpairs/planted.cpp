// Pairs of primitive types at shared primitive points. args: cellsfile seed seconds mode(0 all,1 control: no primitivity needed) climb
#include <bits/stdc++.h>
using namespace std;typedef unsigned U;typedef unsigned __int128 W;mt19937_64 g;double rd(){return (g()>>11)*(1.0/9007199254740992.0);}int ri(int a){return g()%a;}
const int n=9,r=4;vector<U>R;int id[512];
struct Ty{int name;W m;vector<vector<pair<int,int>>>cell;mutable vector<int>last;};vector<Ty>T;
W uh(const string&s){W q=0;for(char c:s)q=q<<4|(W)(isdigit(c)?c-'0':c-'a'+10);return q;}
vector<int> rk(W m){vector<int>q(512,0);for(int i=0;i<126;i++)if(m>>i&1)for(int s=0;s<512;s++)q[s]=max(q[s],__builtin_popcount(R[i]&s));return q;}
bool prim(const Ty&t,const double*x){double y[512];y[0]=0;for(int s=1;s<512;s++)y[s]=y[s&(s-1)]+x[__builtin_ctz(s)];for(size_t c=0;c<t.cell.size();c++){auto&L=t.cell[c];int&h=t.last[c];if(y[L[h].first]>L[h].second+1e-7)continue;bool out=0;for(size_t i=0;i<L.size();i++)if(y[L[i].first]>L[i].second+1e-7){h=i;out=1;break;}if(!out)return 0;}return 1;}
struct Bs{int b[9];double inv[9][9],w[9],det;};
vector<array<double,9>>C;vector<U>CM;
bool setup(Bs&B){double a[9][18];for(int i=0;i<9;i++)for(int j=0;j<9;j++){a[i][j]=C[B.b[j]][i];a[i][9+j]=i==j;}B.det=1;for(int c=0;c<9;c++){int p=c;for(int i=c;i<9;i++)if(fabs(a[i][c])>fabs(a[p][c]))p=i;if(fabs(a[p][c])<1e-7)return 0;if(p!=c){swap_ranges(a[p],a[p]+18,a[c]);B.det=-B.det;}B.det*=a[c][c];double d=a[c][c];for(int j=0;j<18;j++)a[c][j]/=d;for(int i=0;i<9;i++)if(i!=c&&a[i][c]){double f=a[i][c];for(int j=0;j<18;j++)a[i][j]-=f*a[c][j];}}for(int i=0;i<9;i++)for(int j=0;j<9;j++)B.inv[i][j]=a[i][9+j];return 1;}
int pivot(Bs&B,int c){double d[9];for(int i=0;i<9;i++){d[i]=0;for(int j=0;j<9;j++)if(C[c][j])d[i]+=B.inv[i][j];}int l=-1;double t=1e9;for(int i=0;i<9;i++)if(d[i]>1e-7&&B.w[i]/d[i]<t){t=B.w[i]/d[i];l=i;}if(l<0)return 0;for(int i=0;i<9;i++)B.w[i]=i==l?t:max(0.,B.w[i]-t*d[i]);B.det*=d[l];for(int j=0;j<9;j++)B.inv[l][j]/=d[l];for(int i=0;i<9;i++)if(i!=l&&fabs(d[i])>1e-12)for(int j=0;j<9;j++)B.inv[i][j]-=d[i]*B.inv[l][j];B.b[l]=c;return 1;}
long steps=0;
double frac(Bs&B,int N,const double*x){int u=0;for(int s=0;s<N;s++){pivot(B,ri(C.size()));if(s%40==39){setup(B);for(int i=0;i<9;i++){B.w[i]=0;for(int j=0;j<9;j++)B.w[i]+=B.inv[i][j]*x[j];B.w[i]=max(B.w[i],0.);}}u+=fabs(fabs(B.det)-4)<.01;}steps+=N;return (double)u/N;}

int main(){for(U s=0;s<512;s++)if(__builtin_popcount(s)==4)R.push_back(s);
 int tri[4]={0b001011,0b010101,0b100110,0b111000};auto pc=[](U a){return __builtin_popcount(a);}; // K4 edges 01 02 03 12 13 23: triangles 013 124.. set below
 // edges: 0=01 1=02 2=03 3=12 4=13 5=23; triangles {0,1,3},{0,2,4},{1,2,5},{3,4,5}; opposite pairs {0,5},{1,4},{2,3}
 tri[0]=1|2|8;tri[1]=1|4|16;tri[2]=2|4|32;tri[3]=8|16|32;U S=63,a=33,b=33|18;
 for(U B:R){U t=B&S;if(pc(t)>3)continue;bool bad=0;for(int q:tri)if(t==(U)q)bad=1;if(bad||pc(B&a)>1||pc(B&b)>2)continue;array<double,9>x;for(int e=0;e<9;e++)x[e]=B>>e&1;C.push_back(x);CM.push_back(B);}
 printf("planted pair: %zu common bases\n",C.size());
 for(double eps:{.3,.1,.03,.01,.003}){int f=0,tot=0;for(int q=0;q<60;q++){ // x = (1-eps) centre + eps random
   Bs B;vector<int>fc;for(size_t z=0;z<C.size();z++)if(pc(CM[z]&a)==1&&pc(CM[z]&b)==2&&pc(CM[z]&S)==3)fc.push_back(z);int t=0;
   do{for(int k=0;k<9;k++)B.b[k]=k<6?fc[ri(fc.size())]:ri(C.size());}while(!setup(B)&&++t<5000);if(t>=5000)continue;double x[9];for(int e=0;e<9;e++)x[e]=(1-eps)*(e<6?.5:1./3);double w[9],s=0;for(double&z:w)s+=z=rd();for(int k=0;k<9;k++)for(int e=0;e<9;e++)x[e]+=eps*w[k]/s*C[B.b[k]][e];
   // start basis by random search over feasible bases
   bool ok=0;for(int t2=0;t2<20000&&!ok;t2++){for(int k=0;k<9;k++)B.b[k]=k<6?fc[ri(fc.size())]:ri(C.size());if(!setup(B))continue;ok=1;for(int k=0;k<9;k++){B.w[k]=0;for(int e=0;e<9;e++)B.w[k]+=B.inv[k][e]*x[e];if(B.w[k]<-1e-9)ok=0;}}if(!ok)continue;tot++;f+=frac(B,20000,x)==0;}
  printf("distance %.3f: no index-one basis met at %d of %d points\n",eps,f,tot);}}
