// walk from p away from a base b through the bad cells of one coherent subdivision at e; record the index of b with the exit facet. args file n secs seed
#include "eng.h"
typedef vector<int> Vi;
static long idx(vector<Vi> M){int r=0,k=M[0].size();long d=1;for(int c=0;c<k;c++){while(1){int q=-1,cnt=0;for(size_t i=r;i<M.size();i++)if(M[i][c]){cnt++;if(q<0||abs(M[i][c])<abs(M[q][c]))q=i;}if(!cnt)return 0;swap(M[r],M[q]);if(cnt==1)break;for(size_t i=r+1;i<M.size();i++){int f=M[i][c]/M[r][c];if(f)for(int j=0;j<k;j++)M[i][j]-=f*M[r][j];}}d*=abs(M[r][c]);r++;}return d;}
int main(int c,char**a){int n=atoi(a[2]);double secs=atof(a[3]);ifstream f(a[1]);vector<Vi>L;string ln;while(getline(f,ln)){Vi v;if(n<=5){unsigned u=stoul(ln);for(int S=0;S<1<<n;S++)if(u>>S&1)v.push_back(S);}else{istringstream q(ln);int z;while(q>>z)v.push_back(z);}L.push_back(v);}
 atomic<size_t>nx{0};auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};mutex mu;long P=0,good=0,goodin=0,c2=0,even=0;map<long,long>ix;map<int,long>steps;int shown=0;vector<thread>th;
 for(int w=0;w<4;w++)th.emplace_back([&,w]{Rng R;R.g.seed(atoi(a[4])*100+w);vector<Vi>A;{int T=1;for(int i=1;i<n;i++)T*=3;for(int t=1;t<T;t++){Vi v;int q=t;for(int i=1;i<n;i++)v.push_back(q%3-1),q/=3;A.push_back(v);}}
  while(el()<secs){size_t k=nx++%L.size();DM D;D.n=n;D.F=L[k];D.build();
  for(int tr=0;tr<25&&el()<secs;tr++){Vi B;if(!randbasis(D,R,B))break;Vd p(n,0);{double s=0;Vd l(n+1);for(auto&z:l)s+=z=exp(1.2*R.n());for(int i=0;i<=n;i++)for(int j=0;j<n;j++)if(D.F[B[i]]>>j&1)p[j]+=l[i]/s;}int e=R.i(n);Vd l(n);for(auto&z:l)z=R.n();Vd co(D.F.size(),0);for(size_t x=0;x<D.F.size();x++)if(D.F[x]>>e&1)for(int i=0;i<n;i++)if(i!=e&&(D.F[x]>>i&1))co[x]+=l[i];
   // cell containing a homogeneous point (q,deg); start from any feasible basis
   auto cell=[&](const Vd&q,Vi&F0,Vi&F1)->int{ // returns -1 outside, else c
     Sx s;bool ok=0;for(int t=0;t<1&&!ok;t++){ // phase one: start at p's basis and move by ratio on segment is avoided; use big-M with artificial search
       // random restarts of bases near q: minimise distance by simplex on lifted objective
       DM E=D;Sx z;Vi B0=B;if(!z.init(D,B0,p))return -2;
       // parametric: rewrite rhs from p to q with dual simplex on cost co
       if(!z.solve(co))return -2;int m=n+1;for(int it=0;it<300;it++){Vd x(m,0);for(int i=0;i<m;i++)for(int j=0;j<m;j++)x[i]+=z.I[i][j]*(j==n?1:q[j]);int r=-1;double mn=-1e-9;for(int i=0;i<m;i++)if(x[i]<mn)mn=x[i],r=i;if(r<0){z.x=x;s=z;ok=1;break;}Vd y(m,0);for(int j=0;j<m;j++)for(int i=0;i<m;i++)y[j]+=co[z.B[i]]*z.I[i][j];int kk=-1;double best=1e18;for(size_t g=0;g<D.F.size();g++){double al=0,rc=co[g];for(int j=0;j<m;j++){double en=Sx::en(D.F[g],j,n);al+=z.I[r][j]*en;rc-=y[j]*en;}if(al<-1e-9&&rc/-al<best)best=rc/-al,kk=g;}if(kk<0)return -1;Vd d(m,0);for(int i=0;i<m;i++)for(int j=0;j<m;j++)d[i]+=z.I[i][j]*Sx::en(D.F[kk],j,n);for(auto&t:z.I[r])t/=d[r];for(int i=0;i<m;i++)if(i!=r&&d[i]!=0)for(int j=0;j<m;j++)z.I[i][j]-=d[i]*z.I[r][j];z.B[r]=kk;}if(!ok)return -2;}
     Vd y(n+1,0);for(int j=0;j<=n;j++)for(int i=0;i<=n;i++)y[j]+=co[s.B[i]]*s.I[i][j];F0.clear();F1.clear();for(size_t g=0;g<D.F.size();g++){double rc=co[g]-y[n];for(int i=0;i<n;i++)if(D.F[g]>>i&1)rc-=y[i];if(rc<1e-7)(D.F[g]>>e&1?F1:F0).push_back(D.F[g]);}if(F0.empty()||F1.empty())return -2;Vi v;for(int X:F0)v.push_back(X^F0[0]);for(int X:F1)v.push_back(X^F1[0]);return n-1-gf2(v);};
   Vi F0,F1;int cc=cell(p,F0,F1);if(cc<1)continue;if(cc>1){lock_guard<mutex>lk(mu);c2++;continue;}
   // parity character: kernel of generators mod 2
   auto h=[&](int X){return X|1<<n;};int chi=0;for(int x=1;x<1<<(n+1);x++){bool ok=1;for(int X:F0)ok&=!(__builtin_popcount(h(X)&x)&1);for(int X:F1)ok&=!(__builtin_popcount(h(X)&x)&1);if(ok){chi=x;break;}}
   bool g1=0,gi=0;long evs=0;map<long,long>loc;int st=0;
   for(int b:D.F)if(__builtin_popcount(h(b)&chi)&1){double x=0;Vi C0=F0,C1=F1;long res=-1;bool bd=0;for(int it=0;it<60;it++){ // facets of the cell
      double bx=1e18;Vi bf;for(auto&v:A){Vi q=v;q.insert(q.begin()+e,0);int m0=99,m1=99;auto val=[&](int X){int s=0;for(int i=0;i<n;i++)if(X>>i&1)s+=q[i];return s;};for(int X:C0)m0=min(m0,val(X));for(int X:C1)m1=min(m1,val(X));bool any=0;for(int X:C0)any|=val(X)>m0;for(int X:C1)any|=val(X)>m1;if(!any)continue;
         double hp=-m0*(1-p[e])-m1*p[e];for(int i=0;i<n;i++)hp+=q[i]*p[i];double hb=val(b)-((b>>e&1)?m1:m0);if(hb<=0)continue;double t=hp/hb;if(t>x+1e-9&&t<bx){bx=t;bf.clear();for(int X:C0)if(val(X)==m0)bf.push_back(X);for(int X:C1)if(val(X)==m1)bf.push_back(X);}}
      // C is cut out by these functionals; the first zero of any of them is the exit
      if(bx>0.999999)break;double x2=bx+1e-5*(1-bx);Vd q(n);for(int i=0;i<n;i++)q[i]=(p[i]-x2*(b>>i&1))/(1-x2);Vi N0,N1;int r=cell(q,N0,N1);if(r==-2)break;if(r==1){C0=N0;C1=N1;x=bx;st++;continue;}bd=r==-1;vector<Vi>M;bf.push_back(b);for(int X:bf){Vi z;for(int i=0;i<=n;i++)z.push_back(h(X)>>i&1);M.push_back(z);}res=idx(M);break;}
     if(res>0){loc[bd?-res:res]++;if(res==1){g1=1;if(!bd)gi=1;}if(!bd&&res%2==0)evs++;}else loc[0]++;}
   lock_guard<mutex>lk(mu);P++;good+=g1;goodin+=gi;even+=evs;steps[min(st,9)]++;for(auto&z:loc)ix[z.first]+=z.second;if(!g1&&shown<4){shown++;printf("no good base: type %zu e %d p",k,e);for(double z:p)printf(" %.4f",z);printf(" indices");for(auto&z:loc)printf(" %ld:%ld",z.first,z.second);puts("");}}}});
 for(auto&t:th)t.join();printf("n %d points in bad cells %ld, some base gives index one %ld, without boundary exit %ld, interior exits of even index %ld, skipped c>1 %ld\n  index counts (negative: exit through the boundary, 0: numerical)",n,P,good,goodin,even,c2);for(auto&z:ix)printf(" %ld:%ld",z.first,z.second);puts("");}
