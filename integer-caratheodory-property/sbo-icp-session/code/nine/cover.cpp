// Use the integer feasibility oracle and forms from the JA verifier.
#define main unused_ja
#include "../adaptive/cover.cpp"
#undef main
#include <string>
#include <iostream>
#include <numeric>
#include <set>
using Mask=unsigned __int128;
Mask bit(int i){return Mask(1)<<i;}
int first(Mask x){
 assert(x);
 return uint64_t(x)?__builtin_ctzll(uint64_t(x)):64+__builtin_ctzll(uint64_t(x>>64));
}
int countBits(Mask x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
struct Bound{
 Form a{}; // four times the homogeneous slack in the nine element weights
 Mask zero=0,large=0;
 int d[126]{};
 Bound(int S,int r,const Vec&T){
  for(int j=0;j<9;j++) a[j]=r-4*(S>>j&1);
  for(int i=0;i<126;i++){
   d[i]=r-bits(S&T[i]);
   if(!d[i]) zero|=bit(i);
   if(d[i]>=2) large|=bit(i);
  }
 }
};
struct Side{
 Mask bases=0;
 vector<pair<int,int>> cyclic;
 Side(string s, const Vec&T){
  assert(s.size()==126);
  int r[512]{};
  for(int j=0;j<126;j++) if(s[j]=='1'){
   bases|=bit(j);
   for(int a=0;a<512;a++) r[a]=max(r[a],bits(a&T[j]));
  }
  for(int a=1;a<511;a++){
   bool ok=true;
   for(int b=1;b<512;b*=2) if(r[a^b]!=r[a]+!(a&b)) ok=false;
   if(ok) cyclic.emplace_back(a,r[a]);
  }
 }
};
long domains[2],direct[2],nodes,adaptive;
struct Region{
 Mask V;
 vector<const Bound*> F;
 vector<int> candidates;
 bool descend(Dictionary D,int depth){
  assert(depth<=126);
  if(!D.feasible()) return true;
  nodes++;
  Row p=D.point();
  vector<I> g;
  for(auto f:F) g.push_back(value(f->a,p));
  for(int v:candidates){
   I one=I(1)<<51;
   for(size_t j=0;j<F.size();j++) if(F[j]->d[v]==1) one=min(one,g[j]);
   assert(one<(I(1)<<51));
   bool ok=true;
   for(size_t j=0;j<F.size();j++) if(F[j]->d[v]>=2 && g[j]<one*F[j]->d[v]){ok=false;break;}
   if(!ok) continue;
   for(auto h:F) if(h->d[v]>=2){
    Dictionary K=D;
    for(auto f:F) if(f->d[v]==1)
     K.add(combine(neg(h->a),h->d[v],f->a),1);
    if(!descend(K,depth+1)) return false;
   }
   return true;
  }
  return false;
 }
 bool prove(Mask W,const vector<const Bound*>& H,const Bound* face=nullptr){
  V=W;
  int level=bool(face);
  domains[level]++;
  // All maximal nonempty proper tight sets, one per facet.
  for(auto h:H){
   Mask z=W&h->zero;
   if(z==W||!z) continue;
   bool keep=true;
   for(size_t j=0;j<F.size();){
    Mask t=W&F[j]->zero;
    if(!(z&~t)){keep=false;break;}
    if(!(t&~z)){F[j]=F.back();F.pop_back();}else j++;
   }
   if(keep) F.push_back(h);
  }
  Mask bad=0;
  for(auto f:F) bad|=f->large;
  if(W&~bad){direct[level]++;return true;}
  int score[126]={};
  for(Mask q=W;q;q&=q-1){
   int v=first(q);
   for(auto f:F) score[v]+=f->d[v]>=2;
   candidates.push_back(v);
  }
  sort(candidates.begin(),candidates.end(),[&](int a,int b){return make_pair(score[a],a)<make_pair(score[b],b);});
  Dictionary D;
  if(face){D.add(face->a);D.add(neg(face->a));}
  for(auto f:F) D.add(f->a,1);
  return descend(D,0);
 }
};
int main(int argc,char** argv){
 assert(argc==3||argc==5);
 int shard=argc==5?atoi(argv[3]):0, total=argc==5?atoi(argv[4]):1;
 assert(shard>=0&&shard<total);
 variables=9;
 int i0=atoi(argv[1]),i1=atoi(argv[2]);
 Vec T;
 int idx[512]={};
 for(int x=0;x<512;x++) if(bits(x)==4){idx[x]=T.size();T.push_back(x);}
 string line;
 vector<Side> M;
 while(cin>>line) M.emplace_back(line,T);
 Side &A=M.at(i0),&B=M.at(i1);
 Vec p(9);iota(p.begin(),p.end(),0);
 auto perm=[&](int s){
  int t=0;
  for(;s;s&=s-1) t|=1<<p[__builtin_ctz(s)];
  return t;
 };
 vector<array<int,126>> aut;
 do{
  array<int,126> m;
  Mask a=0;
  for(int j=0;j<126;j++){
   m[j]=idx[perm(T[j])];
   if(A.bases&bit(j)) a|=bit(m[j]);
  }
  if(a==A.bases) aut.push_back(m);
 }while(next_permutation(p.begin(),p.end()));
 map<int,Bound> table;
 auto get=[&](int s,int r){
  return &table.try_emplace(s+512*(r+1),s,r,T).first->second;
 };
 vector<const Bound*> init;
 for(int e=1;e<512;e*=2){
  init.push_back(get(e,1));
  init.push_back(get(511^e,4));
 }
 for(auto [s,r]:A.cyclic) init.push_back(get(s,r));
 set<Mask> seen;
 int tested=0,failed=0;
 map<int,int> hist;
 do{
  Mask y=0;
  if(i1<12){
   for(Mask q=B.bases;q;q&=q-1) y|=bit(idx[perm(T[first(q)])]);
  }else{
   // For the additional types it is cheaper to permute the nonbases.
   y=bit(126)-1;
   for(Mask q=y^B.bases;q;q&=q-1) y^=bit(idx[perm(T[first(q)])]);
  }
  if(i1>=12 && countBits(A.bases&y)>55) continue;
  if(seen.count(y)) continue;
  for(auto &m:aut){
   Mask z=0;
   for(Mask q=y;q;q&=q-1) z|=bit(m[first(q)]);
   seen.insert(z);
  }
  Mask W=A.bases&y;
  tested++;
  if((tested-1)%total!=shard) continue;
  hist[countBits(W)]++;
  vector<const Bound*> H=init;
  for(auto [s,r]:B.cyclic) H.push_back(get(perm(s),r));
  // Uniform interior point proves dimension eight.
  for(auto h:H){
   int sum=accumulate(h->a.begin(),h->a.begin()+9,0);
   assert(sum>0);
   for(Mask q=W;q;q&=q-1) assert(h->d[first(q)]>=0);
  }
  Region top;
  bool ok=top.prove(W,H);
  for(auto h:top.F){
   Mask U=W&h->zero;
   // A ridge needs at least seven tight vertices.
   Mask easy=U;
   for(auto g:top.F) if(countBits(U&g->zero)>=7) easy&=~g->large;
   if(easy){domains[1]++;direct[1]++;continue;}
   if(!Region().prove(U,top.F,h)) ok=false;
  }
  if(!ok){
   // Verify the whole pair using JA down to seven varying bits.
   adaptive++;
   n=9; rankQ=4; all=511; firstSize=8;lastSize=9;part=0;parts=1;
   bounds=A.cyclic;
   for(auto [s,r]:B.cyclic) bounds.emplace_back(perm(s),r);
   Vec V;
   for(Mask q=W;q;q&=q-1) V.push_back(T[first(q)]);
   auto before=stats[8].fail+stats[9].fail;
   visit(all,0,0,V);
   ok=(stats[8].fail+stats[9].fail==before);
   variables=9;
  }
  if(!ok){
   failed++;
   cout<<"unresolved "<<i0<<' '<<i1<<' ';
   for(int x:p) cout<<x;
   cout<<endl;
  }
 }while(next_permutation(p.begin(),p.end()));
 cout<<i0<<" x "<<i1<<" aut "<<aut.size()<<" images "<<seen.size()<<" orbits "<<tested<<" shard "<<shard<<"/"<<total<<" adaptive "<<adaptive<<" failed "<<failed<<" direct "<<direct[0]<<"/"<<domains[0]<<" facets "<<direct[1]<<"/"<<domains[1]<<" nodes "<<nodes<<endl;
 for(auto [size,num]:hist) cout<<size<<"="<<num<<" ";
 cout<<endl;
 return failed?1:0;
}
