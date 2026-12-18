"""Integer certificate for the multiple-translation bound. No external packages."""
from fractions import Fraction
from math import factorial, isqrt

R = 100000
C, STEP = 65332, 9851
ROWS = (
    (1598, 65622, 55972),
    (2247, 45779, 42344),
    (3059, 41213, 40527),
    (3521, 35279, 36502),
    (4021, 31946, 34781),
    (4367, 28639, 32708),
    (4624, 25737, 30820),
    (4921, 23720, 29791),
    (4927, 20877, 27527),
    (5185, 19543, 27118),
    (4957, 16771, 24525),
    (5219, 15965, 24670),
    (4585, 12754, 20932),
    (5136, 13052, 22814),
    (3455, 8044, 15077),
    (5482, 11725, 23624),
)
Z = 10**15
S = 10**32
L = (R * Z)**2
B = 10**8  # denominator of the linear interpolant values


def check(condition):
    if not condition:
        raise ArithmeticError("certificate failed")


def angles(n, last):
    # Return cos and sin at each of the sixteen harmonics of h*k/(2*n).
    t = Fraction(STEP, 2 * R * n)
    dt = [(-1)**(j//2) * t**j / factorial(j) for j in range(8)]
    a, b = (int(S * sum(dt[i::2])) for i in (0, 1))
    x, y = S, 0
    for k in range(last + 1):
        c, s = S, 0
        values = []
        for _ in ROWS:
            c, s = (c*x - s*y)//S, (s*x + c*y)//S
            values.append((c//(S//Z), s//(S//Z)))
        yield k, values
        x, y = (x*a - y*b)//S, (y*a + x*b)//S


def fields(values, alpha, beta):
    # Integer numerators for common denominator L, with alpha, beta
    # still to be divided by the frequency normalization d.
    H, D, M = L, C*R*Z*Z*beta, L*(beta*beta-alpha*alpha)
    for (a, u, v), (c, s) in zip(ROWS, values):
        f = u*alpha*s - a*beta*c
        H -= (v*s)**2
        D -= v*f*c
        M += f*f
    return H, D, M


def compact():
    n = 4096
    knots = []
    for k, values in angles(n, 3*n//2):
        H, D, M = fields(values, k, n)
        # Denominators L, L*n, L*n^2 for H,D,M.
        check(2*H > L and D > 0)
        W = M + (L*n*n)//10000
        num = D*D + H*W
        q = 0
        if num > 0:
            root = isqrt(H*(D*D-(L-H)*W)//L)
            q = (B*num)//(L*n*(D+root)) + 1
        check(0 <= q <= 2*B)
        if knots:
            check(n*abs(q-knots[-1]) <= 10*B)
        # Test H(b^2-m)-(b-D)^2 > 1/30000.
        margin = H*(L*n*n*q*q-M*B*B)-(q*L*n-D*B)**2
        check(30000*margin > (B*L*n)**2)
        knots.append(q)
    check(knots[0] > 0 and knots[-1] == 0)
    integral = Fraction(2*sum(knots)-knots[0]-knots[-1], 2*n*B)
    check(integral < Fraction(82847, 100000))
    print("compact intervals:", len(knots)-1, "integral:", integral)


def tail():
    n = 1024
    for k, values in angles(n, 131*n//2):
        if k < 3*n//2:
            continue
        for beta in (n, 0):
            H, D, M = fields(values, k, beta)
            # Denominators L, L*k, L*k^2 for H,D,M.
            check(1000*H > L)
            check(3000*(-H*M-D*D) > (L*k)**2)
    print("tail intervals:", 64*n, "both endpoints passed")


if __name__ == "__main__":
    check(len(ROWS) == 16)
    for column, bound in enumerate((2, 12, 13)):
        check(100*sum(row[column]**2 for row in ROWS) < (bound*R)**2)
    compact()
    tail()
    print("PASS")
