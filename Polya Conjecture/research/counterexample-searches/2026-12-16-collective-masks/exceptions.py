"""Low-rank square-frame enclosures. Only Python integer/rational arithmetic."""
from fractions import Fraction as F
from math import factorial
from functools import lru_cache


def atan_sum(q, n):
    return sum(F((-1)**j, q**(2*j+1)*(2*j+1)) for j in range(n))


def pi_bounds():
    lb = 16*atan_sum(5,16) - 4*atan_sum(239,5)
    ub = 16*atan_sum(5,17) - 4*atan_sum(239,4)
    assert F(3141592653,10**9) < lb < ub < F(3141592654,10**9)
    return lb, ub


pi0, pi1 = pi_bounds()


@lru_cache(None)
def integral(n, a):
    """Enclose int_0^(a/100) cos(n*pi*x) dx."""
    if n == 0:
        return F(a,100), F(a,100)
    arg = F((n*a+100) % 200 - 100, 100)
    x = arg * pi0
    s = sum((-1)**k * x**(2*k+1)/factorial(2*k+1) for k in range(16))
    err = abs(x)**32/factorial(32) + (pi1-pi0)
    b = [z/(n*p) for z in (s-err,s+err) for p in (pi0,pi1)]
    return min(b), max(b)


def product_entry(m,n,a,b):
    l,u = integral(abs(m-n),b)
    f,g = integral(abs(m-n),a)
    r,s = integral(m+n,b)
    h,j = integral(m+n,a)
    return l-g-s+h, u-f-r+j


def verify(k,a,b,e,T):
    modes = [(m,n) for m in range(1,T) for n in range(1,T) if m*m+n*n<T]
    N=len(modes)
    A=[]
    for m,n in modes:
        row=[]
        for u,v in modes:
            G=[x*y for x in product_entry(m,u,a,b) for y in product_entry(n,v,a,b)]
            d=(100*(m*m+n*n)-e) if (m,n)==(u,v) else 0
            z=[10**7*(d+(100*T-e)*q) for q in G]
            entry=int(min(z)//1)
            assert max(z)-entry<2
            row.append(entry - 2*N*((m,n)==(u,v)))
        A.append(row)
    assert all(A[i][j]==A[j][i] for i in range(N) for j in range(N))
    old,neg=1,0
    for i in range(N):
        p=A[i][i]
        assert p
        neg+=int(old*p<0)
        for j in range(i+1,N):
            for h in range(i+1,N):
                A[j][h],rem=divmod(A[j][h]*p-A[j][i]*A[i][h],old)
                assert rem==0
        old=p
    print('rank',k,'hole',a,b,'energy',e,'cutoff',T,'order',N,'negative',neg)
    assert neg<k


if __name__=='__main__':
    for data in [(3,5,48,585,8),(5,2,64,1140,15),(12,2,48,2030,24),(12,27,73,2030,30)]:
        verify(*data)
