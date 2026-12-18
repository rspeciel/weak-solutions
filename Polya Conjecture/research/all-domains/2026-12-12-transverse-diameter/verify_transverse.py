"""Exact finite verification for Note 13, transverse diameters.

Run with ordinary Python 3.10 or later. The integer grid step is
1/50 in physical length. A pair (w,v) denotes the entire closed
rectangle [w,w+1] x [v,v+1] scaled by 1/50. Functions G, Mplus and
Mminus are evaluated at endpoints. Only final display uses floats.
"""
if not __debug__:
    raise RuntimeError('Verification requires enabled assertions')

from fractions import Fraction as R
from functools import lru_cache
from math import factorial
# All loop indices measured in multiples of 1/50. No floating point arithmetic.
PI = R(31415926535897,10**13) # lower bound
N = 10**10
err=R(1,10**20)
def lo(q):
    return R((q-err)*N//1, N)
def hi(q):
    return -lo(-q)
@lru_cache(None)
def trig(i):
    # Return bounds on sin(i/300), cos(i/300)
    z=R(i,300)
    assert 0<=z<=R(13,10) and z**30/factorial(30)<err
    s=sum((-1)**k*z**(2*k+1)/factorial(2*k+1) for k in range(15))
    c=sum((-1)**k*z**(2*k)/factorial(2*k) for k in range(15))
    return max(0,lo(s)),hi(s),lo(c),hi(c)
@lru_cache(None)
def G(i):
    l=R(i,50);s,S,c,C=trig(i)
    return hi((l+6*S*C)/8), hi((l-6*s*c)/8)
@lru_cache(None)
def alpha(i):
    l=R(i,50);s,S,c,C=trig(i)
    return hi(64/(l*l-36*S*S*C*C))
@lru_cache(None)
def Mplus(i):
    l=R(i,50);s,S,c,C=trig(i)
    assert 3>4*C*C
    return lo(R(9,8)*((l+6*s*c)/8+R(3,2)*s*c**3/(3-4*c*c)))
@lru_cache(None)
def Mminus(i):
    l=R(i,50);s,S,c,C=trig(i)
    if i>=315:
        assert 4*s*s>3
        extra=R(3,2)*s**3*c/(4*S*S-3)
    else:
        assert 4*S*S<3
        extra=-R(3,2)*S**3*C/(3-4*S*S)
    return lo(R(9,8)*((l-6*S*C)/8+extra))
@lru_cache(None)
def short(i):
    l=R(i,50)
    return hi(l*l/(PI*PI-l*l))
def F(w,r):
    p,m=G(w+1)
    return Mplus(w+1)-r*m, Mminus(w+1)-r*p
def cases():
    # k = 2
    for w in range(314,386):
        for v in range(386-w):
            r=alpha(w+v)
            yield 0,min(F(w,r))-(r+short(v+1))*R(v+1,200)
    # k = 1 with all shorter lengths at most 2.7
    for w in range(157,315):
        U=0
        for v in range(386-w):
            r=alpha(w+v)
            b=min(v,134)
            p,m=G(b+1)
            C=trig(w+b)[3]
            U=max(U,hi(short(b+1)*50/(b+1)*(m+(p-m)*C*C)))
            yield 1,Mplus(w+1)-r*G(w+1)[1]-(r/4+U)*R(v+1,50)
    # k = 1 with one shorter length above 2.7
    for w in range(157,251):
        for g in range(135,158):
            if w+g>385: continue
            y=trig(w+g)[0]**2
            for v in range(386-w-g):
                r=alpha(w+g+v)
                p,m=F(w,r)
                assert p>=m and 0<=y<=1
                yield 2,p*y+(1-y)*m+Mminus(g+1)-r*G(g+1)[0]-(r+short(v+1))*R(v+1,200)
assert 3*PI*(R(77,10)-6*trig(385)[1]*trig(385)[3])/64>R(8,9)
lowest=[1]*3; count=[0]*3
for case,z in cases():
    count[case]+=1
    lowest[case]=min(lowest[case],z)
    assert z>R(1,50), (case,z)
assert count == [2628,23779,80684]
limits=[R(13767,100000), R(2206,100000), R(2381,100000)]
for i,z in enumerate(lowest):
    assert z>limits[i]
    print('Case', i+1, 'boxes', count[i], 'minimum', float(z))

