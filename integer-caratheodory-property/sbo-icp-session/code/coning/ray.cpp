// Ray condition: for every base v, B(M) is covered by cells G inside M from the class and by
// the cones conv(v, facet of G) with v at height one over a facet x(S)<=r_G(S) of a cell.
// ray START STEP EFFORT PRINT [KINDS] [APEX] < types     (compile with -DNN=.. -DRR=..)
// A cell is given by a kind, a side (0: inside M, 1: dual of a cell inside M*), the number
// k of contracted extra labels and one label set per target. Its bases are the sets B such
// that B+Z is matched onto a base of the node. Kinds: 0 free, 1 P7, 2 dual of P7, 3 S8,
// 4 and 5 rank-three matroids on eight points with seven and eight lines, 6 to 10 rank-four
// matroids on eight points; each is followed by free targets. All infeasibility decisions
// use the exact dictionary of JA.
#define main unused_ja
#include "../adaptive/cover.cpp"
#undef main
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <unordered_set>
#include <bitset>
#ifndef NN
#define NN 9
#define RR 4
#endif
#ifndef KMAX
#define KMAX 2
#endif
const int FULL=(1<<NN)-1, W=(FULL+1)<<KMAX;
using Fam=bitset<FULL+1>;
struct Big{
 uint64_t a[W/64]{};
 void set(int i){a[i>>6]|=uint64_t(1)<<(i&63);}
 void operator|=(const Big&b){for(int i=0;i<W/64;i++)a[i]|=b.a[i];}
};
Big without[NN+KMAX];
Big adjoin(const Big&D,int x){
 Big E;int s=1<<x;
 if(s<64) for(int i=0;i<W/64;i++) E.a[i]=(D.a[i]&without[x].a[i])<<s;
 else for(int i=s/64;i<W/64;i++) E.a[i]=D.a[i-s/64]&without[x].a[i-s/64];
 return E;
}
template<class F> bool each(const Big&D,F f){
 for(int i=0;i<W/64;i++) for(uint64_t w=D.a[i];w;w&=w-1) if(!f(64*i+__builtin_ctzll(w))) return false;
 return true;
}
// kinds 4, 5 and 7 (X7, X8, Y8 of the report) are not in the proven list and are never used
const int proven[7]={1,2,3,6,8,9,10};
mt19937_64 rng;Vec four;
struct Node{int t,rank;vector<int> bases;};
Node node(int kind,int extra){
 Node K;
 if(kind==0){K.t=K.rank=extra;K.bases={(1<<extra)-1};return K;}
 vector<int> b;int t=7,r=3;
 auto m=[](const char*s){int x=0;for(;*s;s++)x|=1<<(*s-'0');return x;};
 auto miss=[&](vector<int> non){for(int x=0;x<(1<<t);x++)if(bits(x)==r&&!count(non.begin(),non.end(),x))b.push_back(x);};
 if(kind<=2){miss({m("014"),m("025"),m("135"),m("126"),m("346")});if(kind==2){for(int&x:b)x^=127;r=4;}}
 else if(kind==4||kind==5){t=8;miss(kind==4?vector<int>{m("015"),m("026"),m("136"),m("456"),m("127"),m("047"),m("357")}
  :vector<int>{m("014"),m("025"),m("135"),m("126"),m("346"),m("037"),m("247"),m("567")});}
 else{t=8;r=4;const vector<vector<const char*>> non={
  {"0125","0136","0246","2356","1247","0347","1357","4567"},
  {"0126","0346","1356","0137","1247","2357","0567"},
  {"0126","0346","1356","0237","1347","1257","2467","0567"},
  {"0126","0346","1356","0237","1457","2467","0567"},
  {"0125","0136","0236","1246","0346","0356","0147","1357","2457","0367"},
  {"0125","0136","0246","3456","0237","1247","3457","3467","3567","4567"}};
  vector<int> v;for(auto q:non.at(kind==3?0:kind-5))v.push_back(m(q));miss(v);}
 K.t=t+extra;K.rank=r+extra;for(int x:b)K.bases.push_back(x|((1<<extra)-1)<<t);
 return K;
}
void ranks(const Fam&B,int*r){fill(r,r+FULL+1,0);for(int b:four)if(B[b])for(int a=0;a<=FULL;a++)r[a]=max(r[a],bits(a&b));}
bool connected(const int*r,int S,int C=0){
 int low=S&-S;
 for(int x=(S-1)&S;x;x=(x-1)&S)if((x&low)&&r[x|C]-r[C]+r[(S^x)|C]==r[S|C])return false;
 return true;
}
Form form(int S,int r){Form a{};for(int j=0;j<NN;j++)a[j]=r-RR*(S>>j&1);return a;}
struct Cell{bool wall;int kind,dual,k;vector<int> A;Fam bases;int r[FULL+1];vector<pair<int,int>> cut;vector<Form> f;};
struct Cone{int cell,S,k;vector<Form> f;};
struct Matroid{
 Fam B[2];int r[FULL+1];vector<Form> top;vector<pair<int,int>> tops;vector<Cell> pool;vector<char> mark;unordered_set<string> seen;
 vector<Cone> cones;int apex=0;long nodes=0,made=0;int used=0;I last[NN];int effort=0;int kinds=1;
 Matroid(const string&s){
  assert(s.size()==four.size());
  for(int j=0;j<(int)four.size();j++)if(s[j]=='1'){B[0][four[j]]=1;B[1][FULL^four[j]]=1;}
  ranks(B[0],r);
  for(int e=1;e<=FULL;e*=2){top.push_back(form(e,1));tops.emplace_back(e,1);top.push_back(form(FULL^e,RR));tops.emplace_back(FULL^e,RR);}
  for(int a=1;a<FULL;a++){bool ok=true;for(int b=1;b<=FULL;b*=2)if(r[a^b]!=r[a]+!(a&b))ok=false;if(ok){top.push_back(form(a,r[a]));tops.emplace_back(a,r[a]);}}
 }
 // x=lam*v+y, lam=RR*x(S)-k*sum(x) (scaled by RR), y in the cone over B(G)
 void addCones(int i){
  if(!apex)return;
  auto&c=pool[i];
  for(auto[S,k]:c.cut)if(bits(apex&S)==k+1){
   Cone K;K.cell=i;K.S=S;K.k=k;Form lam=neg(form(S,k));K.f.push_back(lam);
   auto put=[&](int X,int q){
    int g=q-bits(apex&X);Form a=form(X,q);for(int j=0;j<NN;j++)a[j]-=g*lam[j];
    if(X!=S)K.f.push_back(a);};
   for(auto[X,q]:c.cut)put(X,q);
   for(auto[X,q]:tops)put(X,q);
   cones.push_back(K);
  }
 }
 void setApex(int v){apex=v;cones.clear();
  // facets of B(M) at height one; both minors must be in the class
  for(auto[S,k]:tops)if(k-bits(v&S)==1){
   Cone K;K.cell=-1;K.S=S;K.k=k;Form lam=form(S,k);K.f.push_back(lam);
   for(auto[X,q]:tops)if(X!=S){int g=q-bits(v&X);Form a=form(X,q);for(int j=0;j<NN;j++)a[j]-=g*lam[j];K.f.push_back(a);}
   cones.push_back(K);
  }
  for(size_t i=0;i<pool.size();i++)addCones(i);}
 bool accept(int kind,int d,int k,const vector<int>&A,const Big&D){
  int zs=((1<<k)-1)<<NN;Cell c;c.kind=kind;c.dual=d;c.k=k;c.A=A;
  each(D,[&](int q){if((q&zs)==zs)c.bases[d?FULL^(q&FULL):(q&FULL)]=1;return true;});
  assert(c.bases.any()&&(c.bases&~B[0]).none());
  if(!seen.insert(c.bases.to_string()).second)return false;
  ranks(c.bases,c.r);c.wall=false;
  if(!connected(c.r,FULL)){ // keep it as a wall if it has exactly two components
   for(int S=FULL-1;S>0;S--)if((S&1)&&c.r[S]+c.r[FULL^S]==RR&&connected(c.r,S)&&connected(c.r,FULL^S))c.wall=true;
   if(!c.wall)return false;
  }
  for(int S=1;S<FULL;S++)if(c.r[S]<r[S]){
   bool flat=true;for(int e=1;e<=FULL;e*=2)if(c.r[S^e]!=c.r[S]+!(S&e))flat=false;
   if(flat&&connected(c.r,S)&&connected(c.r,FULL^S,S)){c.cut.emplace_back(S,c.r[S]);c.f.push_back(form(S,c.r[S]));}
  }
  pool.push_back(c);mark.push_back(0);addCones(pool.size()-1);return true;
 }
 // Transversals of the sets of one node base, without target i (i<0: all).
 static Big trans(const vector<int>&A,int base,int i){
  Big D;D.set(0);
  for(int t=0;t<(int)A.size();t++)if((base>>t&1)&&t!=i){Big E;for(int s=A[t];s;s&=s-1)E|=adjoin(D,__builtin_ctz(s));D=E;}
  return D;
 }
 bool growNode(int kind,int d,int k){
  int R=(d?NN-RR:RR)+k, own=kind==1||kind==4||kind==5?3:4, extra=R-own;
  if(extra<k)return false;
  Node K=node(kind,extra);int t0=K.t-extra;
  if(t0>NN||K.t>NN+k)return false;
  int zs=((1<<k)-1)<<NN;vector<int> lab(K.t,-1);
  // contracted labels start on free targets
  for(int z=0;z<k;z++)lab[t0+z]=NN+z;
  vector<int> order;for(int t=t0+k;t<K.t;t++)order.push_back(t);
  vector<int> h(t0);for(int t=0;t<t0;t++)h[t]=t;shuffle(h.begin(),h.end(),rng);for(int t:h)order.push_back(t);
  int budget=3000;
  auto rec=[&](auto&&self,size_t q,int used)->bool{
   if(q==order.size())return true;
   if(--budget<0)return false;
   int o[NN];for(int x=0;x<NN;x++)o[x]=x;shuffle(o,o+NN,rng);
   int done=0;for(size_t j=0;j<=q;j++)done|=1<<order[j];for(int z=0;z<k;z++)done|=1<<(t0+z);
   for(int x:o)if(!(used>>x&1)){
    lab[order[q]]=x;bool ok=true;
    for(int b:K.bases)if((b>>order[q]&1)&&!(b&~done)){int m=0;for(int t=0;t<K.t;t++)if(b>>t&1&&lab[t]<NN)m|=1<<lab[t];if(!B[d][m]){ok=false;break;}}
    if(ok&&self(self,q+1,used|1<<x))return true;
   }
   lab[order[q]]=-1;return false;
  };
  made++;
  if(!rec(rec,0,0))return false;
  vector<int> A(K.t);for(int t=0;t<K.t;t++)A[t]=1<<lab[t];
  vector<pair<int,int>> todo;for(int x=0;x<NN+k;x++)for(int t=0;t<K.t;t++)if(!(A[t]>>x&1))todo.emplace_back(x,t);
  shuffle(todo.begin(),todo.end(),rng);
  // labels outside the initial placement first, so that every label gets used
  int used=0;for(int a:A)used|=a;
  stable_sort(todo.begin(),todo.end(),[&](auto&a,auto&b){return (used>>a.first&1)<(used>>b.first&1);});
  for(auto[x,t]:todo){
   bool ok=true;
   for(int b:K.bases)if(b>>t&1){ok=each(adjoin(trans(A,b,t),x),[&](int q){return (q&zs)!=zs||B[d][q&FULL];});if(!ok)break;}
   if(ok)A[t]|=1<<x;
  }
  Big D;for(int b:K.bases)D|=trans(A,b,-1);
  return accept(kind,d,k,A,D);
 }
 bool growFree(int k,int d,const Row*p){
  int R=(d?NN-RR:RR)+k,zs=((1<<k)-1)<<NN,all=(1<<R)-1;vector<int> A;
  Vec b;for(int x=0;x<=FULL;x++)if(B[d][x])b.push_back(x);
  int s=b[rng()%b.size()];
  if(p)for(int t=0;t<6;t++){int u=b[rng()%b.size()];I x=0,y=0;for(int j=0;j<NN;j++){if(s>>j&1)x+=(*p)[j];if(u>>j&1)y+=(*p)[j];}if(d?y<x:y>x)s=u;}
  for(;s;s&=s-1)A.push_back(s&-s);for(int z=0;z<k;z++)A.push_back((FULL+1)<<z);
  auto allowed=[&](int x,int i){return each(adjoin(trans(A,all,i),x),[&](int q){return (q&zs)!=zs||B[d][q&FULL];});};
  made++;
  if(p){ // route the target into the sets, adding incidences only when stuck
   I cap=0;for(int j=0;j<NN;j++)cap+=(*p)[j];
   vector<I> sup(NN+k,cap),room(R,cap);for(int j=0;j<NN;j++)sup[j]=d?cap-RR*(*p)[j]:RR*(*p)[j];
   vector<vector<I>> fl(NN+k,vector<I>(R,0));
   for(;;){
    vector<int> fx(NN+k,-2),fi(R,-2),q;for(int x=0;x<NN+k;x++)if(sup[x]>0)fx[x]=-1,q.push_back(x);
    int end=-1;
    for(size_t h=0;h<q.size()&&end<0;h++){int v=q[h];
     if(v<100){for(int i=0;i<R;i++)if(fi[i]==-2&&(A[i]>>v&1)){fi[i]=v;q.push_back(100+i);if(room[i]>0){end=i;break;}}}
     else for(int x=0;x<NN+k;x++)if(fx[x]==-2&&fl[x][v-100]>0)fx[x]=v-100,q.push_back(x);}
    if(end>=0){I amt=room[end];int i=end,x;
     for(;;){x=fi[i];if(fx[x]==-1){amt=min(amt,sup[x]);break;}amt=min(amt,fl[x][fx[x]]);i=fx[x];}
     i=end;room[end]-=amt;
     for(;;){x=fi[i];fl[x][i]+=amt;if(fx[x]==-1){sup[x]-=amt;break;}fl[x][fx[x]]-=amt;i=fx[x];}
     continue;}
    bool left=false;for(I u:sup)left|=u>0;if(!left)break;
    vector<pair<int,int>> c;for(int x=0;x<NN+k;x++)if(fx[x]!=-2)for(int i=0;i<R;i++)if(fi[i]==-2)c.emplace_back(x,i);
    shuffle(c.begin(),c.end(),rng);bool ok=false;
    for(auto[x,i]:c)if(allowed(x,i)){A[i]|=1<<x;ok=true;break;}
    if(!ok)return false;
   }
  }
  vector<pair<int,int>> todo;for(int x=0;x<NN+k;x++)for(int i=0;i<R;i++)if(!(A[i]>>x&1))todo.emplace_back(x,i);
  shuffle(todo.begin(),todo.end(),rng);
  for(auto[x,i]:todo)if(allowed(x,i))A[i]|=1<<x;
  return accept(0,d,k,A,trans(A,all,-1));
 }
 int choose(const Row&p,size_t from=0){
  int best=-1;
  for(size_t i=from;i<pool.size();i++){
   if(pool[i].wall)continue;
   if(best>=0){auto key=[&](int c){return (pool[c].kind?1000:0)+2*(int)pool[c].f.size()-mark[c];};if(key(i)>=key(best))continue;}
   bool in=true;for(auto&f:pool[i].f)if(value(f,p)<0){in=false;break;}
   if(in)best=i;
  }
  return best;
 }
 int chooseCone(const Row&p,size_t from=0){
  for(size_t i=from;i<cones.size();i++){
   bool in=true;for(auto&f:cones[i].f)if(value(f,p)<0){in=false;break;}
   if(in)return i;
  }
  return -1;
 }
 // points where the ray from the apex through p crosses x(S)=k at height one
 vector<Row> crossings(const Row&p){
  vector<Row> out;I sum=0;for(int j=0;j<NN;j++)sum+=p[j];
  for(int S=1;S<FULL;S++)for(int d=-1;d<=1;d+=2){
   int k=bits(apex&S)+d;if(k<0||k>min(r[S],RR))continue;
   I xs=0;for(int j=0;j<NN;j++)if(S>>j&1)xs+=p[j];
   I lam=(RR*xs-k*sum)*(d<0?1:-1);if(lam<0)continue;
   Row y{};bool ok=true;I g=0;
   for(int j=0;j<NN;j++){y[j]=RR*p[j]-(apex>>j&1?lam:0);if(y[j]<0)ok=false;g=std::gcd(g,y[j]);}
   if(!ok||!g)continue;
   for(int j=0;j<NN;j++)y[j]/=g;
   for(auto&f:top)if(value(f,y)<0){ok=false;break;}
   I t=0;for(int j=0;j<NN;j++)t+=y[j];
   if(ok&&t%RR==0)out.push_back(y);else if(ok){for(int j=0;j<NN;j++)y[j]*=RR;out.push_back(y);}
  }
  shuffle(out.begin(),out.end(),rng);return out;
 }
 bool cover(Dictionary D,int depth){
  assert(depth<2000);
  if(!D.feasible())return true;
  if(++nodes>200000){fill(last,last+NN,-1);return false;}
  Row p=D.point();int c=choose(p),k=c<0?chooseCone(p):-1;
  int gl=kinds==1?effort:effort/2;vector<Row> cr;if(c<0&&k<0)cr=crossings(p);
  for(int t=0;c<0&&k<0&&t<effort;t++){
   size_t old=pool.size(),oc=cones.size();bool g;
   Row q=t%4==0||cr.empty()?p:cr[rng()%cr.size()];
   if(kinds==1||t<gl)g=growFree(t%(KMAX+1),t/(KMAX+1)%2,&q);
   else g=growNode(proven[t%min<int>(kinds-1,7)],t/3%2,t/6%2);
   if(g){c=choose(p,old);if(c<0)k=chooseCone(p,oc);}
  }
  if(c<0&&k<0){copy(p.begin(),p.begin()+NN,last);return false;}
  int u=c>=0?c:cones[k].cell;if(u>=0&&!mark[u])mark[u]=1,used++;
  vector<Form> f=c>=0?pool[c].f:cones[k].f;
  for(auto&g:f){Dictionary E=D;E.add(neg(g),1);if(!cover(E,depth+1))return false;D.add(g);}
  return true;
 }
};
int main(int argc,char**argv){
 assert(argc>=5);variables=NN;
 int start=atoi(argv[1]),step=atoi(argv[2]),effort=atoi(argv[3]),print=atoi(argv[4]),kinds=argc>5?atoi(argv[5]):11;
 for(int x=0;x<=FULL;x++)if(bits(x)==RR)four.push_back(x);
 for(int x=0;x<NN+KMAX;x++)for(int s=0;s<W;s++)if(!(s>>x&1))without[x].set(s);
 string line;
 for(int i=0;cin>>line;i++)if(i%step==start){
  rng.seed(i+1);Matroid M(line);M.effort=effort;M.kinds=kinds;
  if(!connected(M.r,FULL)){cout<<i<<" DISCONNECTED"<<endl;continue;}
  for(int t=0;t<200;t++)M.growFree(t%(KMAX+1),t/(KMAX+1)%2,nullptr);
  bool ok=true;int done=0,only=argc>6?atoi(argv[6]):0;
  for(int v:four)if(ok&&M.B[0][v]&&(!only||v==only)){
   M.setApex(v);M.nodes=0;
   Dictionary D;for(auto&f:M.top)D.add(f,1);
   ok=M.cover(D,0);done++;
   if(!ok)cout<<"apex "<<v<<' ';
  }
  cout<<"apices "<<done<<" cones "<<M.cones.size()<<' ';int nk=0;for(size_t c=0;c<M.pool.size();c++)nk+=M.mark[c]&&M.pool[c].kind;
  cout<<i<<' '<<M.B[0].count()<<' '<<(ok?(nk?"NODES":"GC"):M.last[0]<0?"LIMIT":"STUCK")<<" cells "<<M.used<<" nodecells "<<nk<<" pool "<<M.pool.size()<<" nodes "<<M.nodes<<" made "<<M.made;
  if(!ok&&M.last[0]>=0){cout<<" at";for(I x:M.last)cout<<' '<<x;}cout<<endl;
  if(print)for(size_t c=0;c<M.pool.size();c++)if(M.mark[c]){auto&C=M.pool[c];cout<<"  "<<C.kind<<' '<<C.dual<<' '<<C.k;for(int a:C.A)cout<<' '<<a;cout<<'\n';}
 }
}
