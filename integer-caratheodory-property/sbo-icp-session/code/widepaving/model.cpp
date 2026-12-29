// EXACT, abstract exchange model for two paving nodes (Lemma 46), no use of the minimal pair in the proof.
// Unknown: which r-sets are forbidden on each node. Known: v and u are allowed; if an (r+1)-set contains two forbidden
// r-sets, all its r-sets are forbidden. Question: can every relaxed base with f_K <= a-1 and f_L <= b-1 be forbidden
// on A or on B, although f_K(v) = a-1+D, f_L(v) <= b-slack-D, f_K(u) <= a-1 and f_L(u) >= b ?   (slack 2 in the lemma)
// Arguments: pureA pureB halves slack
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
#include <algorithm>
using namespace std; typedef unsigned U; static int pc(U x){return __builtin_popcount(x);}
struct Sat{ int n; vector<vector<int>> cl,occ; vector<signed char> val; vector<int> trail; long nodes=0; size_t first=0; // clauses before 'first' are rules, satisfied by allowing the rest
 // literal 2v+1 = "v forbidden", 2v = "v allowed"
 void add(vector<int> c){cl.push_back(c);}
 bool set(int l){int v=l>>1,s=(l&1)?1:-1; if(val[v])return val[v]==s; val[v]=s; trail.push_back(v); return true;}
 bool prop(size_t q){ for(;q<trail.size();q++){int v=trail[q]; int f=2*v+(val[v]<0); for(int c:occ[f]){int un=-1,cnt=0;bool sat=false;for(int l:cl[c]){int x=val[l>>1];if(!x){cnt++;un=l;}else if((x>0)==(l&1)){sat=true;break;}} if(sat)continue; if(!cnt)return false; if(cnt==1&&!set(un))return false;}} return true;}
 bool solve(){ occ.assign(2*n,{}); val.assign(n,0); trail.clear(); for(size_t i=0;i<cl.size();i++)for(int l:cl[i])occ[l].push_back(i);
  for(auto&c:cl)if(c.size()==1&&!set(c[0]))return false; if(!prop(0))return false; return go();}
 bool go(){ nodes++; const vector<int>*b=nullptr; size_t best=99; for(size_t q=first;q<cl.size();q++){auto&c=cl[q];size_t f=0;bool sat=false;for(int l:c){int x=val[l>>1];if(!x)f++;else if((x>0)==(l&1)){sat=true;break;}} if(!sat&&f<best){best=f;b=&c;}} if(!b)return true;
  for(int l:*b)if(!val[l>>1]){ size_t t=trail.size(); if(set(l)&&prop(t)&&go())return true; while(trail.size()>t){val[trail.back()]=0;trail.pop_back();} if(!set(l^1)||!prop(trail.size()-1)){while(trail.size()>t){val[trail.back()]=0;trail.pop_back();}return false;} bool r=go(); while(trail.size()>t){val[trail.back()]=0;trail.pop_back();} return r;} return false; }
};
struct St{int P,Q,I,J,a,b;};
int main(int c,char**v){ int PA=atoi(v[1]),PB=atoi(v[2]),KM=atoi(v[3]),slack=atoi(v[4]); long tot=0,cov=0,nodes=0; long byk[8]={0};
 for(int opp=0;opp<2;opp++)for(int k=0;k<=KM;k++)for(int na=0;na<=PA;na++)for(int nb=0;nb<=PB;nb++){
  // points on a node: pure t: old 2t, new 2t+1; then k removed-or-added points per kind of half
  auto trace=[&](int S,int m,int rem,int add){U w=0;for(int t=0;t<m;t++)w|=1u<<(2*t+(S>>t&1));for(int t=0;t<k;t++){if(!(rem>>t&1))w|=1u<<(2*m+t);if(add>>t&1)w|=1u<<(2*m+k+t);}return w;};
  map<U,int> TA,TB; vector<St> st; for(int I=0;I<1<<k;I++)for(int J=0;J<1<<k;J++)if(pc(I)==pc(J))for(int P=0;P<1<<na;P++)for(int Q=0;Q<1<<nb;Q++){
    U a=trace(P,na,I,J),b=opp?trace(Q,nb,I,J):trace(Q,nb,J,I); int x=TA.emplace(a,TA.size()).first->second,y=TB.emplace(b,TB.size()).first->second; st.push_back({P,Q,I,J,x,y});}
  auto fill=[&](map<U,int>&T,int pts){for(U w=0;w<1u<<pts;w++)if(pc(w)==pts/2)T.emplace(w,T.size());}; fill(TA,2*na+2*k); fill(TB,2*nb+2*k);
  int nA=TA.size(),n=nA+TB.size(); vector<vector<int>> base;
  // every r-set of points on a node is a variable; the rule for all (r+1)-sets characterises paving matroids
  auto rules=[&](map<U,int>&T,int off,int pts){ int r=pts/2; vector<vector<int>> out; for(U X=0;X<1u<<pts;X++)if(pc(X)==r+1){vector<int> m;for(int p=0;p<pts;p++)if(X>>p&1)m.push_back(T.at(X^1u<<p)+off);
    for(size_t i=0;i<m.size();i++)for(size_t j=i+1;j<m.size();j++)for(size_t l=0;l<m.size();l++)if(l!=i&&l!=j)base.push_back({2*m[i],2*m[j],2*m[l]+1});}};
  rules(TA,0,2*na+2*k); rules(TB,nA,2*nb+2*k);
  St s0=st[0],s1; for(auto&s:st)if(s.P==(1<<na)-1&&s.Q==(1<<nb)-1&&s.I==(1<<k)-1&&s.J==(1<<k)-1)s1=s;
  for(int x:{2*s0.a,2*(s0.b+nA),2*s1.a,2*(s1.b+nA)})base.push_back({x});
  // costs: pure -1,0,1; halves (two bits: node A, node B). Removing contributes 0/1, adding 0/-1. Multisets only.
  vector<vector<int>> cA,cB,cI,cJ; auto ms=[&](int m,int v0,int v1){vector<vector<int>>o; vector<int> cur; auto rec=[&](auto&&f,int lo)->void{if((int)cur.size()==m){o.push_back(cur);return;}for(int x=lo;x<=v1;x++){cur.push_back(x);f(f,x);cur.pop_back();}}; rec(rec,v0); return o;};
  cA=ms(na,-1,1);cB=ms(nb,-1,1);cI=ms(k,0,3);cJ=ms(k,0,3);
  for(auto&x:cA)for(auto&y:cB)for(auto&i:cI)for(auto&j:cJ){
   auto cost=[&](const St&s,int&h,int&l){h=l=0;for(int t=0;t<na;t++)if(s.P>>t&1)h+=x[t];for(int t=0;t<nb;t++)if(s.Q>>t&1)l+=y[t];
     for(int t=0;t<k;t++){if(s.I>>t&1){h+=i[t]&1;l+=opp?(i[t]>>1):-(i[t]>>1);}if(s.J>>t&1){h-=j[t]&1;l+=opp?-(j[t]>>1):(j[t]>>1);}}};
   int H,L;cost(s1,H,L);
   for(int D=1;D<=-H;D++)if(L>=D+slack){ tot++; Sat S; S.n=n; S.cl=base; S.first=base.size(); bool triv=false;
     for(auto&s:st){int h,l;cost(s,h,l);if(h<=-D&&l<=D+slack-1)S.add({2*s.a+1,2*(s.b+nA)+1});}
     if(S.solve()){cov++;byk[k]++;} nodes+=S.nodes; (void)triv; }}
 }
 printf("pureA<=%d pureB<=%d halves<=%d slack %d: patterns %ld, coverable %ld, search nodes %ld",PA,PB,KM,slack,tot,cov,nodes); if(cov){printf(" (by halves");for(int k=0;k<=KM;k++)printf(" %ld",byk[k]);printf(")");} puts("");
}
