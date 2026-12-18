#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using I=int64_t;
constexpr I M=32768,P=3141592653LL,H=1000000000LL;
inline I root(I a) {
    I t=sqrt(double(a)); while(t*t>a)--t; while((t+1)*(t+1)<=a)++t;
    return t;
}
struct shell {
    static constexpr I B=1<<18;
    vector<uint16_t> v=vector<uint16_t>(B);
    I next(I n){
        if(n%B==0){
            fill(v.begin(),v.end(),0);
            for(I x=1;2*x*x<n+B;x++){
                I u=x*x, J=root(n+B-1-u);
                I y=max(x, u>=n? I(1) : root(n-u-1)+1);
                for(;y<=J;y++) v[u+y*y-n]+=1+(y!=x);
            }
        }
        return v[n%B];
    }
};
int main(){
    I f=0,g=0,m=0,best=0,margin=INT64_MAX,argmin=0;
    shell outer,inner;
    for(I n=0;n<M*M;n++){
        f+=outer.next(n);
        if(n<256*256)continue;
        I z=(36*(n+1)+48)/49;
        while(m<=z){
            best=max(best,(P+1)*m-4*H*g);
            g+=inner.next(m++);
        }
        I d=P*n-4*H*f-best;
        if(d<margin){margin=d;argmin=n;}
    }
    cout<<"full count "<<f<<" gap times 4e9 "<<margin<<" at "<<argmin<<endl;
    return margin>0?0:1;
}
