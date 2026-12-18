// Floating-point diagnostic. Link with LAPACK, 32-bit Fortran integers.
#include <algorithm>
#include <cmath>
#include <complex>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <vector>
using Z = std::complex<double>;
using Matrix = std::vector<Z>;
const double pi = std::acos(-1.);
extern "C" {
void zhegv_(int*,char*,char*,int*,Z*,int*,Z*,int*,double*,Z*,int*,double*,int*);
void zheev_(char*,char*,int*,Z*,int*,double*,Z*,int*,double*,int*);
}

int negatives(Matrix& H, int n) {
    char task = 'N', tri = 'U';
    int lwork = 80*n, info;
    Matrix work(lwork);
    std::vector<double> eigen(n), rwork(4*n);
    zheev_(&task,&tri,&n,H.data(),&n,eigen.data(),work.data(),&lwork,rwork.data(),&info);
    if (info) std::abort();
    return std::lower_bound(eigen.begin(),eigen.end(),0.)-eigen.begin();
}

// Four repetitions of a hole interval of length b and its complement.
// Rows j*(p+q)+0,...,j*(p+q)+p restrict to the jth hole interval.
struct Axis {
    int n;
    Matrix K,M,U;
    std::vector<double> lambda;
    Axis(double b, int p, int q, double t): n(4*(p+q)),
        K(n*n), M(n*n), lambda(n) {
        int first = 0;
        for (int e=0;e<8;e++) {
            int h = e%2 ? q : p;
            double length = e%2 ? .25-b : b;
            std::vector<std::vector<double>> L(h+1,std::vector<double>(h+1));
            L[0][0]=.5; L[0][1]=-.5;
            L[h][0]=.5; L[h][1]=.5;
            for (int i=1;i<h;i++) {
                L[i][i+1]=1.;
                L[i][i-1]=-1.;
            }
            for (int i=0;i<=h;i++) for (int j=0;j<=h;j++) {
                auto wrap = [&](int x){return first+x==n;};
                Z phase = std::polar(1.,2*pi*t*(wrap(j)-wrap(i)));
                int ij = (first+i)%n + n*((first+j)%n);
                for (int l=0;l<=h;l++)
                    M[ij] += phase * (length/(2*l+1)*L[i][l]*L[j][l]);
                if ((i==0||i==h)&&(j==0||j==h))
                    K[ij] += phase * ((i==j?1.:-1.)/length);
                if (i==j && i>0 && i<h) K[ij] += 4.*(2*i+1)/length;
            }
            first += h;
        }
        U=K;
        Matrix B=M;
        int type=1, lwork=80*n, info;
        char task='V',tri='U';
        Matrix work(lwork);
        std::vector<double> rwork(4*n);
        zhegv_(&type,&task,&tri,&n,U.data(),&n,B.data(),&n,lambda.data(),
               work.data(),&lwork,rwork.data(),&info);
        if (info) std::abort();
    }
};

struct Green {
    int n, d, full = 0;
    const Axis& X;
    const Axis& Y;
    std::vector<int> nodes;
    Matrix partial;
    Green(const Axis& X,const Axis& Y,int p,int q,double E)
      : n(X.n), d(4*(p+1)), X(X), Y(Y), partial(d*d*n) {
        for (int j=0;j<4;j++) for (int i=0;i<=p;i++) nodes.push_back(j*(p+q)+i);
        for (int m=0;m<n;m++) for (int l=0;l<n;l++) {
            double den=X.lambda[l]+Y.lambda[m]-E;
            if (std::abs(den)<1e-10) std::abort();
            full += den<0.;
            for (int j=0;j<d;j++) {
                Z factor=std::conj(X.U[nodes[j]+n*l])/den;
                for (int i=0;i<d;i++)
                    partial[i+d*(j+d*m)] += X.U[nodes[i]+n*l]*factor;
            }
        }
    }
    int count(int mask,int p,double E,bool direct=false) {
        std::vector<int> x,y;
        for (int s=0;s<16;s++) if ((mask>>s)&1) {
            for (int i=0;i<=p;i++) for (int j=0;j<=p;j++) {
                x.push_back((s%4)*(p+1)+i);
                y.push_back((s/4)*(p+1)+j);
            }
        }
        int r=x.size();
        Matrix H(r*r);
        for (int m=0;m<n;m++) for (int j=0;j<r;j++) {
            Z cj=std::conj(Y.U[nodes[y[j]]+n*m]);
            for (int i=0;i<=j;i++)
                H[i+r*j] += partial[x[i]+d*(x[j]+d*m)]*Y.U[nodes[y[i]]+n*m]*cj;
        }
        int z=full-negatives(H,r);
        if (direct) {
            std::vector<bool> dead(n*n);
            for (int i=0;i<r;i++) dead[nodes[x[i]]+n*nodes[y[i]]]=true;
            std::vector<int> live;
            for (int i=0;i<n*n;i++) if (!dead[i]) live.push_back(i);
            int N=live.size();
            Matrix A(N*N);
            for (int i=0;i<N;i++) for (int j=i;j<N;j++) {
                int a=live[i]%n+n*(live[j]%n),b=live[i]/n+n*(live[j]/n);
                A[i+N*j]=X.K[a]*Y.M[b]+X.M[a]*Y.K[b]-E*X.M[a]*Y.M[b];
            }
            if (negatives(A,N)!=z) std::abort();
        }
        return z;
    }
};

void scan(double b,double e,int p,int q,int g,const std::vector<int>& masks) {
    double E=4*pi*pi*e;
    std::vector<Axis> X,Y;
    std::vector<int> sum(masks.size());
    for (int i=0;i<g;i++) {
        X.emplace_back(b,p,q,(i+.217)/g);
        Y.emplace_back(b,p,q,(i+.461)/g);
    }
    int bare=0;
    for (auto& x:X) for (auto& y:Y) {
        Green G(x,y,p,q,E);
        bare+=G.full;
        for (int i=0;i<int(masks.size());i++)
            sum[i]+=G.count(masks[i],p,E);
    }
    for (int i=0;i<int(masks.size());i++) {
        int k=__builtin_popcount(masks[i]);
        double mean=double(sum[i])/(g*g),budget=pi*e*(1-k*b*b);
        std::cout<<b<<" "<<e<<" "<<p<<" "<<q<<" "<<g<<" "<<masks[i]<<" "
                 <<mean<<" "<<budget<<" "<<mean-budget<<" "
                 <<double(bare)/(g*g)-pi*e<<std::endl;
    }
}

int main(int argc,char**) {
    Axis X(.1,2,3,.271),Y(.1,2,3,.397);
    for (double E:{105.,733.}) {
        Green G(X,Y,2,3,E);
        for (int mask:{3,260,1285,1317}) G.count(mask,2,E,true);
    }
    std::cout<<"direct checks passed\n"
             <<"b e p q g mask mean budget difference free_error\n"<<std::setprecision(10);
    if (argc > 1) {
        scan(.035,25.01,5,14,24,{3,260});
        scan(.125,65.01,8,10,12,{3,260});
        return 0;
    }
    for (double e:{25.01,65.01,65.5})
        for (double b:{.035,.05,.075,.1,.125})
            scan(b,e,3,12,10,{3,5,260,261,51,1285,1317,1805});
    for (auto b:{.035,.075}) {
        scan(b,65.01,4,14,20,{3,260,1285});
        scan(b,65.01,5,16,26,{3,260,1285});
    }
}

