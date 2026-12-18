// Diagnostic only. Negative directions of a compressed Dirichlet Green operator.
// No interval arithmetic and no assertion of equality to the continuum count.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <map>
#include <numeric>
using namespace std;
const double pi=acos(-1.);
double J(int n,double r){return (n<0 && (-n)%2 ? -1:1)*jn(abs(n),r);}
double Y(int n,double r){return (n<0 && (-n)%2 ? -1:1)*yn(abs(n),r);}
struct Root{double x;int n,m;};
vector<Root> roots;
void setup(double maxx){
 for(int n=0;n<maxx;n++){
   double a=max(.5,1.*n),fa=J(n,a);int m=0;
   for(double b=a+.5;b<=maxx+.5;b+=.5){
     double fb=J(n,b);
     if(fa*fb<0){
       double l=a,h=b;
       for(int i=0;i<50;i++){
         double c=.5*(l+h);
         if(J(n,c)*fa>0) l=c; else h=c;
       }
       roots.push_back({.5*(l+h),n,++m});
     }
     a=b;fa=fb;
   }
 }
 sort(roots.begin(),roots.end(),[](Root a,Root b){return a.x<b.x;});
}
int N(double r){
 int cnt=0;
 for(auto a:roots){if(a.x>=r) break;cnt+=1+(a.n>0);}
 return cnt;
}
// Inertia by congruence, symmetric row/column pivoting. Skip numerically ambiguous trials.
int inertia(vector<double> A,int d){
 auto u=[&](int i,int j)->double&{return A[i*d+j];};
 int neg=0;
 for(int i=0;i<d;i++){
    int p=i;
    for(int j=i+1;j<d;j++) if(abs(u(j,j))>abs(u(p,p))) p=j;
    if(abs(u(p,p))<1e-10 || !isfinite(u(p,p))) return -1000000;
    if(p!=i){
       for(int j=i;j<d;j++) swap(u(i,j),u(p,j));
       for(int j=i;j<d;j++) swap(u(j,i),u(j,p));
    }
    neg+=u(i,i)<0;
    for(int j=i+1;j<d;j++){
       double b=u(i,j)/u(i,i);
       for(int k=j;k<d;k++) u(k,j)=u(j,k)-=b*u(i,k);
    }
 }
 return neg;
}
struct Chain{
 double R,r; int s,M,d,lmax,nR;vector<vector<double>> mat;
 Chain(double R,double r,int s,int M,int lmax):R(R),r(r),s(s),M(M),d(2*M+1),lmax(lmax),nR(N(R)),mat(s/2+1,vector<double>(d*d)){
   int pmax=s/2;
   vector<double> rho(2*M+1);
   for(int q=1;q<=s/2;q++){
     double half=pi*q/s,D=2*r*sin(half);
     for(int v=0;v<=2*M;v++) rho[v]=Y(v,D)*(2*q==s?1:2);
     for(int p=0;p<=pmax;p++){
       for(int i=-M;i<=M;i++) for(int j=i;j<=M;j++){
          // phase (2p-i-j)*half-(j-i)*pi/2
          mat[p][(i+M)*d+j+M]-=rho[j-i]*cos((2*p-i-j)*half-(j-i)*pi/2);
       }
     }
   }
   vector<double> jr(2*(lmax+M)+1);
   for(int i=-lmax-M;i<=lmax+M;i++) jr[lmax+M+i]=J(i,r);
   for(int l=-lmax;l<=lmax;l++){
     int p=(l%s+s)%s;
     if(p>pmax) continue;
     double a=s*Y(l,R)/J(l,R);
     for(int i=-M;i<=M;i++) for(int j=i;j<=M;j++)
       mat[p][(i+M)*d+j+M]+=a*jr[lmax+M+l-i]*jr[lmax+M+l-j];
   }
   for(auto &a:mat) for(int i=0;i<d;i++) for(int j=i+1;j<d;j++) a[j*d+i]=a[i*d+j];
 }
 int loss(double a, bool details=false)const{
   vector<double> sc(d),diag(d);
   for(int i=-M;i<=M;i++){
      diag[i+M]=-Y(i,a)/J(i,a);
      sc[i+M]=1/sqrt(1+abs(diag[i+M]));
   }
   int sum=s*N(a);
   for(int p=0;p<=s/2;p++){
      auto b=mat[p];
      for(int i=0;i<d;i++) b[i*d+i]+=diag[i];
      for(int i=0;i<d;i++) for(int j=0;j<d;j++) b[i*d+j]*=sc[i]*sc[j];
      int v=inertia(b,d);if(v<0) return -1;
      if(details) printf("%d%c",v,p==s/2?'\n':' ');
      sum+=v*(p==0||p*2==s?1:2);
   }
   return sum;
 }
};
struct Entry{
 double R=0,r=0,a=0;int s=0,loss=0,n=0;
 double removed()const{return s*a*a/4;}
 double gain()const{return removed()-loss;}
 double score()const{return gain()+n-R*R/4;}
 void print(const char*tag)const{printf("%-10s R %.12g r %.12g a %.12g s %d N %d loss %d saved %.9f gain %.9f excess %.9f\n",tag,R,r,a,s,n,loss,removed(),gain(),score());}
};
int main(int argc,char**argv){
 setup(85);
 if(argc>1 && argv[1][0]=='c'){
    double R=atof(argv[2]),r=atof(argv[3]),a=atof(argv[4]);int s=atoi(argv[5]),M=atoi(argv[6]),L=atoi(argv[7]);
    Chain C(R,r,s,M,L);int loss=C.loss(a,true);
    Entry e={R,r,a,s,loss,N(R)};e.print("one");return 0;
 }
 if(argc>1 && argv[1][0]=='r'){
   double w=atof(argv[2]);
   for(auto a:roots){
     double R=a.x+1e-5;int n=N(R),gap=n-N(R-w);
     printf("%.9f %d %d %d %d %.6f\n",R,a.n,a.m,n,gap,R*R/4-n);
   }
   return 0;
 }
 int M=argc>1?atoi(argv[1]):3;double step=argc>2?atof(argv[2]):.1;
 double R;
 while(scanf("%lf",&R)==1){
  int nr=N(R); double delta=R*R/4-nr;
  Entry best,bestgain,feas,bonus;
  int checks=0,interesting=0,positive=0,bad=0;
  for(int s=2;s<=min(96.,R*3.6);s++){
    if(s>20 && s%2) continue;
    if(s>48 && s%4) continue;
    for(int ir=1;ir<floor(1.0/step);ir++){
      double r=R*ir*step;
      double amax=min({R-r,r*sin(pi/s),6.9});
      if(amax<.35) continue;
      Chain C(R,r,s,M,ceil(R)+4);
      vector<double> trials;
      for(auto e:roots){if(e.x>amax) break;trials.push_back(e.x-1e-5);}
      for(int ia=1;ia<=20;ia++) trials.push_back(amax*ia*(.9995/20.));
      trials.push_back(amax*.99999);
      for(auto a:trials){
         double potential=s*(a*a/4-N(a));
         if(potential<.2*delta) continue;
         int loss=C.loss(a);checks++;
         if(loss<0){bad++;continue;}
         Entry e={R,r,a,s,loss,nr};
         if(!best.s||e.score()>best.score())best=e;
         if(potential>delta){
           interesting++;
           if(!feas.s||e.score()>feas.score())feas=e;
           if(!bonus.s||e.gain()/potential>bonus.gain()/(bonus.s*(bonus.a*bonus.a/4-N(bonus.a))))bonus=e;
         }
         if(e.gain()>0) positive++;
      }
    }
  }
  printf("R %.9f budget %.8f tests %d interesting %d improvements %d bad %d\n",R,delta,checks,interesting,positive,bad);
  best.print("best");feas.print("possible");bonus.print("maxfrac");fflush(stdout);
 }
 return 0;
}
