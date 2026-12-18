from fractions import Fraction as R
from math import isqrt
a,b,d,g = map(R, ['.30','.64','.36','.84'])
e = d*(1-g)/(1-d)
k = g-b*b-e
u = 0
for j in range(1,513):
    x = R(j,512)
    z = 1 + b*b*x*x/(e+k*x*x)
    u += 1 + isqrt(10**16*z.numerator//z.denominator)
assert u == 62894861771
assert 8*a**3*R(u,512*10**8) < 3*R('3.1415926')*R('.6')*(1-d)*R('.073316')
L = a*a+b*b/2
assert L**2-16*a*a*b*b/R('3.1415927')**2 < (L-R('.130041'))**2
