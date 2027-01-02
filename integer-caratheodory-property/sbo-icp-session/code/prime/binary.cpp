// exact F2 test: do unimodular simplices span all simplices modulo circuit relations? Input: list of 0/1 sets per line (or type mask for n<=5). args: file n from step maxN
#include <bits/stdc++.h>
using namespace std;typedef unsigned long long W;
int main(int c,char**a){int n=atoi(a[2]),m=n+1,from=atoi(a[3]),step=atoi(a[4]),mx=atoi(a[5]);double secs=atof(a[6]);int pr=atoi(a[7]);auto okd=[&](long long d){return pr==0?d==1:pr==1?true:d%pr!=0;};ifstream f(a[1]);vector<vector<int>>L;string ln;while(getline(f,ln)){vector<int>v;if(ln.find(" ")==string::npos){unsigned u=stoul(ln);for(int S=0;S<1<<n;S++)if(u>>S&1)v.push_back(S);}else{istringstream q(ln);int z;while(q>>z)v.push_back(z);}L.push_back(v);}
 auto t0=chrono::steady_clock::now();map<int,long>H;long done=0,skip=0,bad=0,nobc=0;
 for(size_t k=from;k<L.size();k+=step){if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>secs)break;auto&F=L[k];int N=F.size();if(N>mx){skip++;continue;}
  auto det=[&](const vector<int>&B){long long A[12][12];for(int i=0;i<m;i++){for(int j=0;j<n;j++)A[i][j]=F[B[i]]>>j&1;A[i][n]=1;}long long p=1;for(int z=0;z<m-1;z++){int q=z;while(q<m&&!A[q][z])q++;if(q==m)return 0LL;if(q!=z)for(int j=0;j<m;j++)swap(A[q][j],A[z][j]);for(int i=z+1;i<m;i++)for(int j=z+1;j<m;j++)A[i][j]=(A[i][j]*A[z][z]-A[i][z]*A[z][j])/p;p=A[z][z];}return llabs(A[m-1][m-1]);};
  // generators: nondegenerate simplices containing vertex 0
  unordered_map<W,int>id;vector<vector<int>>gen;vector<int>gi;auto key=[](const vector<int>&B){W k=0;for(int b:B)k|=1ULL<<b;return k;};
  vector<int>B(m);function<void(int,int,bool,function<void()>)>en=[&](int i,int s,bool z,function<void()>cb){if(i==m){cb();return;}for(int b=s;b<=N-(m-i);b++){B[i]=b;en(i+1,b+1,z,cb);}};
  B[0]=0;en(1,1,1,[&]{long long d=det(B);if(d){id[key(B)]=gen.size();gen.push_back(B);gi.push_back(d);}});
  int G=gen.size(),w=(G+63)/64;vector<vector<W>>piv(G);int rk=0;
  auto add=[&](vector<W>&v){for(int i=0;i<w;i++)while(v[i]){int b=i*64+__builtin_ctzll(v[i]);if(piv[b].empty()){piv[b]=v;rk++;return;}for(int j=i;j<w;j++)v[j]^=piv[b][j];}};
  for(int i=0;i<G;i++)if(okd(gi[i])){vector<W>v(w,0);v[i/64]|=1ULL<<(i%64);add(v);}
  vector<vector<int>>late;en(0,1,0,[&]{long long d=det(B);if(d==0||okd(d)){vector<W>v(w,0);W K=key(B);bool any=0;for(int i=0;i<m;i++){auto it=id.find((K&~(1ULL<<B[i]))|1);if(it!=id.end()&&!okd(gi[it->second]))v[it->second/64]^=1ULL<<(it->second%64),any=1;}if(any&&rk<G)add(v);}});
  // pulling triangulation from vertex 0 with random heights
  auto tri=[&](mt19937_64&g){vector<W>t(w,0);long vol=0;vector<double>h(N);for(auto&z:h)z=double(g()%1000000007)/1e9;h[0]=-1e5;for(int i=0;i<G;i++){double A[12][13];for(int r=0;r<m;r++){for(int j=0;j<n;j++)A[r][j]=F[gen[i][r]]>>j&1;A[r][n]=1;A[r][m]=h[gen[i][r]];}for(int z=0;z<m;z++){int q=z;for(int r=z;r<m;r++)if(fabs(A[r][z])>fabs(A[q][z]))q=r;for(int j=0;j<=m;j++)swap(A[q][j],A[z][j]);for(int r=0;r<m;r++)if(r!=z){double e=A[r][z]/A[z][z];if(e!=0)for(int j=z;j<=m;j++)A[r][j]-=e*A[z][j];}}bool ok=1;for(int b=0;b<N&&ok;b++){if(find(gen[i].begin(),gen[i].end(),b)!=gen[i].end())continue;double v=A[n][m]/A[n][n];for(int j=0;j<n;j++)if(F[b]>>j&1)v+=A[j][m]/A[j][j];ok=h[b]>v;}if(ok)t[i/64]|=1ULL<<(i%64),vol+=gi[i];}return make_pair(t,vol);};
  auto in=[&](vector<W>v){for(int i=0;i<w;i++)while(v[i]){int b=i*64+__builtin_ctzll(v[i]);if(piv[b].empty())return false;for(int j=i;j<w;j++)v[j]^=piv[b][j];}return true;};
  mt19937_64 g(5+k);auto t1=tri(g),t2=tri(g);if(t1.second!=t2.second)printf("volume mismatch type %zu\n",k);bool i1=in(t1.first),i2=in(t2.first);if(i1!=i2)printf("inconsistent type %zu\n",k);if(!i1){nobc++;if(nobc<=6){printf("no binary cover: type %zu N %d volume %ld quotient %d\n",k,N,t1.second,G-rk);}}
  done++;H[G-rk]++;if(G-rk){bad++;if(0){printf("type %zu N %d generators %d quotient %d\n",k,N,G,G-rk);}}}
 printf("without binary cover %ld | ",nobc);printf("done %ld skipped(large) %ld quotient dims:",done,skip);for(auto&h:H)printf(" %d:%ld",h.first,h.second);puts("");}
