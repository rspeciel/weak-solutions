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
// Two rings of s holes. Relative angle e*pi/s, e=0 or 1.
// The basis on ring t uses its actual vertex angle, including the stagger.
struct G {
 double R,r[2]; int s,e;
 double dist()const{return hypot(r[0]-r[1],2*sqrt(r[0]*r[1])*sin(e*pi/(2*s)));}
 double cap(int t)const{return min(R-r[t],r[t]*sin(pi/s));}
};
struct Pair:G {
 int M,h,d; vector<vector<double>> A;
 Pair(G g,int m,int L):G(g),M(m),h(2*M+1),d(2*h),A(s/2+1,vector<double>(d*d)){
   for(int t=0;t<2;t++) for(int u=t;u<2;u++){
     // Reflection pairs opposite relative angles. Off-diagonal ring blocks
     // include EVERY local (m,n), as they are not generally symmetric.
     int b=(u-t)*e;
     for(int q=(t==u);2*q+b<=s;q++){
       double f=pi*(2*q+b)/s;
       double x=r[t]-r[u]*cos(f), y=-r[u]*sin(f);
       double D=hypot(x,y),arg=atan2(y,x);
       vector<double> cy(4*M+1),sy(4*M+1);
       for(int k=-2*M;k<=2*M;k++){
         double v=Y(k,D)*((2*q+b==0||2*q+b==s)?1:2);
         cy[k+2*M]=v*cos(k*arg);sy[k+2*M]=v*sin(k*arg);
       }
       for(int p=0;p<=s/2;p++) for(int n=-M;n<=M;n++){
         double c=cos((p-n)*f),z=sin((p-n)*f);
         for(int i=-M;i<=(t==u?n:M);i++){
           int k=n-i+2*M;
           A[p][(h*t+i+M)*d+h*u+n+M]-=c*cy[k]-z*sy[k];
         }
       }
     }
   }
   vector<double> v(d);
   for(int l=-L;l<=L;l++){
     int p=(l%s+s)%s;
     if(p>s/2)continue;
     double coef=s*Y(l,R)/J(l,R);
     for(int t=0;t<2;t++)for(int i=-M;i<=M;i++)
       v[h*t+i+M]=J(l-i,r[t])*((t*e*((l-p)/s))%2?-1:1);
     for(int i=0;i<d;i++)for(int j=i;j<d;j++)A[p][i*d+j]+=coef*v[i]*v[j];
   }
 }
 // t=0 or 1 restricts to the corresponding single ring, t=2 uses both.
 int loss(double a,double b,int m,int t=2)const{
   vector<int> idx;
   vector<double> sc,diag;
   int sum=0;
   for(int u=0;u<2;u++) if(t==2||t==u){
     double w=u?b:a;sum+=s*N(w);
     for(int i=-m;i<=m;i++){
       idx.push_back(h*u+i+M);
       diag.push_back(-Y(i,w)/J(i,w));
       sc.push_back(1/sqrt(1+abs(diag.back())));
     }
   }
   int k=idx.size();vector<double> B(k*k);
   for(int p=0;p<=s/2;p++){
     for(int i=0;i<k;i++)for(int j=i;j<k;j++)
       B[i*k+j]=B[j*k+i]=(A[p][idx[i]*d+idx[j]]+(i==j?diag[i]:0))*sc[i]*sc[j];
     int n=inertia(B,k);if(n<0)return -1;
     sum+=(p==0||2*p==s?1:2)*n;
   }
   return sum;
 }
};
struct Trial:G {
 double a,b; int low,joint,inner,outer;
 double area()const{return s*(a*a+b*b)/4;}
 double potential()const{return area()-s*(N(a)+N(b));}
 double surplus()const{return N(R)-R*R/4+area()-joint;}
 int reduction()const{return inner+outer-joint;}
 void print(const char*tag) const {
   printf("%-11s R %.15g r %.15g %.15g s %d stagger %d radii %.15g %.15g N %d removed %.9f potential %.9f M2 %d joint %d separate %d+%d reduction %d excess %.9f\n",tag,R,r[0],r[1],s,e,a,b,N(R),area(),potential(),low,joint,inner,outer,reduction(),surplus());
 }
};
struct Stats{
 int total=0,bad=0,pos2=0,pos=0,red=0,inc=0;
 Trial best{},fraction{},screen{},falsepos{};
 void add(Trial z){
   total++;
   if(min({z.low,z.joint,z.inner,z.outer})<0){bad++;return;}
   double coarse=z.surplus()+z.joint-z.low;
   pos2+=coarse>0;pos+=z.surplus()>0;
   red+=z.reduction()>0;inc+=z.reduction()<0;
   if(!best.s||z.surplus()>best.surplus())best=z;
   if(!fraction.s||z.surplus()/z.area()>fraction.surplus()/fraction.area())fraction=z;
   if(!screen.s||z.reduction()>screen.reduction())screen=z;
   if(!falsepos.s||coarse>falsepos.surplus()+falsepos.joint-falsepos.low)falsepos=z;
 }
 void print(int e) const{
   printf("stagger %d tests %d bad %d positive M2 %d positive fine %d reduced %d increased %d\n",e,total,bad,pos2,pos,red,inc);
   if(best.s){best.print("max");fraction.print("max/removed");screen.print("reduction");falsepos.print("max M2");}
 }
};
int main(int argc,char**argv){
 setup(85);
 if(argc==11){
   G g={atof(argv[1]),{atof(argv[2]),atof(argv[3])},atoi(argv[4]),atoi(argv[5])};
   double a=atof(argv[6]),b=atof(argv[7]);int m=atoi(argv[8]),L=atoi(argv[9]);
   if(!(g.s>=2&&g.e>=0&&g.e<=1&&a>0&&b>0&&a<g.cap(0)&&b<g.cap(1)&&a+b<g.dist()&&m>=2&&L>=g.R&&g.R<85))return 1;
   for(;m<=atoi(argv[10]);m++){
     Pair P(g,m,L);
     printf("M %d L %d ",m,L);
     Trial{g,a,b,P.loss(a,b,2),P.loss(a,b,m),P.loss(a,b,m,0),P.loss(a,b,m,1)}.print("example");
   }
   return 0;
 }
 int M=argc>1?atoi(argv[1]):8;
 if(M<2)return 1;
 Stats S[2];double R;
 while(scanf("%lf",&R)==1){
   if(R<30||R>=85)continue;
   double delta=R*R/4-N(R);
   for(int s:{7,10,13,16,20,24,28,32,36,40,48,56,64})
   for(double y:{.80,.88,.92,.96})
   for(double x:{.44,.62,.74,.80,.84,.88,.92})if(x<y)
   for(int e=0;e<2;e++){
     G g={R,{x*R,y*R},s,e};
     vector<pair<double,double>> choices;
     // Equal holes and two unequal size ratios, near contact and immediately
     // below interior poles in either ring. Cap each radius at 6.9.
     for(double q:{.65,1.,1.55}){
       double amax=min({g.cap(0),g.cap(1)/q,g.dist()/(1+q),6.9,6.9/q});
       auto add=[&](double a){
         double b=q*a;
         if(a<=0||a>=amax||s*((a*a+b*b)/4-N(a)-N(b))<=delta)return;
         choices.push_back({a,b});
       };
       for(double f:{.7,.92,.99999})add(amax*f);
       for(auto z:roots){
         if(z.x>max(1.,q)*amax)break;
         add(z.x-1e-5);if(q!=1)add((z.x-1e-5)/q);
       }
     }
     if(choices.empty())continue;
     Pair P(g,M,ceil(R)+6);
     for(auto [a,b]:choices) S[e].add({g,a,b,P.loss(a,b,2),P.loss(a,b,M),P.loss(a,b,M,0),P.loss(a,b,M,1)});
   }
 }
 S[0].print(0);S[1].print(1);
}
