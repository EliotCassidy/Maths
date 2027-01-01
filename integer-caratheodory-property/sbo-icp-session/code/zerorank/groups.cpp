// SAMPLING, exact integers.  Looks for optimal states that parity steps and reallocations could never leave, when no base
// annihilates the low rows.  K has coordinates (d;u1,u2,u3) with u1+u2+u3+u4=0 after a shear.  A state is a double sum X
// and independent differences e_i with sum W-3X.  The region P is grown at random to a maximal one missing the class of
// W+j for every nonzero j in a MODE-dimensional space of classes, inside a box.  W/3 is an interior point.  A move takes
// a set J of groups and a shift v; some surviving state must contain the other groups unchanged.  With MODE>0 the span
// of the e_i must meet the classes, as it does in a failure.  MODE=0 drops this and is a control: it does find traps.
// Usage: groups SEED REGIONS SPATIAL DEGREE BOX DEGREEBOX CAP MODE
#include <bits/stdc++.h>
using namespace std;
typedef array<int,4> V;
V operator+(V a,V b){for(int i=0;i<4;i++)a[i]+=b[i];return a;}
V operator-(V a,V b){for(int i=0;i<4;i++)a[i]-=b[i];return a;}
V operator*(int n,V a){for(int&x:a)x*=n;return a;}
const int LM=14; // slopes
int NF[14][3];
struct Reg{ bool W0=false; int M[14][2*LM+1]; int lo,hi; Reg(){for(auto&r:M)for(int&x:r)x=1e6;lo=1e6;hi=-1e6;}
 void add(V p){lo=min(lo,p[0]);hi=max(hi,p[0]);for(int f=0;f<14;f++){int c=NF[f][0]*p[1]+NF[f][1]*p[2]+NF[f][2]*p[3];for(int l=-LM;l<=LM;l++)M[f][l+LM]=min(M[f][l+LM],l*p[0]+c);}}
 int mn(int f,int l)const{int g=f<7?f+7:f-7;return M[f][l+LM]-(M[f][l+LM]==-M[g][-l+LM]?1:0);}
 void bounds(int d,int*L)const{for(int f=0;f<14;f++){int b=-1e6;for(int l=-LM;l<=LM;l++)b=max(b,(W0?mn(f,l):M[f][l+LM])-l*d);L[f]=b;}}
 bool has(V p)const{int e0=W0&&lo==hi;if(p[0]<lo-e0||p[0]>hi+e0)return false;for(int f=0;f<14;f++){int c=NF[f][0]*p[1]+NF[f][1]*p[2]+NF[f][2]*p[3];for(int l=-LM;l<=LM;l++)if(l*p[0]+c<(W0?mn(f,l):M[f][l+LM]))return false;}return true;}
 template<class F> bool each(int step,V m,F fn)const{ // points congruent to m mod step; stop when fn true
  int e0=W0&&lo==hi;for(int d=lo-e0;d<=hi+e0;d++){if(((d-m[0])%step+step)%step)continue;int L[14];bounds(d,L);
   // f index: 0..6 = subsets 1..7, 7..13 negatives
   auto lo1=[&](int s){return L[s-1];};auto hi1=[&](int s){return -L[s-1+7];};
   auto st=[&](int a,int mm){int r=((a-mm)%step+step)%step;return r?a+step-r:a;};
   for(int x=st(lo1(1),m[1]);x<=hi1(1);x+=step)for(int y=st(max(lo1(2),lo1(3)-x),m[2]);y<=min(hi1(2),hi1(3)-x);y+=step)
    for(int z=st(max({lo1(4),lo1(5)-x,lo1(6)-y,lo1(7)-x-y}),m[3]);z<=min({hi1(4),hi1(5)-x,hi1(6)-y,hi1(7)-x-y});z+=step)
     if(fn(V{d,x,y,z}))return true;}
  return false;}
 bool misses(V m)const{return !each(2,m,[](V){return true;});}
};
int rk(vector<V> a){int r=0;for(int c=0;c<4&&r<(int)a.size();c++){int p=-1;for(int i=r;i<(int)a.size();i++)if(a[i][c]){p=i;break;}if(p<0)continue;swap(a[p],a[r]);for(int i=r+1;i<(int)a.size();i++)if(a[i][c]){int u=a[i][c],w=a[r][c];int g=0;for(int j=0;j<4;j++){a[i][j]=a[i][j]*w-a[r][j]*u;g=__gcd(g,abs(a[i][j]));}if(g>1)for(int&x:a[i])x/=g;}r++;}return r;}
struct State{V X;vector<V> e; bool operator<(const State&o)const{return tie(X,e)<tie(o.X,o.e);} bool operator==(const State&o)const{return X==o.X&&e==o.e;}};
int cls(V v){return (v[0]&1)|(v[1]&1)<<1|(v[2]&1)<<2|(v[3]&1)<<3;}
V sumset(const vector<V>&e,int J){V s{};for(size_t i=0;i<e.size();i++)if(J>>i&1)s=s+e[i];return s;}
bool third(V v){for(int x:v)if(x%3)return false;return true;}
vector<V> ms;int UB=0; // nonzero classes of the outside span that must be met
int bar(vector<V> e);
bool good(const vector<V>&e){ // independent, no triple, some parity relation
 if(rk(e)<(int)e.size())return false;bool rel=false;if(UB&&!(bar(e)&UB))return false;
 for(int J=1;J<1<<e.size();J++){V s=sumset(e,J);if(third(s))return false;if(!cls(s))rel=true;}return rel;}
int bar(vector<V> e){ // classes of the saturated lattice of span(e)
 int n=e.size();for(;;){int J=0;for(int K=1;K<1<<n;K++)if(!cls(sumset(e,K))){J=K;break;}if(!J)break;V s=sumset(e,J);for(int&x:s)x/=2;int i=__builtin_ctz(J);e[i]=s;}
 int b=0;for(int K=0;K<1<<n;K++)b|=1<<cls(sumset(e,K));return b;}
V W,m;
void addz(Reg&r,const State&s){for(int J=0;J<1<<s.e.size();J++){V p=s.X+sumset(s.e,J);r.add(p);}}
struct Move{int J;V v;};
map<State,vector<Move>> mc;
const vector<Move>& moves(const State&s){auto it=mc.find(s);if(it!=mc.end())return it->second;vector<Move> r;int n=s.e.size();
 for(int J=1;J<1<<n;J++){Reg q;for(int K=J;;K=(K-1)&J){q.add(sumset(s.e,K));if(!K)break;}V E=sumset(s.e,J);
  q.each(1,V{},[&](V v){if(v==V{})return false;if(q.has(E-2*v))r.push_back({J,v});return false;});}
 return mc[s]=r;}
typedef pair<V,vector<V>> Key;
struct H{size_t operator()(const Key&k)const{size_t h=1469598103934665603ULL;auto f=[&](V v){for(int x:v){h^=x+50;h*=1099511628211ULL;}};f(k.first);for(V v:k.second)f(v);return h;}};
int main(int ac,char**av){ for(int s=1;s<8;s++)for(int i=0;i<3;i++){NF[s-1][i]=s>>i&1;NF[s+6][i]=-(s>>i&1);}
 int MODE=atoi(av[8]);int seed=atoi(av[1]);long NR=atol(av[2]);int B=atoi(av[3]),D=atoi(av[4]),XB=atoi(av[5]),XD=atoi(av[6]);size_t CAP=atol(av[7]);
 mt19937 g(seed);long regs=0,big=0,traps=0,maxst=0,maxpts=0;map<int,long> depth;
 while(regs+big<NR){ int ns=2+g()%3;
  vector<V> e(ns);for(V&v:e){v[0]=int(g()%(2*D+1))-D;for(int i=1;i<4;i++)v[i]=int(g()%(2*B+1))-B;}
  UB=0;if(!good(e))continue;W=sumset(e,(1<<ns)-1);State s0{V{},e};UB=0;Reg r;r.W0=true;addz(r,s0);vector<int> cl;
  for(int c=1;c<16;c++){m=W+V{c&1,c>>1&1,c>>2&1,c>>3&1};if(r.misses(m))cl.push_back(c);}
  if(cl.empty())continue;
  int c=0;UB=0;set<int> cs(cl.begin(),cl.end());vector<int> sub{0};
  for(int q=0;q<MODE;q++){vector<int> w;for(int x:cl){bool a=find(sub.begin(),sub.end(),x)==sub.end();for(int y:sub)if(!cs.count(x^y))a=false;if(a)w.push_back(x);}if(w.empty()){c=-1;break;}int x=w[g()%w.size()];auto t=sub;for(int y:t)sub.push_back(x^y);}
  if(!MODE){c=cl[g()%cl.size()];ms={W+V{c&1,c>>1&1,c>>2&1,c>>3&1}};}else{if(c<0)continue;ms.clear();for(int x:sub)if(x){UB|=1<<x;ms.push_back(W+V{x&1,x>>1&1,x>>2&1,x>>3&1});}c=UB;
  if(!(bar(e)&UB)){UB=0;continue;}}
  vector<V> box;for(int d=-XD;d<=XD;d++)for(int x=-XB;x<=XB;x++)for(int y=-XB;y<=XB;y++)for(int z=-XB;z<=XB;z++)box.push_back({d,x,y,z});
  // grow: prefer close points at random
  vector<pair<double,V>> o;for(V p:box){double q=0;for(int i=0;i<4;i++)q+=abs(p[i]-W[i]/2.0);o.push_back({q*(0.3+(g()%1000)/1000.0),p});}sort(o.begin(),o.end());
  for(auto&q:o){V p=q.second;if(r.has(p))continue;Reg t=r;t.add(p);{bool a=true;for(V q:ms)if(!t.misses(q)){a=false;break;}if(a)r=t;}}
  regs++; vector<V> P;set<V> in;for(V p:box)if(r.has(p)){P.push_back(p);in.insert(p);}maxpts=max(maxpts,(long)P.size());
  // all states in P
  vector<State> st;bool over=false;
  for(V X:P){V t=W-3*X;if(!in.count(X+t))continue;if(third(t))continue;
   // parts q with X+q, X+t-q in P
   vector<V> c;for(V p:P){V q=p-X;if(q==V{}||q==t)continue;if(in.count(X+t-q))c.push_back(q);}sort(c.begin(),c.end());
   auto push=[&](vector<V> v){for(int J=1;J<1<<v.size();J++)if(!in.count(X+sumset(v,J)))return;if(good(v)){sort(v.begin(),v.end());st.push_back({X,v});}};
   push({t});for(size_t i=0;i<c.size()&&!over;i++){V q=t-c[i];if(!(q<c[i]))push({c[i],q});
    for(size_t j=i+1;j<c.size()&&!over;j++){if(!in.count(X+c[i]+c[j]))continue;V u=q-c[j];if(c[j]<u)push({c[i],c[j],u});
     for(size_t k=j+1;k<c.size();k++){V w=u-c[k];if(!(c[k]<w))continue;if(!in.count(X+w)||!in.count(X+c[i]+c[k])||!in.count(X+c[j]+c[k]))continue;push({c[i],c[j],c[k],w});}
     if(st.size()>CAP)over=true;}}
   if(over)break;}
  if(over){big++;continue;}
  assert(!st.empty());maxst=max(maxst,(long)st.size());int it=0;bool first=true;
  while(!st.empty()){it++;unordered_set<Key,H> ks;for(auto&s:st)for(int J=0;J+1<1<<s.e.size();J++){vector<V> q;for(size_t i=0;i<s.e.size();i++)if(J>>i&1)q.push_back(s.e[i]);ks.insert({s.X,q});}
   vector<State> nx;for(auto&s:st){bool ok=true;
     auto chk=[&](int J,V v){vector<V> q;for(size_t i=0;i<s.e.size();i++)if(!(J>>i&1))q.push_back(s.e[i]);return ks.count({s.X+v,q})>0;};
     if(first){for(int J=1;J<1<<s.e.size()&&ok;J++){V E=sumset(s.e,J);if(!cls(E)){V h;for(int i=0;i<4;i++)h[i]=E[i]/2;ok=chk(J,h);}}}
     else {for(auto&mv:moves(s))if(!chk(mv.J,mv.v)){ok=false;break;}}
     if(ok)nx.push_back(s);}
   bool same=nx.size()==st.size();st.swap(nx);if(same){if(first){first=false;mc.clear();}else break;}}
  mc.clear();depth[it]++;
  if(!st.empty()){traps++;if(traps<=1){printf("TRAP seed %d W %d %d %d %d class %d pts %zu states %zu\n",seed,W[0],W[1],W[2],W[3],c,P.size(),st.size());
    for(size_t i=0;i<st.size()&&i<3;i++){auto&q=st[i];printf("  X %d %d %d %d e",q.X[0],q.X[1],q.X[2],q.X[3]);for(V v:q.e)printf(" (%d;%d,%d,%d)",v[0],v[1],v[2],v[3]);puts("");}fflush(stdout);}}}
 printf("seed %d regions %ld skipped %ld maxpts %ld maxstates %ld traps %ld rounds",seed,regs,big,maxpts,maxst,traps);for(auto&k:depth)printf(" %d:%ld",k.first,k.second);puts("");}
