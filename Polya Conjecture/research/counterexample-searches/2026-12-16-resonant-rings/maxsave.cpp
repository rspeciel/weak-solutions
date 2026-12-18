#define main ringmain
#include "ring.cpp"
#undef main
int main(){
  setup(85); double R=78;int best=0;
  for(int s=24;s<=144;s+=2){
   for(int j=0;j<16;j++){
    double r1=round((R-j*.3-1)*1000)/1000;
    for(double t:{1.71,1.77,1.85,1.93,2.02}){
     double a=min({R-r1-.001, (r1*sin(pi/s)-.001)/(1+t*sin(pi/s)),6.5});
     double r0=round((r1-a*t)*1000)/1000;
     a=floor(1000*min(a,hypot(r1-r0,2*sqrt(r0*r1)*sin(pi/(2*s)))/2-.001))/1000;
     if(a<=.5||N(r0-a)+2*s*(a*a/4+a)-N(R)<best)continue;
     Chain C(R,r0,s,6,80),D(R,r1,s,6,80);
     int l=C.loss(a),k=D.loss(a),q=N(r0-a);
     int z=l+k+q-N(R);
     if(z>best){
      best=z;
      printf("s %d r %.3f %.3f a %.3f inner %d outer %d core %d benefit %d min_def %.4f\n",s,r0,r1,a,l,k,q,z,max(k,l)+s*N(a)+R*R/4-N(R)-s*a*a/2);fflush(stdout);
     }
    }
   }
  }
}
