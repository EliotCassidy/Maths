// Gammoid covers of base polytopes of matroids of rank RR on NN points (default 9, 4).
// For each input matroid M (indicator string of the bases in increasing mask order) find
// gammoids G with B(G) inside B(M) and prove over the reals that they cover B(M).
// A gammoid is given as T/Z or its dual, T a transversal matroid on E+Z with
// rank+|Z| sets. All infeasibility decisions use the exact dictionary of JA.
#define main unused_ja
#include "../adaptive/cover.cpp"
#undef main
#include <bitset>
#include <iostream>
#include <random>
#include <string>
#include <unordered_set>
using Mask=unsigned __int128;
#ifndef NN
#define NN 9
#define RR 4
#endif
const int FULL=(1<<NN)-1;
using Fam=bitset<FULL+1>;
#ifndef KMAX
#define KMAX 2
#endif
const int W=((FULL+1)<<KMAX);
struct Big{
 uint64_t a[W/64]{};
 bool operator[](int i)const{return a[i>>6]>>(i&63)&1;}
 void set(int i){a[i>>6]|=uint64_t(1)<<(i&63);}
 void operator|=(const Big&b){for(int i=0;i<W/64;i++)a[i]|=b.a[i];}
};
Big without[NN+KMAX];
// Adjoin label x to every subset avoiding it.
Big adjoin(const Big&D,int x){
 Big E;int s=1<<x;
 if(s<64) for(int i=0;i<W/64;i++) E.a[i]=(D.a[i]&without[x].a[i])<<s;
 else for(int i=s/64;i<W/64;i++) E.a[i]=D.a[i-s/64]&without[x].a[i-s/64];
 return E;
}
template<class F> bool each(const Big&D,F f){ // stops when f is false
 for(int i=0;i<W/64;i++) for(uint64_t w=D.a[i];w;w&=w-1) if(!f(64*i+__builtin_ctzll(w))) return false;
 return true;
}
mt19937_64 rng;
Vec four;
struct Cell{
 bool dual; int k; vector<int> A; // sets, as masks on E+Z
 Fam bases;
 int r[FULL+1];
 vector<pair<int,int>> cut;      // facets of B(G) that cut B(M)
 vector<Form> f;
};
void ranks(const Fam&B,int*r){
 fill(r,r+FULL+1,0);
 for(int b:four) if(B[b]) for(int a=0;a<=FULL;a++) r[a]=max(r[a],bits(a&b));
}
bool connected(const int*r,int S,int C=0){ // (M/C)|S
 int low=S&-S;
 for(int x=(S-1)&S;x;x=(x-1)&S) if(x&low) if(r[x|C]-r[C]+r[(S^x)|C]-r[C]==r[S|C]-r[C]) return false;
 return true;
}
Form form(int S,int r){Form a{};for(int j=0;j<NN;j++)a[j]=r-RR*(S>>j&1);return a;}
struct Presentation{
 int k,R; vector<int> A;
 // Transversals of all sets but one.
 Big others(int i)const{
  Big D;D.set(0);
  for(int j=0;j<R+k;j++) if(j!=i){
   Big E;
   for(int s=A[j];s;s&=s-1){int x=__builtin_ctz(s);E|=adjoin(D,x);}
   D=E;
  }
  return D;
 }
};
struct Matroid{
 Fam B[2];   // the matroid and its dual
 int r[FULL+1];
 vector<pair<int,int>> flats;
 vector<Cell> pool;
 unordered_set<string> seen;
 vector<Form> top;
 long nodes=0,made=0; int used=0; vector<char> mark;
 I last[NN];
 Matroid(const string&s){
  assert(s.size()==four.size());
  for(int j=0;j<(int)four.size();j++) if(s[j]=='1'){B[0][four[j]]=1;B[1][FULL^four[j]]=1;}
  ranks(B[0],r);
  for(int e=1;e<=FULL;e*=2){top.push_back(form(e,1));top.push_back(form(FULL^e,RR));}
  for(int a=1;a<FULL;a++){
   bool ok=true;
   for(int b=1;b<=FULL;b*=2) if(r[a^b]!=r[a]+!(a&b)) ok=false;
   if(ok){flats.emplace_back(a,r[a]);top.push_back(form(a,r[a]));}
  }
 }
 // Random maximal presentation. p, if given, biases the start.
 bool grow(int k,int d,const Row*p){
  Presentation P;P.k=k;P.R=d?NN-RR:RR;
  Vec b;for(int x=0;x<=FULL;x++) if(B[d][x]) b.push_back(x);
  int s=b[rng()%b.size()];
  if(p) for(int t=0;t<6;t++){
   int u=b[rng()%b.size()];I x=0,y=0;
   for(int j=0;j<NN;j++){if(s>>j&1)x+=(*p)[j];if(u>>j&1)y+=(*p)[j];}
   if(d?y<x:y>x) s=u;
  }
  for(;s;s&=s-1) P.A.push_back(s&-s);
  for(int z=0;z<k;z++) P.A.push_back((FULL+1)<<z);
  int zs=((1<<k)-1)<<NN;
  auto allowed=[&](int x,int i){
   return each(adjoin(P.others(i),x),[&](int q){return (q&zs)!=zs||B[d][q&FULL];});
  };
  if(p){
   // Route the target into the sets. Add only incidences that help.
   int R=P.R+k; I cap=0; for(int j=0;j<NN;j++) cap+=(*p)[j];
   vector<I> sup(NN+k,cap),room(R,cap);
   // everything is scaled by the rank so that the capacity is integral
   for(int j=0;j<NN;j++) sup[j]=d?cap-RR*(*p)[j]:RR*(*p)[j];
   vector<vector<I>> fl(NN+k,vector<I>(R,0));
   for(;;){
    // residual reachability from remaining supply
    vector<int> fx(NN+k,-2),fi(R,-2); vector<int> q;
    for(int x=0;x<NN+k;x++) if(sup[x]>0) fx[x]=-1,q.push_back(x);
    int end=-1;
    for(size_t h=0;h<q.size()&&end<0;h++){
     int v=q[h];
     if(v<100){for(int i=0;i<R;i++) if(fi[i]==-2&&(P.A[i]>>v&1)){fi[i]=v;q.push_back(100+i);if(room[i]>0){end=i;break;}}}
     else for(int x=0;x<NN+k;x++) if(fx[x]==-2&&fl[x][v-100]>0) fx[x]=v-100,q.push_back(x);
    }
    if(end>=0){
     I amt=room[end];int i=end,x;
     for(;;){x=fi[i];if(fx[x]==-1){amt=min(amt,sup[x]);break;}amt=min(amt,fl[x][fx[x]]);i=fx[x];}
     i=end;room[end]-=amt;
     for(;;){x=fi[i];fl[x][i]+=amt;if(fx[x]==-1){sup[x]-=amt;break;}fl[x][fx[x]]-=amt;i=fx[x];}
     continue;
    }
    bool left=false;for(I u:sup) left|=u>0;
    if(!left) break;
    // Any completion must join a reached label to an unreached set.
    vector<pair<int,int>> c;
    for(int x=0;x<NN+k;x++) if(fx[x]!=-2) for(int i=0;i<R;i++) if(fi[i]==-2) c.emplace_back(x,i);
    shuffle(c.begin(),c.end(),rng);
    bool ok=false;
    for(auto [x,i]:c) if(allowed(x,i)){P.A[i]|=1<<x;ok=true;break;}
    if(!ok){made++;return false;}
   }
  }
  vector<pair<int,int>> todo;
  for(int x=0;x<NN+k;x++) for(int i=0;i<P.R+k;i++) if(!(P.A[i]>>x&1)) todo.emplace_back(x,i);
  shuffle(todo.begin(),todo.end(),rng);
  for(auto [x,i]:todo){
   if(allowed(x,i)) P.A[i]|=1<<x;
  }
  made++;
  Cell c;c.dual=d;c.k=k;c.A=P.A;
  Big D;D.set(0);
  for(int a:P.A){Big E;for(int t=a;t;t&=t-1){int x=__builtin_ctz(t);E|=adjoin(D,x);}D=E;}
  each(D,[&](int q){if((q&zs)==zs) c.bases[d?FULL^(q&FULL):(q&FULL)]=1;return true;});
  assert(c.bases.any() && (c.bases&~B[0]).none());
  if(!seen.insert(c.bases.to_string()).second) return false;
  ranks(c.bases,c.r);
  if(!connected(c.r,FULL)) return false;
  for(int S=1;S<FULL;S++) if(c.r[S]<r[S]){
   bool flat=true;
   for(int e=1;e<=FULL;e*=2) if(c.r[S^e]!=c.r[S]+!(S&e)) flat=false;
   if(flat&&connected(c.r,S)&&connected(c.r,FULL^S,S)) c.cut.emplace_back(S,c.r[S]),c.f.push_back(form(S,c.r[S]));
  }
  pool.push_back(c);mark.push_back(0);
  return true;
 }
 int choose(const Row&p,size_t from=0){
  int best=-1;
  for(size_t i=from;i<pool.size();i++){
   if(best>=0 && pool[i].f.size()*2-mark[i]>=pool[best].f.size()*2-mark[best]) continue;
   bool in=true;
   for(auto&f:pool[i].f) if(value(f,p)<0){in=false;break;}
   if(in) best=i;
  }
  return best;
 }
 int effort=20000;
 bool cover(Dictionary D,int depth){
  assert(depth<200);
  if(!D.feasible()) return true;
  if(++nodes>300000){fill(last,last+NN,-1);return false;}
  Row p=D.point();
  int c=choose(p);
  for(int t=0;c<0&&t<effort;t++){
   size_t old=pool.size();
   int k=t%(KMAX+1);
   if(grow(k,t/(KMAX+1)%2,&p)) c=choose(p,old);
  }
  if(c<0){copy(p.begin(),p.begin()+NN,last);return false;}
  if(!mark[c]) mark[c]=1,used++;
  // the pool may be reallocated below
  vector<Form> f=pool[c].f;
  for(auto&g:f){
   Dictionary E=D;
   E.add(neg(g),1);
   if(!cover(E,depth+1)) return false;
   D.add(g);
  }
  return true;
 }
};
int main(int argc,char**argv){
 // gc START STEP EFFORT PRINT < types
 variables=NN;
 int start=atoi(argv[1]),step=atoi(argv[2]),effort=atoi(argv[3]),print=atoi(argv[4]);
 for(int x=0;x<=FULL;x++) if(bits(x)==RR) four.push_back(x);
 for(int x=0;x<NN+KMAX;x++) for(int s=0;s<W;s++) if(!(s>>x&1)) without[x].set(s);
 string line;
 for(int i=0;cin>>line;i++) if(i%step==start){
  rng.seed(i+1);
  Matroid M(line);M.effort=effort;
  // The strict inequalities below describe the interior of a full-dimensional polytope.
  if(!connected(M.r,FULL)){cout<<i<<" DISCONNECTED"<<endl;continue;}
  for(int t=0;t<200;t++) M.grow(t%(KMAX+1),t/(KMAX+1)%2,nullptr);
  if(print==2){ // list many cells that are maximal in the pool, by their cut facets
   for(int t=0;t<effort;t++) M.grow(t%(KMAX+1),t/(KMAX+1)%2,nullptr);
   for(auto&c:M.pool){
    bool best=true;
    for(auto&d:M.pool) if(&c!=&d&&(c.bases&~d.bases).none()) best=false;
    if(!best) continue;
    cout<<"C";for(auto [S,r]:c.cut) cout<<' '<<S<<' '<<r;cout<<'\n';
   }
   continue;
  }
  Dictionary D;
  for(auto&f:M.top) D.add(f,1);
  bool ok=M.cover(D,0);
  cout<<i<<' '<<M.B[0].count()<<' '<<(ok?"GC":M.last[0]<0?"LIMIT":"STUCK")<<" cells "<<M.used<<" pool "<<M.pool.size()<<" nodes "<<M.nodes<<" made "<<M.made;
  if(!ok&&M.last[0]>=0){cout<<" at";for(I x:M.last) cout<<' '<<x;}
  cout<<endl;
  if(ok&&print) for(size_t c=0;c<M.pool.size();c++) if(M.mark[c]){
   cout<<"  "<<(M.pool[c].dual?"D":"T")<<' '<<M.pool[c].k;for(int a:M.pool[c].A) cout<<' '<<a;cout<<'\n';
  }
 }
}
