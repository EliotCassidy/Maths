// Compile with clang++ -O3 -std=c++17. Outputs rows as integers, column 0 is high bit.
// Independent enumerator for Section 11. No project code or stored matrices used.
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
using U=uint64_t;
int n,mask,rows[8],xors[256];
U weight[256],sx[256],bias,high;
vector<int> choices[256];
long long visited[10];
bool spanbits[256];
bool extendTU(int k, int v){
    // Ghouila-Houri on every subset containing the last row, signed +.
    // 5 bits per column, sign sum + 16 in each lane. Test -1 <= sum <= 1.
    U one=bias/16;
    for(int t=1;t<(1<<k);++t){
        U z=bias+weight[v]+sx[t];
        int b=t;
        while(true){
            U w=z-2*sx[b];
            if(((w+one)&high)==high && ((w-2*one)&high)==0) break;
            if(!b) return false;
            b=(b-1)&t;
        }
    }
    return true;
}
void dfs(int k,int bound,int tied,int parity){
    ++visited[k];
    for(int v: choices[tied]){
        if(v>=bound) break;
        if(k==n-1){
            if(v!=xors[(1<<k)-1] || ((parity+__builtin_popcount(v))%4)!=2) continue;
        }else if(spanbits[v]) continue;
        if(!extendTU(k==(n-1)?0:k,v)) continue;
        rows[k]=v;
        if(k==n-1){
            // Full family cannot be signed (sum is 2 mod 4).
            // All proper row subsets containing v need a signing too.
            bool ok=true;
            U one=bias/16;
            for(int t=1;t<(1<<k)-1 && ok;++t){
                ok=false;
                for(int b=t;;b=(b-1)&t){
                    U w=bias+weight[v]+sx[t]-2*sx[b];
                    if(((w+one)&high)==high && !((w-2*one)&high)){ok=true;break;}
                    if(!b)break;
                }
            }
            if(ok){printf("%d",n);for(int i=0;i<n;++i)printf(" %d",rows[i]);puts("");}
            continue;
        }
        int j=1<<k;
        for(int t=0;t<j;++t){
            sx[t+j]=sx[t]+weight[v];xors[t+j]=xors[t]^v;spanbits[xors[t+j]]=true;
        }
        dfs(k+1,v,tied&~(v^(v>>1)),parity+__builtin_popcount(v));
        for(int t=0;t<j;++t)spanbits[xors[t+j]]=false;
    }
}
int main(){
    spanbits[0]=true;
    for(n=3;n<=8;++n){
        mask=(1<<n)-1;bias=0;
        for(int i=0;i<n;++i)bias|=U(16)<<(5*i);
        high=bias;
        for(int t=0;t<=mask;++t){
            choices[t].clear();
            weight[t]=0;
            for(int i=0;i<n;++i)if((t>>i)&1)weight[t]|=U(1)<<(5*i);
            for(int v=1;v<=mask;++v)
                if(!(__builtin_popcount(v)&1)&&!(t&v&~(v>>1)))choices[t].push_back(v);
        }
        dfs(0,mask+1,mask>>1,0);fflush(stdout);
        fprintf(stderr,"finished %d, total last prefixes %lld\n",n,visited[n-1]);
    }
}
