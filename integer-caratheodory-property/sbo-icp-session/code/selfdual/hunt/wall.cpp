// gap walls of unimodular simplices in delta-matroid polytopes; anneal a point of the wall against the flip rule. args: file n secs
#include <bits/stdc++.h>
using namespace std;typedef unsigned U;typedef vector<double> Vd;
int main(int c,char**a){int n=atoi(a[2]),m=n+1;double secs=atof(a[3]);ifstream f(a[1]);vector<U>L;U x;while(f>>x)L.push_back(x);atomic<size_t>nx{0};auto t0=chrono::steady_clock::now();mutex mu;long W=0,G=0,Y=0,bad=0,unc=0;map<int,long>gaps;set<U>ft;map<int,long>need;int shown=0;
 vector<thread>th;for(int w=0;w<4;w++)th.emplace_back([&,w]{mt19937_64 g(991+w);auto u01=[&]{return (g()>>11)*(1.0/9007199254740992.0);};normal_distribution<double>nd;
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<secs){size_t k=nx++%L.size();vector<int>F;for(int S=0;S<1<<n;S++)if(L[k]>>S&1)F.push_back(S);int N=F.size();
  auto inv=[&](const vector<int>&B,vector<Vd>&I)->double{vector<Vd>A(m,Vd(2*m,0));for(int i=0;i<m;i++){for(int j=0;j<m;j++)A[i][j]=i==n?1:(F[B[j]]>>i&1);A[i][m+i]=1;}double d=1;for(int z=0;z<m;z++){int q=z;for(int i=z;i<m;i++)if(fabs(A[i][z])>fabs(A[q][z]))q=i;if(fabs(A[q][z])<1e-9)return 0;swap(A[q],A[z]);double y=A[z][z];d*=y;for(auto&t:A[z])t/=y;for(int i=0;i<m;i++)if(i!=z&&A[i][z]){double e=A[i][z];for(int j=0;j<2*m;j++)A[i][j]-=e*A[z][j];}}I.assign(m,Vd(m));for(int i=0;i<m;i++)for(int j=0;j<m;j++)I[i][j]=A[i][m+j];return fabs(d);};
  vector<int>B(m);vector<Vd>I;int tr=0;do{for(auto&b:B)b=g()%N;}while(fabs(inv(B,I)-1)>.01&&++tr<4000);if(tr>=4000)continue;
  for(int step=0;step<60;step++){vector<Vd>H(N,Vd(m));for(int s=0;s<N;s++)for(int i=0;i<m;i++){double h=I[i][n];for(int j=0;j<n;j++)if(F[s]>>j&1)h+=I[i][j];H[s][i]=round(h);}
   for(int z=0;z<m;z++){int mn=0;bool one=0;for(int s=0;s<N;s++){if(H[s][z]<0){int v=-H[s][z];if(!mn||v<mn)mn=v;}}{lock_guard<mutex>l(mu);W++;}if(mn<2)continue;{lock_guard<mutex>l(mu);G++;gaps[mn]++;}
    // flips: p beyond with -H=a>0, q before with H=b>0; b p + a q = sum c_i w_i over i != z
    vector<Vd>C;for(int p=0;p<N;p++)if(H[p][z]<0)for(int q=0;q<N;q++)if(H[q][z]>0){double A=-H[p][z],E=H[q][z];double gc=__gcd((int)A,(int)E);Vd r(m);for(int i=0;i<m;i++)r[i]=E*H[p][i]+A*H[q][i];C.push_back(r);(void)gc;}
    sort(C.begin(),C.end());C.erase(unique(C.begin(),C.end()),C.end());
    auto good=[&](const Vd&l){int cnt=0;for(auto&r:C){int b=-1;double v=0;for(int i=0;i<m;i++)if(i!=z&&r[i]>0&&r[i]/l[i]>v)v=r[i]/l[i],b=i;if(b>=0&&r[b]==1)cnt++;}return cnt;};
    for(int rs=0;rs<3;rs++){Vd l(m,0);for(int i=0;i<m;i++)if(i!=z)l[i]=u01()+.01;int s=good(l);for(int it=0;it<60&&s;it++){Vd r=l;for(int i=0;i<m;i++)if(i!=z&&g()%2)r[i]=max(1e-3,r[i]*exp(.6*nd(g)));int t=good(r);if(t<=s)l=r,s=t;}
     lock_guard<mutex>lk(mu);Y++;if(!s){bad++;ft.insert(L[k]);if(shown<4){shown++;printf("flip rule fails: type %u wall",L[k]);double S=0;for(double y:l)S+=y;for(int i=0;i<m;i++)if(i!=z)printf(" %d:%.3f",F[B[i]],l[i]/S);printf(" apex %d relations",F[B[z]]);for(size_t q=0;q<min<size_t>(C.size(),5);q++){printf(" (");for(int i=0;i<m;i++)if(i!=z)printf("%g ",C[q][i]);printf(")");}puts("");}}}}
   // walk to a neighbouring unimodular simplex
   for(int t=0;t<50;t++){int s=g()%N,i=g()%m;if(fabs(fabs(H[s][i])-1)<.1){B[i]=s;inv(B,I);break;}}}}});
 for(auto&t:th)t.join();printf("n %d types %zu walls %ld gap walls %ld points %ld flip failures %ld in %zu types; least gaps",n,L.size(),W,G,Y,bad,ft.size());for(auto&z:gaps)printf(" %d:%ld",z.first,z.second);puts("");}
