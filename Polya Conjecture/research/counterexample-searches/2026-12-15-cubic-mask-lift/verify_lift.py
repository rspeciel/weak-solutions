"""Exact element integrals and rational check for the cubic interpolation."""
from fractions import Fraction as Q
from math import factorial, prod, ceil
from functools import lru_cache


GAMMA = Q(94816, 100000)
GRADS = [(-1, 0), (1, -1), (0, 1)]  # lower triangle


def terms(p):
    # Each monomial is given by a sequence of barycentric indices.
    def odd(i, j):
        return [((i, j, i), p[i] - p[j]), ((i, j, j), p[j] - p[i])]

    return [
        [((i,), value) for i, value in enumerate(p)],
        [((0, 1), 2*(p[0] + p[1])), ((1, 2), 2*(p[1] + p[2]))],
        [((0, 2), 2*(p[0] + p[2]))],
        odd(0, 1) + odd(1, 2),
        odd(0, 2),
        [((0, 1, 2), p[0] + p[2])],
        [((0, 1, 2), p[1])],
    ]


def mean(monomial):
    factor = prod(factorial(monomial.count(i)) for i in range(3))
    return Q(2*factor, factorial(2 + len(monomial)))


@lru_cache(None)
def products(p, q):
    # Averages of grad v . grad w, (v_x+v_y)(w_x+w_y), and v w.
    k = d = Q(0)
    for i, a in enumerate(p):
        x, y = GRADS[a]
        for j, b in enumerate(q):
            u, v = GRADS[b]
            z = mean(p[:i] + p[i+1:] + q[:j] + q[j+1:])
            k += z*(x*u + y*v)
            d += z*(x+y)*(u+v)
    return k, d, mean(p + q)


def grams(p):
    def pair(s, t):
        return tuple(sum(a*b*products(x, y)[k]
                         for x, a in s for y, b in t) for k in range(3))
    return [[pair(s, t) for t in terms(p)] for s in terms(p)]


STENCILS = [grams(p) for p in [(1, 1, 1), (1, -1, 1), (1, -1, -1)]]


def tests(T, params, gamma=GAMMA, matrices=STENCILS):
    c, *coefs = params
    x = [1] + coefs
    r = (1/c - c)/2
    f, g, z = [sum((c*k + r*d - gamma*T*m)*x[i]*x[j]
                   for i, row in enumerate(block)
                   for j, (k, d, m) in enumerate(row)) for block in matrices]
    leading = (g-f)/8
    diagonal = (z-f)/4 - leading
    return (f, (1 + T/12)*f + T*leading,
            (1 + T/4)*f + T*(leading + 2*diagonal))


# Bounds are in hundredths. The seven interpolation parameters have scale 10000.
ROWS = (
    (164, 300, (9070, 814, 1707, 2000, 2684, 1024, 1579)),
    (300, 600, (8569, 1876, 3729, 4718, 6113, 3131, 4274)),
    (600, 900, (8284, 3319, 6589, 9022, 11311, 9009, 10817)),
    (900, 1300, (8546, 4605, 9722, 16138, 19789, 27585, 31160)),
)


def verify():
    last = 164
    for a, b, row in ROWS:
        if a != last or b <= a or row[0] <= 0:
            raise ArithmeticError("interval coverage or metric")
        last = b
        p = [Q(i, 10000) for i in row]
        vals = [tests(t, p) for t in (Q(a, 100), Q(a+b, 200), Q(b, 100))]
        coeffs = [(l, 2*m - (l+r)/2, r) for l, m, r in zip(*vals)]
        report = [ceil(10**6 * max(q)) for q in coeffs]
        print(a, b, report)
        if max(report) > -1:
            raise ArithmeticError("Bernstein signs")
    if last != 1300:
        raise ArithmeticError("last endpoint")
    print("PASS")


if __name__ == "__main__":
    verify()
