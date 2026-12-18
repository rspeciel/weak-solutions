// Search for failure of the stronger common-cut bound. Floating diagnostics only.
#define main ring_main
#include "ring.cpp"
#undef main
vector<double> angles(double r){
 vector<double> a;
 const int n=134;
 auto count=[&](double t){
   double h=-t;
   int num=h<=0;
   for(int j=1;j<n;j++){if(abs(h)<1e-100) h=-1e-100;h=j-t-.25*r*r/h;num+=h<=0;}
   return num;
 };
 for(int j=0;j<r+22;j++){
   double l=j-r-1.013317,h=j+.897353;
   for(int i=0;i<50;i++){
      double c=.5*(l+h);
      if(count(c)<=j)l=c;else h=c;
   }
   double x=j-.5*(l+h);
   if(x<1e-11)break;
   x-=floor(x);
   if(x>1.e-9)a.push_back(x);
 }
 sort(a.begin(),a.end(),greater<double>());return a;
}
int mismatch(const vector<double>&F,const vector<double>&H){
 int i=0,d=0;
 for(int j=0;j<(int)H.size();j++){
   while(i<(int)F.size() && F[i]>H[j]-1.e-7) i++;
   d=max(d,j+1-i);
 }
 return d;
}
struct data1{double r;vector<double> ang;int n;};
int main(int argc,char**argv){
 setup(60);
 if(argc>1){
   for(int i=1;i<argc;i++){
     double r=atof(argv[i]);
     auto a=angles(r);
     printf("r %.10f, disk %d, sum %.12f vs %.12f\n",r,N(r),accumulate(a.begin(),a.end(),0.),r*r/4-N(r));
     for(auto t:a) printf("%.7g ",t);puts("");
   }
   return 0;
 }
 vector<data1> rows;
 for(int j=1;j<=800;j++){
    double x=.03*j;
    rows.push_back({x,angles(x),N(x)});
 }
 for(auto e:roots){
   if(e.x>=24)break;
   for(double t:{-1.e-5,.00001,.03}){
     double x=e.x+t;
     rows.push_back({x,angles(x),N(x)});
   }
 }
 for(auto &f:rows) if(abs(accumulate(f.ang.begin(),f.ang.end(),0.)+f.n-f.r*f.r/4)>5e-8){printf("FAIL sum %.14g\n",f.r);return 2;}
 int valid=0,active=0,near=0,bad=0;
 for(auto &f:rows) for(auto &h:rows){
   if(h.r>6.5||h.r+1.0>=f.r || f.n<=h.n)continue;
   valid++;
   int d=mismatch(f.ang,h.ang);
   if(!d) continue;
   active++;
   // Necessary conditions for strict shifted failure.
   // A cheap single-direction guard retained with every additional order.
   for(double u:{0.,.1,.2,.3,.4,.5,.6,.7,.8,.9,.97,.999}){
     double r=(f.r-h.r)*u;
     Chain C(f.r,r,1,2,ceil(f.r)+2);
     int g=C.loss(h.r)-h.n;
     if(g<0||g>=d)continue;
     near++;
     Chain D(f.r,r,1,9,ceil(f.r)+14);
     g=D.loss(h.r)-h.n;
     if(g<0||g>=d) continue;
     Chain T(f.r,r,1,min(33,10+(int)ceil(h.r)),ceil(f.r)+47);
     g=T.loss(h.r)-h.n;
     if(g<0||g>=d) continue;
     if(bad++<100)printf("CHECK %.10f %.10f %.10f d %d g %d\n",f.r,h.r,r,d,g);
   }
 }
 printf("pairs %d active %d near %d retained %d\n",valid,active,near,bad);
}
