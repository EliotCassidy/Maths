// search N R MAXNODES PRINT PART PARTS < types : proof trees for one node on N elements of rank R (0/1 strings of bases).
// Floating-point LP. Every leaf gets an integer certificate, verified here in integers and again by check.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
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
int n,r,W;long leaves,maxNodes,hard=0;bool PR,OFF,NOBAD;        // functionals: y0..y(n-1), g, 1
struct Fail{int k;string s;};
struct Ineq{Row a;bool strict;};typedef vector<Ineq> Rows;
struct Reason{vector<int> need;};                              // indices into Q
struct Col{int v,g;Row a;vector<Reason> why;};
vector<Col> C;vector<Row> Q;map<Row,int> QI;vector<int> B,FL,RK;int id2[2][4096];
struct State{vector<char> on;vector<char> dead;vector<int> occ;}; // dead[q]: q<=0 is known
vector<char> TH;
Row unit(int i){Row z(W,0);z[i]=1;return z;}
Row cmb(int s,const Row&a,int t,const Row&b){Row c(W);for(int e=0;e<W;e++)c[e]=s*a[e]+t*b[e];return c;}
int dot(const Row&a,const Row&b){int t=0;for(int e=0;e<W;e++)t+=a[e]*b[e];return t;}
struct Cert{vector<pair<int,Z>> y;};
bool verify(const vector<Row>&A,const vector<char>&st,int m,const Cert&c){Z t=0;for(auto&q:c.y){if(q.second<0)return false;if(st[q.first])t+=q.second;}if(t<=0)return false;
  for(int i=0;i<m;i++){Z s=0;for(auto&q:c.y)s+=q.second*A[q.first][i];if(s>0)return false;}return true;}
// solve the square system exactly by fraction-free elimination
bool exact(const vector<Row>&A,const vector<char>&st,const vector<int>&var,const vector<int>&eq,int M,Cert&c,int ray=-1){int k=var.size();if((int)eq.size()!=k)return false;vector<vector<Z>> T(k,vector<Z>(k+1));
  for(int i=0;i<k;i++){for(int j=0;j<k;j++)T[i][j]=A[var[j]][eq[i]]+(st[var[j]]?M:0);T[i][k]=ray<0?1:ray>=(int)A.size()?(eq[i]==ray-(int)A.size()?-1:0):-(A[ray][eq[i]]+(st[ray]?M:0));}Z den=1;
  for(int j=0;j<k;j++){int p=j;while(p<k&&T[p][j]==0)p++;if(p==k)return false;swap(T[p],T[j]);Z q=T[j][j];for(int i=0;i<k;i++)if(i!=j){Z z=T[i][j];for(int h=0;h<=k;h++){Z a,b;if(__builtin_mul_overflow(T[i][h],q,&a)||__builtin_mul_overflow(z,T[j][h],&b))return false;Z d=a-b;if(d%den!=0)return false;T[i][h]=d/den;}}den=q;}
  c.y.clear();for(int i=0;i<k;i++){Z v=den<0?-T[i][k]:T[i][k];if(v)c.y.push_back({var[i],v});}if(ray>=0&&ray<(int)A.size())c.y.push_back({ray,den<0?-den:den});return true;}
// 1: w has positive margin on the strict rows. 0: certificate.
int point(const vector<Row>&A,const vector<char>&st,int m,vector<double>&w,Cert&cert){int n=A.size();const int M=8;vector<double> T(m*n),r(m),O(n);for(int i=0;i<m;i++){for(int j=0;j<n;j++)T[i*n+j]=A[j][i]+(st[j]?M:0);r[i]=1+1e-7*(1+(i*7919%1009)/1009.);}
  for(int j=0;j<n;j++)O[j]=st[j]?-1:0;vector<int> bs(m),nb(n);for(int i=0;i<m;i++)bs[i]=n+i;for(int j=0;j<n;j++)nb[j]=j;double val=0;
  auto rounded=[&](const vector<double>&y){cert.y.clear();for(int j=0;j<n;j++){long long z=llround(y[j]*1e8);if(z>0)cert.y.push_back({j,z});}return verify(A,st,m,cert);};
  auto current=[&](){vector<double> y(n,0);for(int i=0;i<m;i++)if(bs[i]<n)y[bs[i]]=max(0.,r[i]);return y;};
  for(int it=0;it<20000;it++){if(val>1./M+1e-4&&rounded(current()))return 0;
    int q=-1;double b=-1e-9;for(int j=0;j<n;j++)if(O[j]<b)b=O[j],q=j;
    if(q<0){double lam=1/val-M;if(lam<1e-7){vector<int> var,eq;for(int i=0;i<m;i++)if(bs[i]<n)var.push_back(bs[i]);for(int j=0;j<n;j++)if(nb[j]>=n)eq.push_back(nb[j]-n);hard++;if(exact(A,st,var,eq,M,cert)&&verify(A,st,m,cert))return 0;throw Fail{3,"NOCERT"};}
      w.assign(m,0);double t=0;for(int j=0;j<n;j++)if(nb[j]>=n)w[nb[j]-n]=max(0.,O[j]),t+=max(0.,O[j]);for(double&x:w)x=x/t<1e-9?0:x/t;return 1;}
    int p=-1;double rr=1e18;for(int i=0;i<m;i++)if(T[i*n+q]>1e-9){double z=r[i]/T[i*n+q];if(z<rr)rr=z,p=i;}
    if(p<0){auto y=current();double step=1/-O[q];if(nb[q]<n)y[nb[q]]+=step;for(int i=0;i<m;i++)if(bs[i]<n)y[bs[i]]=max(0.,y[bs[i]]-step*T[i*n+q]);if(rounded(y))return 0;{vector<int> var,eq;for(int i=0;i<m;i++)if(bs[i]<n)var.push_back(bs[i]);for(int j=0;j<n;j++)if(nb[j]>=n)eq.push_back(nb[j]-n);hard++;if(exact(A,st,var,eq,M,cert,nb[q])&&verify(A,st,m,cert))return 0;}throw Fail{3,"NORAY"};}
    double*P=&T[p*n];double z=P[q];for(int j=0;j<n;j++)P[j]/=z;r[p]/=z;P[q]=1/z;for(int i=0;i<m;i++)if(i!=p&&T[i*n+q]!=0){double*I=&T[i*n];double a=I[q];I[q]=0;for(int j=0;j<n;j++)I[j]-=a*P[j];r[i]-=a*r[p];}double a=O[q];O[q]=0;for(int j=0;j<n;j++)O[j]-=a*P[j];val-=a*r[p];swap(bs[p],nb[q]);}
  throw Fail{3,"CYCLE"};}

// bases a (g=1 or equal g) and b coexist only if for some pairing of the exchanged points, with one pair excepted
// if g changes, all exchanges along the other pairs give traces that are still possible, on both sides.
bool clash(const State&S,int a,int b){if(OFF)return false;if(C[a].g<C[b].g)swap(a,b);int v=C[a].v,u=C[b].v,gv=C[a].g,gu=C[b].g;if(u==v)return false;
  int p[8],q[8],k=0,l=0,o[8];for(int h=0;h<n;h++){if((v&~u)>>h&1)p[k++]=1<<h;if((u&~v)>>h&1)q[l++]=1<<h;}for(int i=0;i<k;i++)o[i]=i;
  do{static vector<int> X;X.clear();
    for(int A=1;A<1<<k;A++){int D=0;for(int i=0;i<k;i++)if(A>>i&1)D|=p[i]|q[o[i]];int c=id2[gv][v^D],d=id2[gu][u^D];if((c>=0&&!S.on[c])||(d>=0&&!S.on[d]))X.push_back(A);}
    if(X.empty())return false;if(gv!=gu){int m=(1<<k)-1;for(int A:X)m&=A;if(m)return false;}
  }while(next_permutation(o,o+k));return true;}
bool alive(const State&S,int c){for(auto&w:C[c].why){bool ok=true;for(int q:w.need)if(S.dead[q]){ok=false;break;}if(ok)return true;}return false;}
bool propagate(State&S){for(bool ch=true;ch;){ch=false;for(int a:S.occ){if(!S.on[a])return false;for(size_t b=0;b<C.size();b++)if(S.on[b]&&clash(S,a,b)){S.on[b]=0;ch=true;}if(!S.on[a])return false;}}return true;}
void solve(State S,Rows R){if(++leaves>maxNodes)throw Fail{2,"LIMIT"};
  if(!propagate(S)){if(PR)puts("X");return;}
  vector<int> id;for(size_t j=0;j<C.size();j++)if(S.on[j])id.push_back(j);int m=id.size();vector<Row> A;vector<char> st;vector<int> src;map<pair<Row,bool>,int> seen;
  for(size_t t=0;t<R.size();t++){Row a(m);bool zero=true,pos=true;for(int i=0;i<m;i++){a[i]=dot(R[t].a,C[id[i]].a);zero&=!a[i];pos&=a[i]>=0;}if(zero&&R[t].strict){if(PR)printf("L %zu 1\n",t);return;}if(pos&&!R[t].strict)continue;if(seen.insert({{a,R[t].strict},0}).second)A.push_back(a),st.push_back(R[t].strict),src.push_back(t);}
  vector<double> w;Cert ce;if(!point(A,st,m,w,ce)){for(auto&q:ce.y)assert(q.second<(Z)4e18);if(PR){printf("L");for(auto&q:ce.y)printf(" %d %lld",src[q.first],(long long)q.second);puts("");}return;}
  vector<double> x(W,0);for(int i=0;i<m;i++)if(w[i]>0)for(int e=0;e<W;e++)x[e]+=w[i]*C[id[i]].a[e];
  vector<double> val(Q.size());for(size_t q=0;q<Q.size();q++){double t=0;for(int e=0;e<W;e++)t+=Q[q][e]*x[e];val[q]=t;}
  auto branch=[&](int q){if(PR){printf("N");for(int z:Q[q])printf(" %d",z);puts("");}
    State T=S;T.dead[q]=1;for(int c:id)if(!alive(T,c))T.on[c]=0;Rows U=R;U.push_back({cmb(-1,Q[q],0,Q[q]),false});solve(T,U);R.push_back({Q[q],true});solve(S,R);};
  auto good=[&](int q,int lev){return !S.dead[q]&&(val[q]>1e-7||(!lev&&!TH[q]));};
  for(int lev=0;lev<2;lev++){                                  // first only the inequalities f*g>slack, then all
    map<int,double> sc;for(int i=0;i<m;i++)if(w[i]>0){bool fine=false;map<int,double> loc;for(auto&y:C[id[i]].why){bool dead=false,viol=false;for(int q:y.need)dead|=S.dead[q],viol|=!good(q,lev);if(dead)continue;if(!viol){fine=true;break;}for(int q:y.need)if(!good(q,lev))loc[q]=w[i]*(0.01-val[q]);}if(!fine)for(auto&z:loc)sc[z.first]+=z.second;}
    if(!sc.empty()){int q=-1;double b=-1;for(auto&z:sc)if(z.second>b)b=z.second,q=z.first;branch(q);return;}
    int a=-1,b=-1;double bst=0;for(int i=0;i<m;i++)if(w[i]>0)for(int k=i+1;k<m;k++)if(w[k]>0&&min(w[i],w[k])>bst&&clash(S,id[i],id[k]))bst=min(w[i],w[k]),a=id[i],b=id[k];
    if(a>=0){int d=0,e=0;for(int k:id)d+=clash(S,a,k),e+=clash(S,b,k);if(e>d)swap(a,b);if(PR)printf("P %d %d\n",C[a].v,C[a].g);State T=S;T.occ.push_back(a);solve(T,R);S.on[a]=0;solve(S,R);return;}
    State T=S;for(size_t c=0;c<C.size();c++)if(T.on[c]){bool ok=false;for(auto&y:C[c].why){bool gd=true;for(int q:y.need)if(!good(q,lev)){gd=false;break;}if(gd){ok=true;break;}}if(!ok)T.on[c]=0;}
    // a clash that uses columns impossible at x: branch on the inequality that kills most of them
    bool hit=false;for(int i=0;i<m&&!hit;i++)if(w[i]>0)for(int k=i+1;k<m&&!hit;k++)if(w[k]>0&&clash(T,id[i],id[k]))hit=true;
    if(hit){map<int,int> cnt;for(size_t c=0;c<C.size();c++)if(S.on[c]&&!T.on[c])for(auto&y:C[c].why)for(int q:y.need)if(!S.dead[q]&&!good(q,lev))cnt[q]++;int q=-1,b=0;for(auto&z:cnt)if(z.second>b)b=z.second,q=z.first;assert(q>=0);branch(q);return;}}
  string o="OPEN";char t[64];for(double z:x){snprintf(t,64," %.4f",z);o+=t;}for(int i=0;i<m;i++)if(w[i]>0){snprintf(t,64," |%.4f %d %d",w[i],C[id[i]].v,C[id[i]].g);o+=t;}throw Fail{1,o};}
int need(const Row&q){auto it=QI.find(q);if(it!=QI.end())return it->second;int k=Q.size();QI[q]=k;Q.push_back(q);return k;}
int main(int c,char**a){assert(c==7);n=atoi(a[1]);assert(n<=12);r=atoi(a[2]);maxNodes=atol(a[3]);PR=atoi(a[4]);int part=atoi(a[5]),parts=atoi(a[6]);W=n+2;OFF=getenv("NOEXCHANGE");NOBAD=getenv("ONLYG1");string L;long num=-1;
  while(cin>>L){num++;if(num%parts!=part)continue;vector<char> isB(1<<n,0);B.clear();int j=0;for(int v=0;v<1<<n;v++)if(PC(v)==r&&L[j++]=='1')B.push_back(v),isB[v]=1;assert(j==(int)L.size());
    vector<int> rk(1<<n,0);for(int S=0;S<1<<n;S++)for(int v:B)rk[S]=max(rk[S],PC(v&S));int E=(1<<n)-1;
    auto conn=[&](int S,int base){for(int T=(S-1)&S;T;T=(T-1)&S)if(rk[T|base]+rk[(S&~T)|base]==rk[S|base]+rk[base])return false;return true;}; // (M|S u base)/base
    if(!conn(E,0)){if(!PR)printf("DISCONNECTED %ld\n",num);continue;}FL.clear();for(int S=1;S<E;S++)if(PC(S)>1&&PC(E&~S)>1&&conn(S,0)&&conn(E&~S,S))FL.push_back(S);
    Row g=unit(n),one=unit(n+1);C.clear();Q.clear();QI.clear();TH.clear();memset(id2,-1,sizeof id2);
    auto slack=[&](int S){Row z(W,0);for(int e=0;e<n;e++)z[e]=-(S>>e&1);z[n+1]=rk[S];return z;};
    for(int gg=1;gg>=0;gg--)for(int v:B){Col q;q.v=v;q.g=gg;q.a=Row(W,0);for(int e=0;e<n;e++)q.a[e]=v>>e&1;q.a[n]=gg;q.a[n+1]=1;vector<Row> h;if(gg)h.push_back(g);for(int e=0;e<n;e++)h.push_back(v>>e&1?unit(e):cmb(1,one,-1,unit(e)));for(int S:FL)if(rk[S]-PC(v&S)==1)h.push_back(slack(S));
      for(int S:FL){int f=rk[S]-PC(v&S);if(f>1){Reason w;for(auto&y:h){w.need.push_back(need(cmb(f,y,-1,slack(S))));TH.resize(Q.size());if(y==g)TH[w.need.back()]=1;if(NOBAD)break;}q.why.push_back(w);}}
      if(NOBAD&&!gg)q.why.assign(1,Reason());
      id2[gg][v]=C.size();C.push_back(q);}
    Rows R;R.push_back({g,true});for(int e=0;e<n;e++){R.push_back({cmb(1,unit(e),-1,g),false});R.push_back({cmb(1,cmb(1,one,-1,unit(e)),-1,g),false});}R.push_back({cmb(1,one,-2,g),false});for(int S:FL)R.push_back({slack(S),true});
    State S;S.on.assign(C.size(),1);S.dead.assign(Q.size(),0);for(size_t i=0;i<C.size();i++)if(C[i].why.empty())S.on[i]=0;
    leaves=0;if(PR)printf("TYPE %ld\n",num);
    try{solve(S,R);printf("%s %ld bases %zu facets %zu nodes %ld\n",PR?"DONE":"PROVED",num,B.size(),FL.size(),leaves);}catch(Fail&f){printf("%s %ld bases %zu facets %zu nodes %ld %s\n",f.k==1?"OPEN":"STOP",num,B.size(),FL.size(),leaves,f.s.c_str());}
    fflush(stdout);}}
