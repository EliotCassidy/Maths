#include <bits/stdc++.h>
using namespace std; typedef unsigned U;
// kind 0: sum log d_i lambda_i; 1: log index; 4: the bad level theta. lambda sorted descending, d_i = diagonal of the triangular form of the vertex rows
static double phi(int n,const U*v,const double*w,int kind){
 int o[12];for(int i=0;i<n;i++)o[i]=i;sort(o,o+n,[&](int a,int b){return w[a]>w[b];});long long A[12][12];for(int i=0;i<n;i++){A[i][0]=1;for(int j=1;j<n;j++)A[i][j]=v[o[i]]>>j&1;}
 double f=0;for(int i=0;i<n;i++){for(;;){int p=-1;int nz=0;for(int j=i;j<n;j++)if(A[i][j]){nz++;if(p<0||llabs(A[i][j])<llabs(A[i][p]))p=j;}if(p<0)return -1;if(p!=i)for(int k=i;k<n;k++)swap(A[k][p],A[k][i]);if(nz==1)break;for(int j=i+1;j<n;j++)if(A[i][j]){long long q=A[i][j]/A[i][i];for(int k=i;k<n;k++)A[k][j]-=q*A[k][i];}}
  double l=log((double)llabs(A[i][i]));double y=w[o[i]];if(l>0){if(kind==0)f+=l*y;else if(kind==1)f+=l;else if(kind==2)f+=l*y*y;else if(kind==3)f+=l*sqrt(y);else if(kind==4)f=max(f,y);else if(kind==5)f+=l*pow(y,.1);}}
 return f;}
extern "C" double phi1(int n,const U*v,const double*w,int kind){return phi(n,v,w,kind);}
// all exchanges of exactly m (1,2,3) vertices whose simplex contains x and has smaller Phi. M: n x N coordinates in B. out: m indices each
extern "C" int lower(int n,int N,const U*C,const int*B,const double*x,const double*M,int m,int kind,int*out,int cap){U bv[12];for(int i=0;i<n;i++)bv[i]=C[B[i]];double f0=phi(n,bv,x,kind);int got=0;vector<char> in(N);for(int i=0;i<n;i++)in[B[i]]=1;vector<int> K;for(int k=0;k<N;k++)if(!in[k])K.push_back(k);int s=K.size();
 auto at=[&](int i,int k){return M[i*N+k];};U v[12];double w[12];
 auto test=[&](const int*rw,const int*nw,const double*t){for(int i=0;i<n;i++){double q=x[i];for(int a=0;a<m;a++)q-=t[a]*at(i,nw[a]);v[i]=bv[i];w[i]=q;}for(int a=0;a<m;a++){v[rw[a]]=C[nw[a]];w[rw[a]]=t[a];}for(int i=0;i<n;i++)if(w[i]<=1e-9)return false;double f=phi(n,v,w,kind);return f>=0&&f<f0*(1-1e-6);};
 if(m==1){for(int k:K){int i=-1;double b=1e300;for(int a=0;a<n;a++)if(at(a,k)>1e-9&&x[a]/at(a,k)<b){b=x[a]/at(a,k);i=a;}if(i<0)continue;if(test(&i,&k,&b)){if(got<cap)out[got]=k;got++;}}return got;}
 if(m==2){for(int i=0;i<s;i++)for(int j=i+1;j<s;j++){int nw[2]={K[i],K[j]};bool ok=false;for(int p=0;p<n&&!ok;p++)for(int q=p+1;q<n&&!ok;q++){double a=at(p,nw[0]),b=at(p,nw[1]),c=at(q,nw[0]),d=at(q,nw[1]),D=a*d-b*c;if(fabs(D)<1e-7)continue;double t[2]={(x[p]*d-b*x[q])/D,(a*x[q]-c*x[p])/D};if(t[0]<1e-9||t[1]<1e-9)continue;int rw[2]={p,q};ok=test(rw,nw,t);}if(ok){if(got<cap){out[2*got]=nw[0];out[2*got+1]=nw[1];}got++;}}return got;}
 if(m==3){for(int i=0;i<s;i++)for(int j=i+1;j<s;j++)for(int h=j+1;h<s;h++){int nw[3]={K[i],K[j],K[h]};bool ok=false;for(int p=0;p<n&&!ok;p++)for(int q=p+1;q<n&&!ok;q++){double a[3],b[3];for(int z=0;z<3;z++){a[z]=at(p,nw[z]);b[z]=at(q,nw[z]);}double c0=a[1]*b[2]-a[2]*b[1],c1=a[2]*b[0]-a[0]*b[2],c2=a[0]*b[1]-a[1]*b[0];for(int e=q+1;e<n&&!ok;e++){double c[3]={at(e,nw[0]),at(e,nw[1]),at(e,nw[2])};double D=c0*c[0]+c1*c[1]+c2*c[2];if(fabs(D)<1e-7)continue;double X=x[p],Y=x[q],Z=x[e];
   auto det=[&](double*A,double*B,double*Cc){return A[0]*(B[1]*Cc[2]-B[2]*Cc[1])-A[1]*(B[0]*Cc[2]-B[2]*Cc[0])+A[2]*(B[0]*Cc[1]-B[1]*Cc[0]);};double t[3];for(int z=0;z<3;z++){double a2[3]={a[0],a[1],a[2]},b2[3]={b[0],b[1],b[2]},c3[3]={c[0],c[1],c[2]};a2[z]=X;b2[z]=Y;c3[z]=Z;t[z]=det(a2,b2,c3)/D;}if(t[0]<1e-9||t[1]<1e-9||t[2]<1e-9)continue;int rw[3]={p,q,e};ok=test(rw,nw,t);}}if(ok){if(got<cap){out[3*got]=nw[0];out[3*got+1]=nw[1];out[3*got+2]=nw[2];}got++;}}return got;}
 return -1;}
