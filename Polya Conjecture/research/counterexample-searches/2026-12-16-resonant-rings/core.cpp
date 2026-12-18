#include <cstdio>
#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
const double pi=acos(-1);
struct Info{double x; double j[65],y[65]; bool higher=false;
 explicit Info(double x):x(x){for(int i=0;i<=64;i++){j[i]=jn(i,x);y[i]=yn(i,x);}}
};
int main(){
 vector<Info> hole;
 for(int i=4;i<=1800;i++)hole.emplace_back(.01*i);
 double high=-1,zerogain=-1,one=-1;
 double best=-1;
 for(int j=201;j<=60000;j++){
  double R=.005*j;
  double J[65],Y[65];
  for(int i=0;i<=64;i++){J[i]=jn(i,R);Y[i]=yn(i,R);}
  double gmax=-100; int m=0;
  for(auto &h:hole){
    if(h.x+.01>=R)break;
    int n=0;
    // count radial zeros in every order by interlacing, then add strict phase comparison
    for(int i=0;i<=24;i++){
       if((h.j[i]<0)!=(h.j[i+1]<0))n+=2*i+1;
       if(h.y[i]/h.j[i]>Y[i]/J[i])n+=i?2:1;
    }
    double gain=h.x*h.x/4-n;
    if(gain>gmax){gmax=gain;m=n;}
    if(gain>high+0.03||(!n&&gain>zerogain+.05)||(n==1&&gain>one+.03)){
     if(n==0)zerogain=max(zerogain,gain);
     if(n==1)one=max(one,gain);
     high=max(high,gain);
     printf("record R %.4f a %.3f gain %.6f loss %d\n",R,h.x,gain,n);
    }
  }
  if(j%2000==0 || gmax>best+.08){
    printf("local R %.4f gain %.6f loss %d\n",R,gmax,m);best=max(gmax,best);
  }
 }
}
