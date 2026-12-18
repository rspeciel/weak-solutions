#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <map>
#include <utility>
#include <vector>
using namespace std;
using I=int64_t;
using Z=__int128;
const I Q=100000, P=3141592653, H=1000000000, U=Q*Q;
const int N=256;
inline I root(I a){ I s=sqrt(double(a)); while (s*s>a) --s; while ((s+1)*(s+1)<=a) ++s; return s; }
inline I up(I a) { return a>0?root(a-1)+1:0; }
inline I sq(I n){return n*n;}
inline int count(I x,I y,int mx,int my) {
    if (x<=0||y<=0) return 0;
    int total=0;
    for(I j=my;j*Q<=2*y;j+=2) {
        I E=4*sq(y)-sq(j*Q);
        Z D=Z(U)*sq(y), B=Z(sq(x))*E;
        I r=sqrt(double(B)/double(D));
        while(Z(sq(r))*D>B)--r;
        while(Z(sq(r+1))*D<=B)++r;
        total+=(r+2-mx)/2;
    }
    return total;
}
struct interval{I u,v;};
array<I,4> exc={};
I visited=0,mixed=0,wide=0,problems=0,total=0;
map<int,int> fail;
bool solve(int k,I d0,I d,interval L,interval A,interval C,int dep=0){
    visited++;
    I l=L.v,R=up(l*l+d),w=up(sq(L.u)+d)-L.u;
    A.v=min(A.v,w/2+1); C.v=min(C.v,w/2+1);
    A.v=min(A.v,C.v); C.u=max(A.u,C.u);
    if(A.u>A.v||C.u>C.v) return true;
    I a=A.v,b=w-A.u,c=C.v,t=w-C.u;
    auto X=[&](I x){return count(l,x,0,2);};
    auto Y=[&](I x){return count(R,x,2,1);};
    auto V=[&](I x,I y){return count(x,y,1,1);};
    int p=X(a)+X(b),q=X(c)+X(t);
    if(p+Y(c)+Y(t)<k||q+Y(a)+Y(b)<k||p+q+V(a,c)+V(a,t)+V(b,c)+V(b,t)<k) return true;
    if(k==3||k==5||k==12){
        I r=root(sq(L.u)+d0);
        auto contains=[&](int x,int y,int E,int i){
            if(100*max(A.v,C.v)<=x*r&&100*(A.u+L.u)>=y*R&&100*R*R<=E*U){
                ++exc[i]; return true;
            }return false;
        };
        if(k==3&&contains(5,48,585,0)) return true;
        if(k==5&&contains(2,64,1140,1)) return true;
        if(k==12&&(contains(2,48,2030,2)||contains(27,73,2030,3))) return true;
    }
    if(dep>=27){
        cout<<"FAIL "<<k<<" "<<L.u<<" "<<L.v<<" "<<A.u<<" "<<A.v<<" "<<C.u<<" "<<C.v<<" "<<R<<" "<<w<<endl;
        return false;
    }
    interval *piv=&L;
    if (A.v-A.u>piv->v-piv->u) piv=&A;
    if (C.v-C.u>piv->v-piv->u) piv=&C;
    I v=piv->v,u=piv->u,m=(u+v)/2;
    if(m==u) return false;
    piv->v=m;
    if(!solve(k,d0,d,L,A,C,dep+1)) return false;
    piv->v=v; piv->u=m;
    return solve(k,d0,d,L,A,C,dep+1);
}
bool simple(I lo,I w,I wmin){
    if (2*w<Q) return true;
    if (wmin<2*Q) return 38*lo>100*(4*w+Q);
    I z=lo-(4*w+Q);
    return z>0&&9*Z(wmin)*z*z>4*Z(Q)*lo*lo;
}
int main(){
    vector<int> B(N*N+1);
    for(int i=1;i<=N;i++)for(int j=1;i*i+j*j<=N*N;j++) B[i*i+j*j]++;
    vector<int> s{0},F{0};
    for(int i=1;i<=N*N;i++)if(B[i]){s.push_back(i);F.push_back(F.back()+B[i]);}
    s.push_back(N*N+1);
    for(size_t i=1;i<F.size();i++)for(size_t j=0;j<i;j++){
        for(int k=F[i]-F[j];k>0;k--){
            auto num=Z(4)*k*U*H;
            I d0=num/(P+1),d=(num+P-1)/P;
            I lo2=max(U*s[j],U*s[i]-d), hi2=min(U*s[j+1],U*s[i+1]-d0);
            if(U*s[i]-d>U*s[j+1])break;
            if(lo2>hi2)continue;
            I lo=root(lo2), hi=up(hi2), w=up(sq(lo)+d)-lo;
            ++total;
            if(simple(lo,w,root(sq(hi)+d0)-hi)){++wide; continue;}
            if(!solve(k,d0,d,{lo,hi},{0,w/2+1},{0,w/2+1})){
                ++problems;
                ++fail[k];
            }else ++mixed;
        }
    }
    for(auto n:exc)cout<<n<<" ";cout<<endl;
    cout<<"total "<<total<<" simple "<<wide<<" solved "<<mixed<<" failed "<<problems<<" visited "<<visited<<endl;
    for(auto e:fail) cout<<e.first<<" "<<e.second<<endl;
    return problems?1:0;
}
