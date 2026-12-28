// random N R SEED COUNT B : COUNT different simple SBO matroids of rank R, given by N random vectors with entries in -B..B.
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <random>
#include <set>
#include <vector>
using namespace std;int n,r;vector<char> is;vector<int> all;
bool pair_(int a,int b){int p[8],q[8],k=0,l=0;for(int e=0;e<n;e++){if((a&~b)>>e&1)p[k++]=1<<e;if((b&~a)>>e&1)q[l++]=1<<e;}
 function<bool(int,int,vector<int>)> f=[&](int i,int u,vector<int> m)->bool{if(i==k)return true;for(int j=0;j<k;j++)if(!(u>>j&1)){vector<int> w=m;bool ok=true;for(int x:m){int y=x^p[i]^q[j];if(!is[y]){ok=false;break;}w.push_back(y);}if(ok&&f(i+1,u|1<<j,w))return true;}return false;};return f(0,0,{a});}
bool sbo(){for(int a:all)if(is[a])for(int b:all)if(b>a&&is[b]&&!pair_(a,b))return false;return true;}

long det(vector<vector<long>> a){int k=a.size();long pr=1,sg=1;for(int c=0;c<k;c++){int p=c;while(p<k&&!a[p][c])p++;if(p==k)return 0;if(p!=c)swap(a[p],a[c]),sg=-sg;for(int i=c+1;i<k;i++)for(int j=k-1;j>=c;j--)a[i][j]=(a[i][j]*a[c][c]-a[i][c]*a[c][j])/pr;pr=a[c][c];}return sg*pr;}
int main(int c,char**a){n=atoi(a[1]);r=atoi(a[2]);mt19937 g(atoi(a[3]));int cnt=atoi(a[4]),B=atoi(a[5]);for(int m=0;m<1<<n;m++)if(__builtin_popcount(m)==r)all.push_back(m);set<vector<char>> seen;
 while(cnt){vector<vector<long>> v(n,vector<long>(r));for(auto&x:v)for(long&y:x)y=(g()%3)?(int)(g()%(2*B+1))-B:0;is.assign(1<<n,0);int nb=0;for(int m:all){vector<vector<long>> w;for(int e=0;e<n;e++)if(m>>e&1)w.push_back(v[e]);is[m]=det(w)!=0;nb+=is[m];}
  if(!nb)continue;bool simple=true;for(int e=0;e<n&&simple;e++)for(int f=0;f<e&&simple;f++){bool ok=false;for(int m:all)if(is[m]&&(m>>e&1)&&(m>>f&1)){ok=true;break;}simple=ok;}if(!simple||!sbo()||!seen.insert(is).second)continue;cnt--;for(int m:all)putchar('0'+is[m]);puts("");fflush(stdout);}}
