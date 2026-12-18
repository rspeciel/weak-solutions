"""Rational enclosures for Proposition 3. Python 3.8+, standard library."""
from fractions import Fraction as F
from math import factorial, isqrt

D = 10**18


def box(x):
    return x if isinstance(x, Interval) else Interval(x)


class Interval:
    def __init__(self, lo, hi=None):
        if hi is None:
            hi = lo
        if lo > hi:
            raise ValueError("reversed bounds")
        self.lo = F((F(lo) * D) // 1, D)
        self.hi = F(-((-F(hi) * D) // 1), D)

    def __add__(self, y):
        y = box(y)
        return Interval(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return box(y) + (-self)

    def __mul__(self, y):
        y = box(y)
        terms = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return Interval(min(terms), max(terms))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        if y.lo * y.hi <= 0:
            raise ValueError("division across zero")
        return self * Interval(1/y.hi, 1/y.lo)

    def __rtruediv__(self, y):
        return box(y) / self


def root(x):
    x = box(x)
    a, b = (isqrt((t*D*D)//1) for t in (x.lo, x.hi))
    return Interval(F(a, D), F(b+1, D))


def trig(x, odd):
    # Taylor polynomial through degree 32 on [0,4].
    x = box(x)
    if x.lo < 0 or x.hi > 4:
        raise ValueError("trigonometric argument out of bounds")
    tail = F(4**33, factorial(33))
    result = Interval(-tail, tail)
    power = box(1)
    for j in range(33):
        if j % 2 == odd:
            result += (-1)**(j//2) * power
        power = power*x/(j+1)
    return result


def angle(x, hyperbolic=False):
    # 60 terms of atan or atanh, absolute geometric majorant.
    x = box(x)
    if x.lo < 0 or x.hi > F(3, 4):
        raise ValueError("inverse tangent argument out of bounds")
    tail = F(3, 4)**121 / (1 - F(3, 4)**2)
    result = Interval(-tail, tail)
    power = x
    for j in range(60):
        result += power/(2*j+1)
        power *= (1 if hyperbolic else -1)*x*x
    return result


pi = 16*angle(F(1, 5)) - 4*angle(F(1, 239))  # Machin's identity


def potential(h, closed):
    z = 1 - (pi*pi)/(h*h)
    points = [0, *closed, h]
    phi = {j: root(F(2, h))*trig(pi*j/h, 1) for j in closed}
    phi[0] = phi[h] = box(0)
    total = box(0)
    for a, b in zip(points, points[1:]):
        v, w = phi[a], phi[b]
        total += ((v*v+w*w)*trig(b-a, 0)-2*v*w)/trig(b-a, 1)
    return z*z/(-z-total)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


v = (11, F(49, 25), F(3, 25), -F(48, 125))
for mask in range(8):
    closed = [j+1 for j in range(3) if (mask >> j) & 1]
    require(potential(4, closed).lo > v[3-len(closed)], (4, closed))

a, b = root(2*v[1]-v[2]), root(3*v[2]-2*v[3])
r, s, t = root(-v[3]), root(v[2]), root(v[1])
costs = [3*(pi/2-angle(r/b))/r,
         2*(angle(s/b, True)-angle(s/a, True))/s,
         (angle(t/a, True)-angle(t/root(11), True))/t]
bounds = [F(5047, 1000), F(917, 1000), F(324, 1000)]
for cost, lower in zip(costs, bounds):
    require(cost.lo > lower, ("integral", lower))
require(2*sum(bounds) > 4*pi.hi, "height 4 total")

require(potential(5, [1]).hi < -F(45, 100), "height 5 centre")
require(potential(5, [1, 2, 3, 4]).hi < 11, "height 5 tails")
r = root(F(45, 100))
require((6*(pi/2-angle(2*r/7))/r).hi < F(1236, 100) < 4*pi.lo,
        "height 5 opening length")
require(potential(6, [1, 2]).hi < -F(608, 1000), "height 6")
print("PASS: 11 vertical masks, three slope integrals and both length comparisons.")
