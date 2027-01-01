// all matroid types of rank K on N elements by single-element extension; prints canonical basis masks with SBO flag
#include "lib.h"
map<pair<int,int>,vector<W>> memo;
const vector<W>&types(int N,int K){auto key=make_pair(N,K);auto it=memo.find(key);if(it!=memo.end())return it->second;vector<W> out;Cat C(N,K);set<W> S;
 if(K==0){out={1};return memo[key]=out;} if(K>N){return memo[key]=out;} if(K==N){out={1};return memo[key]=out;}
 {Cat D(N-1,K-1);for(W m:types(N-1,K-1)){W o=0;for(size_t i=0;i<D.R.size();i++)if(m>>i&1)o|=(W)1<<C.id[D.R[i]|1u<<(N-1)];S.insert(C.canon(o));}}
 {Cat D(N-1,K),I(N-1,K-1);int full=(1<<(N-1))-1;for(W m:types(N-1,K)){vector<int>rk(1<<(N-1),0);for(size_t i=0;i<D.R.size();i++)if(m>>i&1)for(int s=0;s<=full;s++)rk[s]=max(rk[s],__builtin_popcount(s&D.R[i]));
   vector<int>H,L;map<int,int>hi;for(int s=0;s<=full;s++){bool fl=1;for(int e=0;e<N-1;e++)if(!(s>>e&1)&&rk[s|1<<e]==rk[s])fl=0;if(!fl)continue;if(rk[s]==K-1){hi[s]=H.size();H.push_back(s);}if(K>=2&&rk[s]==K-2)L.push_back(s);}
   vector<vector<int>>on(L.size()),li(H.size());for(size_t i=0;i<L.size();i++)for(size_t j=0;j<H.size();j++)if((L[i]&~H[j])==0){on[i].push_back(j);li[j].push_back(i);}
   W base=0;for(size_t i=0;i<D.R.size();i++)if(m>>i&1)base|=(W)1<<C.id[D.R[i]];vector<pair<int,int>>ind;/*(index in C, hyperplane)*/for(U s:I.R)if(rk[s]==K-1){int c=s;for(int e=0;e<N-1;e++)if(rk[s|1<<e]==K-1)c|=1<<e;ind.push_back({C.id[s|1u<<(N-1)],hi[c]});}
   unordered_set<string> seen;vector<signed char>st(H.size(),-1);
   function<void(vector<signed char>)>go=[&](vector<signed char>s){ // propagate
     bool ch=1;while(ch){ch=0;for(size_t i=0;i<L.size();i++){int a=0,z=0;for(int h:on[i]){a+=s[h]==1;z+=s[h]==0;}if(a>=2){if(z)return;for(int h:on[i])if(s[h]==-1){s[h]=1;ch=1;}}else if(a==1&&z)for(int h:on[i])if(s[h]==-1){s[h]=0;ch=1;}}}
     size_t j=0;while(j<H.size()&&s[j]!=-1)j++;if(j==H.size()){W o=base;for(auto&p:ind)if(s[p.second]==0)o|=(W)1<<p.first;S.insert(C.canon(o));return;}
     auto t=s;t[j]=1;go(t);t=s;t[j]=0;go(t);};go(st);}}
 out.assign(S.begin(),S.end());return memo[key]=out;}
int main(int c,char**v){int N=atoi(v[1]),K=atoi(v[2]);auto&T=types(N,K);Cat C(N,K);int s=0,good=0;for(W m:T){bool b=C.sbo(m);W a=~(W)0,o=0;for(size_t i=0;i<C.R.size();i++)if(m>>i&1){a&=(W)C.R[i];o|=(W)C.R[i];}bool full=(a==0)&&(o==(W)((1<<N)-1));s+=b;good+=b&&full;printf("%s %d %d\n",hexw(m).c_str(),(int)b,(int)full);}fprintf(stderr,"n%d r%d types %zu sbo %d sbo&loopless&coloopless %d\n",N,K,T.size(),s,good);for(auto&p:memo)fprintf(stderr,"(%d,%d):%zu ",p.first.first,p.first.second,p.second.size());fputs("\n",stderr);}
