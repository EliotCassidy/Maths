// search MODE H PART PARTS < y8.txt : proof trees for one node Y8 and at most one node of rank three.
// MODE 1: no other node is needed (J = {Y8}). MODE 2: J = {Y8, node with a critical line l}.
// H: index 0..7 of the critical circuit-hyperplane, or -1. Everything printed is checked again by check.py.
// The LP is floating point. Every leaf gets an integer certificate that is verified here in integers.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif
#define PC __builtin_popcount
typedef __int128 Z;typedef vector<int> Row;
const int N=13;                 // y0..y7, g, phi, 1, h, alpha
struct Ineq{Row a;bool strict;};
typedef vector<Ineq> Rows;
struct Col{int v,g,p,why,k;Row a;vector<Row> need;};
vector<Col> C;vector<int> CH,B;bool isB[256],good[256];int CS;char SF[256][256];signed char RF[2][65536];
long leaves,maxNodes=200000,total=0,hard=0;
Row unit(int i){Row r(N,0);r[i]=1;return r;}
Row cmb(int s,const Row&a,int t,const Row&b){Row c(N);for(int e=0;e<N;e++)c[e]=s*a[e]+t*b[e];return c;}
Row slack(int K){Row a(N,0);for(int e=0;e<8;e++)a[e]=-(K>>e&1);a[10]=3;return a;}
int f(int K,int v){return 3-PC(K&v);}
int dot(const Row&a,const Row&b){int t=0;for(int e=0;e<N;e++)t+=a[e]*b[e];return t;}
struct Cert{vector<pair<int,Z>> y;};
bool verify(const vector<Row>&A,const vector<char>&st,int m,const Cert&c){Z t=0;for(auto&q:c.y){if(q.second<0)return false;if(st[q.first])t+=q.second;}if(t<=0)return false;
  for(int i=0;i<m;i++){Z s=0;for(auto&q:c.y)s+=q.second*A[q.first][i];if(s>0)return false;}return true;}
// solve the square system exactly by fraction-free elimination
bool exact(const vector<Row>&A,const vector<char>&st,const vector<int>&var,const vector<int>&eq,int M,Cert&c){int k=var.size();if((int)eq.size()!=k)return false;vector<vector<Z>> T(k,vector<Z>(k+1));
  for(int i=0;i<k;i++){for(int j=0;j<k;j++)T[i][j]=A[var[j]][eq[i]]+(st[var[j]]?M:0);T[i][k]=1;}Z den=1;
  for(int j=0;j<k;j++){int p=j;while(p<k&&T[p][j]==0)p++;if(p==k)return false;swap(T[p],T[j]);Z q=T[j][j];for(int i=0;i<k;i++)if(i!=j){Z z=T[i][j];for(int h=0;h<=k;h++){Z a,b;if(__builtin_mul_overflow(T[i][h],q,&a)||__builtin_mul_overflow(z,T[j][h],&b))return false;Z d=a-b;if(d%den!=0)return false;T[i][h]=d/den;}}den=q;}
  c.y.clear();for(int i=0;i<k;i++){Z v=den<0?-T[i][k]:T[i][k];if(v)c.y.push_back({var[i],v});}return true;}
// 1: w has positive margin on the strict rows. 0: certificate.
int point(const vector<Row>&A,const vector<char>&st,int m,vector<double>&w,Cert&cert){int n=A.size();const int M=8;vector<double> T(m*n),r(m),O(n);for(int i=0;i<m;i++){for(int j=0;j<n;j++)T[i*n+j]=A[j][i]+(st[j]?M:0);r[i]=1+1e-7*(1+(i*7919%1009)/1009.);}
  for(int j=0;j<n;j++)O[j]=st[j]?-1:0;vector<int> bs(m),nb(n);for(int i=0;i<m;i++)bs[i]=n+i;for(int j=0;j<n;j++)nb[j]=j;double val=0;
  auto rounded=[&](const vector<double>&y){cert.y.clear();for(int j=0;j<n;j++){long long z=llround(y[j]*1e8);if(z>0)cert.y.push_back({j,z});}return verify(A,st,m,cert);};
  auto current=[&](){vector<double> y(n,0);for(int i=0;i<m;i++)if(bs[i]<n)y[bs[i]]=max(0.,r[i]);return y;};
  for(int it=0;it<20000;it++){if(val>1./M+1e-4&&rounded(current()))return 0;
    int q=-1;double b=-1e-9;for(int j=0;j<n;j++)if(O[j]<b)b=O[j],q=j;
    if(q<0){double lam=1/val-M;if(lam<1e-7){vector<int> var,eq;for(int i=0;i<m;i++)if(bs[i]<n)var.push_back(bs[i]);for(int j=0;j<n;j++)if(nb[j]>=n)eq.push_back(nb[j]-n);hard++;if(exact(A,st,var,eq,M,cert)&&verify(A,st,m,cert))return 0;puts("NOCERT");exit(3);}
      w.assign(m,0);double t=0;for(int j=0;j<n;j++)if(nb[j]>=n)w[nb[j]-n]=max(0.,O[j]),t+=max(0.,O[j]);for(double&x:w)x=x/t<1e-9?0:x/t;return 1;}
    int p=-1;double rr=1e18;for(int i=0;i<m;i++)if(T[i*n+q]>1e-9){double z=r[i]/T[i*n+q];if(z<rr)rr=z,p=i;}
    if(p<0){auto y=current();double step=1/-O[q];y[q]+=step;for(int i=0;i<m;i++)if(bs[i]<n)y[bs[i]]=max(0.,y[bs[i]]-step*T[i*n+q]);if(rounded(y))return 0;puts("NORAY");exit(3);}
    double*P=&T[p*n];double z=P[q];for(int j=0;j<n;j++)P[j]/=z;r[p]/=z;P[q]=1/z;for(int i=0;i<m;i++)if(i!=p&&T[i*n+q]!=0){double*I=&T[i*n];double a=I[q];I[q]=0;for(int j=0;j<n;j++)I[j]-=a*P[j];r[i]-=a*r[p];}double a=O[q];O[q]=0;for(int j=0;j<n;j++)O[j]-=a*P[j];val-=a*r[p];swap(bs[p],nb[q]);}
  puts("CYCLE");exit(3);}
// Can a base with trace v, g=1 and one with trace u coexist? If not, every pairing of the exchanged points, with at most
// one pair on the path that changes g, contains an exchange along free pairs to a good trace.
bool refuted(int v,int u,bool same){
  static const bool off=getenv("NOEXCHANGE");if(off)return false; // control: must end OPEN
  signed char&z=RF[same][v<<8|u];if(z>=0)return z;int p[4],q[4],k=0,l=0;for(int h=0;h<8;h++){if((v&~u)>>h&1)p[k++]=1<<h;if((u&~v)>>h&1)q[l++]=1<<h;}if(!k)return z=0;int o[4]={0,1,2,3};
  do{for(int nf=same?-1:0;nf<(same?0:k);nf++){bool hit=false;for(int A=1;A<(1<<k)&&!hit;A++){if(nf>=0&&(A>>nf&1))continue;int X=v;for(int i=0;i<k;i++)if(A>>i&1)X^=p[i]|q[o[i]];if(good[X])hit=true;}if(!hit)return z=0;}}while(next_permutation(o,o+k));return z=1;}
bool enemies(const Col&a,const Col&b){if(CS>=0)for(int z=0;z<2;z++){const Col&A=z?b:a,&U=z?a:b;if(A.g&&A.p==2&&good[A.v]&&U.p==0){if(!U.g&&SF[A.v][U.v]==3&&(CS||(U.k&~A.k)))return true;if(U.g&&!CS&&SF[A.v][U.v]&&(U.k&~A.k))return true;}}
  const Col&A=a.g?a:b,&U=a.g?b:a;return A.g&&A.p+U.p<2&&A.v!=U.v&&refuted(A.v,U.v,U.g);}
void name(const Col&c){printf(" %d %d %d %d %d",c.v,c.g,c.p,c.why,c.k);}
void solve(vector<char> on,Rows R){if(++leaves>maxNodes){puts("LIMIT");exit(2);}
  vector<int> id;for(size_t j=0;j<C.size();j++)if(on[j])id.push_back(j);int m=id.size();vector<Row> A;vector<char> st;vector<int> src;map<pair<Row,bool>,int> seen;
  for(size_t t=0;t<R.size();t++){Row a(m);bool zero=true,pos=true;for(int i=0;i<m;i++){a[i]=dot(R[t].a,C[id[i]].a);zero&=!a[i];pos&=a[i]>=0;}if(zero&&R[t].strict){printf("L %zu 1\n",t);return;}if(pos&&!R[t].strict)continue;if(seen.insert({{a,R[t].strict},0}).second)A.push_back(a),st.push_back(R[t].strict),src.push_back(t);}
  vector<double> w;Cert ce;if(!point(A,st,m,w,ce)){printf("L");for(auto&q:ce.y)printf(" %d %lld",src[q.first],(long long)q.second),assert(q.second<(Z)4e18);puts("");return;}
  vector<double> x(N,0);for(int i=0;i<m;i++)if(w[i]>0)for(int e=0;e<N;e++)x[e]+=w[i]*C[id[i]].a[e];
  auto val=[&](const Row&a){double t=0;for(int e=0;e<N;e++)t+=a[e]*x[e];return t;};
  auto pairs=[&](){int a=-1,b=-1;double bst=0;for(int i=0;i<m;i++)if(w[i]>0)for(int k=i+1;k<m;k++)if(w[k]>0&&min(w[i],w[k])>bst&&enemies(C[id[i]],C[id[k]]))bst=min(w[i],w[k]),a=id[i],b=id[k];
    if(a<0)return false;vector<char> ea(C.size(),0),eb=ea;int d=0,e=0;for(int k:id)d+=ea[k]=enemies(C[a],C[k]),e+=eb[k]=enemies(C[b],C[k]);if(e>d)swap(a,b),swap(ea,eb);
    printf("P");name(C[a]);puts("");vector<char> o=on;for(int k:id)if(ea[k])o[k]=0;solve(o,R);on[a]=0;solve(on,R);return true;};
  auto needs=[&](){map<Row,double> sc;for(int i=0;i<m;i++)if(w[i]>0)for(auto&q:C[id[i]].need){double t=val(q);if(t<=1e-7)sc[q]+=w[i]*(0.01-t);}if(sc.empty())return false;Row q;double b=-1;for(auto&z:sc)if(z.second>b)b=z.second,q=z.first;
    printf("N");for(int z:q)printf(" %d",z);puts("");vector<char> o=on;for(int c:id)if(count(C[c].need.begin(),C[c].need.end(),q))o[c]=0;Row nq=q;for(int&z:nq)z=-z;Rows Q=R;Q.push_back({nq,false});solve(o,Q);R.push_back({q,true});solve(on,R);return true;};
  if(CS>=0?(pairs()||needs()):(needs()||pairs()))return;
  printf("OPEN");for(int e=0;e<N;e++)printf(" %.4f",x[e]);for(int i=0;i<m;i++)if(w[i]>0){printf(" |%.4f",w[i]);name(C[id[i]]);}puts("");exit(1);}
int safe(int a,int b){if(!good[a])return 0;if(a==b)return 3;int p[4],q[4],k=0,l=0,best=0;for(int h=0;h<8;h++){if((a&~b)>>h&1)p[k++]=1<<h;if((b&~a)>>h&1)q[l++]=1<<h;}int o[4]={0,1,2,3};
  do{bool sbo=true,ok=true;for(int A=1;A<1<<k;A++){int X=a;for(int i=0;i<k;i++)if(A>>i&1)X^=p[i]|q[o[i]];if(!isB[X])sbo=false;if(X!=b&&!good[X])ok=false;}if(sbo&&ok)best=max(best,good[b]?3:1);}while(next_permutation(o,o+k));return best;}
void column(int mode,int v,int g,int p,int why,int kk){Col q;q.v=v;q.g=g;q.p=p;q.why=why;q.k=kk;q.a=Row(N,0);for(int e=0;e<8;e++)q.a[e]=v>>e&1;q.a[8]=g;q.a[9]=p;q.a[10]=1;q.a[11]=kk&1;q.a[12]=kk>>1;
  if(why>=0){vector<Row> h1;for(int e=0;e<8;e++)h1.push_back(v>>e&1?unit(e):cmb(1,unit(10),-1,unit(e)));if(g)h1.push_back(unit(8));if(mode==2&&p==1)h1.push_back(unit(9));if(CS==0)for(int z=0;z<2;z++)h1.push_back(kk>>z&1?unit(11+z):cmb(1,unit(10),-1,unit(11+z)));for(int K:CH)if(f(K,v)==1)h1.push_back(slack(K));
    for(auto&h:h1)q.need.push_back(why?cmb(f(why,v),h,-1,slack(why)):cmb(2,h,-1,unit(9)));}
  C.push_back(q);}
int main(int c,char**a){assert(c==5);int mode=atoi(a[1]),hi=atoi(a[2]),part=atoi(a[3]),parts=atoi(a[4]);string L;getline(cin,L);int j=0;for(int v=0;v<256;v++)if(PC(v)==4){if(L[j++]=='1')B.push_back(v),isB[v]=true;else CH.push_back(v);}
  int H=hi<0?0:CH[hi];vector<int> use;for(int K:CH)if(isB[255^K])use.push_back(K);long cs=0,mx=0;int number=-1;
  for(int s=0;s<1<<use.size();s++){vector<int> KS;bool only=true;for(size_t i=0;i<use.size();i++)if(s>>i&1){KS.push_back(use[i]);if(use[i]!=H)only=false;}if(only&&(mode==2||!H))continue;if(++number%parts!=part)continue;
    fill(good,good+256,false);for(int v:B)good[v]=true;for(auto&z:RF)fill(z,z+65536,-1);if(H)for(int v:B)if(f(H,v)>=2)good[v]=false;for(int K:use)good[255^K]=!count(KS.begin(),KS.end(),K);
    Row g=unit(8),phi=unit(9),one=unit(10);Rows R;R.push_back({g,true});for(int e=0;e<8;e++){R.push_back({cmb(1,unit(e),-1,g),false});R.push_back({cmb(1,cmb(1,one,-1,unit(e)),-1,g),false});}R.push_back({cmb(1,one,-2,g),false});
    for(int K:CH){R.push_back({slack(K),true});if(K==H)R.push_back({cmb(2,g,-1,slack(K)),true});else R.push_back({cmb(1,slack(K),-2,g),false});if(count(KS.begin(),KS.end(),K))R.push_back({cmb(3,g,-1,slack(K)),true});}
    if(mode==2){R.push_back({phi,true});R.push_back({cmb(2,g,-1,phi),true});R.push_back({cmb(1,cmb(1,phi,1,one),-5,g),false});}
    for(int v:B)for(int u:B)SF[v][u]=safe(v,u);
    int from=mode==2&&!H?0:-1,to=mode==2&&!H?2:0;
    for(CS=from;CS<to;CS++){vector<int> refs;if(CS<0)refs.push_back(0);else for(int v:B)if(good[v])refs.push_back(v);
      for(int ref:refs){Rows Q=R;if(!CS){for(int z=11;z<13;z++){Q.push_back({cmb(1,unit(z),-1,g),false});Q.push_back({cmb(1,cmb(1,one,-1,unit(z)),-1,g),false});}Row y=cmb(1,cmb(1,phi,1,one),-3,g);y[11]=y[12]=-1;Q.push_back({y,false});}
        C.clear();
        for(int v:B)for(int gg=1;gg>=0;gg--){
          if(mode==1){if(gg&&good[v])continue;column(1,v,gg,0,-1,0);continue;}
          for(int kk=0;kk<(CS?1:4);kk++)for(int p=0;p<3;p++)if(PC(kk)<=p+1){if(gg&&p<2&&good[v])continue;
            int z=SF[ref][v];if(CS==1&&!gg&&!p&&z==3)continue;if(CS==0){if(gg&&p==2&&good[v]){if(z==3&&kk!=3)continue;}else if(gg){if(z&&!kk)continue;}else if(z==3&&!kk)continue;}
            if(p==2)column(2,v,gg,p,0,kk);for(int K:CH)if(f(K,v)>=2&&(!gg||K==H||v==(255^K)))column(2,v,gg,p,K,kk);}}
        vector<char> on(C.size(),1);for(size_t i=0;i<C.size();i++)if(!C[i].p)for(int K:KS)if(C[i].v!=(255^K)&&refuted(255^K,C[i].v,C[i].g))on[i]=0;
        printf("CASE %d %d %d %d %d\n",mode,H,s,CS,ref);leaves=0;solve(on,Q);total+=leaves;mx=max(mx,leaves);cs++;}}}
  fprintf(stderr,"mode %d H %d part %d/%d: PROVED cases %ld systems %ld largest %ld exact solves %ld\n",mode,H,part,parts,cs,total,mx,hard);printf("END\n");}
