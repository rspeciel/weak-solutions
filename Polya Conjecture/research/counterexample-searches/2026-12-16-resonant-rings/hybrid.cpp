#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
int main(){double best[2]={0,0};double peak[2]={0,0};int P=500;
for(int i=1;i<=P*200;i++){
 double a=i/200., x[2]={j0(a),y0(a)},y[2]={j1(a),y1(a)};
 int n[2]={0,0},l[2]={0,0};
 int m=int(ceil(a))+16;
 for(int j=0;j<m;j++){
  for(int u=0;u<=1;u++){
    if(x[u]*y[u]<0){l[u^((j+1)%2)]+=j+1;l[u^(j%2)]+=j;}
    double z=2*(j+1)/a*y[u]-x[u];x[u]=y[u];y[u]=z;
  }
 }
 for(int p=0;p<2;p++){
   double g=a*a/4-l[p];if(g>best[p]+.08){
   printf("a %.4f p %d L %d gain %.4f\n",a,p,l[p],g);best[p]=g;}
 }
}}
