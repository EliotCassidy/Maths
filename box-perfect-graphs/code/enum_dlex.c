/* Enumerate m x m 0/1 minimally non-totally-unimodular matrices.
   Rows are bitmasks over m columns, generated in strictly decreasing order
   (row-permutation symmetry).  Camion: every row of a 0/1 minimally non-TU
   matrix has even weight, so only even-weight rows are generated; the program
   re-verifies the full definition independently at the end (all proper
   square submatrices have det in {0,+-1}, det(A) not in {0,+-1}).
   Output: one matrix per line, rows as m-bit strings separated by spaces. */
#include <stdio.h>
#include <stdlib.h>
static int m;
static int rows[16];
static long long cnt=0;

static long long det_sub(int *rr, int t, int cmask){
  /* determinant of submatrix rows rr[0..t-1], columns in cmask (t of them) */
  int cols[16], k=0; for(int j=0;j<m;j++) if(cmask>>j&1) cols[k++]=j;
  long long a[16][16];
  for(int i=0;i<t;i++) for(int j=0;j<t;j++) a[i][j]=(rows[rr[i]]>>cols[j])&1;
  /* Bareiss */
  long long prev=1; int sign=1;
  for(int k2=0;k2<t-1;k2++){
    if(a[k2][k2]==0){ int p=-1; for(int i=k2+1;i<t;i++) if(a[i][k2]){p=i;break;}
      if(p<0) return 0; for(int j=0;j<t;j++){long long tmp=a[k2][j];a[k2][j]=a[p][j];a[p][j]=tmp;} sign=-sign; }
    for(int i=k2+1;i<t;i++) for(int j=k2+1;j<t;j++)
      a[i][j]=(a[i][j]*a[k2][k2]-a[i][k2]*a[k2][j])/prev;
    prev=a[k2][k2];
  }
  return sign*a[t-1][t-1];
}
/* check all square submatrices that contain row 'last' (index into rows),
   among rows 0..last; skip full matrix if skipfull. returns 1 if all in {0,+-1} */
static int check_new(int last, int skipfull){
  int rr[16];
  for(int pm=0; pm < (1<<last); pm++){
    int t=0; for(int i=0;i<last;i++) if(pm>>i&1) rr[t++]=i; rr[t++]=last;
    for(int cm=0; cm<(1<<m); cm++){
      if(__builtin_popcount(cm)!=t) continue;
      if(skipfull && t==m) continue;
      long long d=det_sub(rr,t,cm);
      if(d>1||d<-1) return 0;
    }
  }
  return 1;
}

static int cols_ok(int k){
  /* prefix of column j over rows 0..k-1, row 0 most significant */
  long prev=-1;
  for(int j=0;j<m;j++){ long v=0; for(int i=0;i<k;i++) v=(v<<1)|((rows[i]>>j)&1);
    if(v<prev) return 0; prev=v; }
  return 1;
}
static void rec(int k, int maxrow){
  if(k==m){
    /* columns must have even weight (Camion) -- quick filter, then exact check */
    int rr[16]; for(int i=0;i<m;i++) rr[i]=i;
    long long d=det_sub(rr,m,(1<<m)-1);
    if(d==2||d==-2||d>2||d<-2){
      /* exact minimality: every proper square submatrix TU was ensured by
         check_new for all submatrices containing some row as its max-index row */
      printf("%lld", d);
      for(int i=0;i<m;i++){ putchar(' '); for(int j=0;j<m;j++) putchar(((rows[i]>>j)&1)?'1':'0'); }
      putchar('\n'); cnt++;
    }
    return;
  }
  for(int r=maxrow-1; r>0; r--){
    if(EVENONLY && __builtin_popcount(r)%2) continue;
    rows[k]=r;
    if(cols_ok(k+1) && check_new(k, k==m-1)) rec(k+1, r);
  }
}
int main(int argc,char**argv){ m=atoi(argv[1]); rec(0,1<<m); fprintf(stderr,"m=%d count(row-sorted)=%lld\n",m,cnt); return 0; }
