// counts cases (m,b,tau,v) up to symmetry: tau unimodular D-subset of {|x_I|=b}, v at height >=2.
#include <bits/stdc++.h>
using namespace std;
#ifndef D
#define D 6
#endif
typedef unsigned __int128 M;
static long det(const int*c,int k){int a[D+1][D+1];for(int i=0;i<k;i++){a[0][i]=1;for(int j=0;j<D;j++)a[j+1][i]=c[i]>>j&1;}int p=1,s=1;for(int i=0;i<k-1;i++){int q=i;while(q<k&&!a[q][i])q++;if(q==k)return 0;if(q!=i){for(int j=0;j<k;j++)swap(a[q][j],a[i][j]);s=-s;}for(int j=i+1;j<k;j++)for(int l=i+1;l<k;l++)a[j][l]=(a[i][i]*a[j][l]-a[j][i]*a[i][l])/p;p=a[i][i];}return s*a[k-1][k-1];}
int main(){long all=0;for(int m=3;m<=D;m++)for(int b=1;b+2<=m;b++){auto t0=chrono::steady_clock::now();vector<int>F;for(int x=0;x<1<<D;x++)if(__builtin_popcount(x&((1<<m)-1))==b)F.push_back(x);
 vector<array<unsigned char,1<<D>>G;vector<int>p(D);iota(p.begin(),p.end(),0);do{bool ok=1;for(int i=0;i<m;i++)ok&=p[i]<m;if(!ok)continue;for(int c=0;c<1<<(D-m);c++){array<unsigned char,1<<D>q;for(int x=0;x<1<<D;x++){int y=0,z=x^(c<<m);for(int i=0;i<D;i++)if(z>>i&1)y|=1<<p[i];q[x]=y;}G.push_back(q);}}while(next_permutation(p.begin(),p.end()));
 auto canon=[&](const vector<int>&T){vector<unsigned char>best;for(auto&g:G){vector<unsigned char>q;for(int x:T)q.push_back(g[x]);sort(q.begin(),q.end());if(best.empty()||q<best)best=q;}return best;};
 set<vector<unsigned char>>L;L.insert(vector<unsigned char>());for(int k=1;k<=D;k++){set<vector<unsigned char>>N;for(auto&T:L)for(int x:F)if(find(T.begin(),T.end(),x)==T.end()){vector<int>q(T.begin(),T.end());q.push_back(x);N.insert(canon(q));}L.swap(N);if(L.size()>400000)break;}
 long tau=0,cs=0;int u=((1<<(b+1))-1);for(auto&T:L){int c[D+1];for(int i=0;i<D;i++)c[i]=T[i];c[D]=u;if(labs(det(c,D+1))!=1)continue;tau++;vector<array<unsigned char,1<<D>*>St;for(auto&g:G){bool s=1;for(auto x:T)if(!binary_search(T.begin(),T.end(),g[x])){s=0;break;}if(s)St.push_back(&g);}for(int v=0;v<1<<D;v++)if(__builtin_popcount(v&((1<<m)-1))>=b+2){bool mn=1;for(auto g:St)if((*g)[v]<v){mn=0;break;}cs+=mn;}}
 all+=cs;printf("m %d b %d facet %zu group %zu subsets %zu tau %ld cases %ld time %.1f\n",m,b,F.size(),G.size(),L.size(),tau,cs,chrono::duration<double>(chrono::steady_clock::now()-t0).count());fflush(stdout);}printf("all %ld\n",all);}
