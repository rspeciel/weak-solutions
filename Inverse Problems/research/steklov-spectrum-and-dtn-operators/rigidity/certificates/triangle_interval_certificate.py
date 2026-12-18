#!/usr/bin/env python3
"""Exact-rational interval certificate for two triangle trial quotients.

Only Python's fractions module is used.  Trigonometric values are enclosed
using the rational bounds
    103993/33102 < pi < 104348/33215
and alternating Taylor bounds on [0, pi/2].
"""

from fractions import Fraction as F

PI_LO = F(103993, 33102)
PI_HI = F(104348, 33215)


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-as_interval(other))

    def __rsub__(self, other):
        return as_interval(other) - self

    def __mul__(self, other):
        other = as_interval(other)
        values = (
            self.lo * other.lo,
            self.lo * other.hi,
            self.hi * other.lo,
            self.hi * other.hi,
        )
        return Interval(min(values), max(values))

    __rmul__ = __mul__

    def reciprocal(self):
        assert not (self.lo <= 0 <= self.hi)
        return Interval(min(1 / self.lo, 1 / self.hi),
                        max(1 / self.lo, 1 / self.hi))

    def __truediv__(self, other):
        return self * as_interval(other).reciprocal()

    def __rtruediv__(self, other):
        return as_interval(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out, base = Interval(1), self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n //= 2
        return out


def as_interval(value):
    return value if isinstance(value, Interval) else Interval(value)


def factorial(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


def sin_lower(x, blocks=10):
    # Last included term has negative sign, hence is a lower bound.
    out = F(0)
    for m in range(2 * blocks):
        term = x ** (2 * m + 1) / factorial(2 * m + 1)
        out += term if m % 2 == 0 else -term
    return out


def sin_upper(x, blocks=10):
    # Last included term has positive sign, hence is an upper bound.
    out = F(0)
    for m in range(2 * blocks + 1):
        term = x ** (2 * m + 1) / factorial(2 * m + 1)
        out += term if m % 2 == 0 else -term
    return out


def cos_lower(x, blocks=10):
    out = F(0)
    for m in range(2 * blocks):
        term = x ** (2 * m) / factorial(2 * m)
        out += term if m % 2 == 0 else -term
    return out


def cos_upper(x, blocks=10):
    out = F(0)
    for m in range(2 * blocks + 1):
        term = x ** (2 * m) / factorial(2 * m)
        out += term if m % 2 == 0 else -term
    return out


def angle(p, q):
    return Interval(F(p, q) * PI_LO, F(p, q) * PI_HI)


def sin_angle(p, q):
    x = angle(p, q)
    return Interval(sin_lower(x.lo), sin_upper(x.hi))


def cos_angle(p, q):
    x = angle(p, q)
    return Interval(cos_lower(x.hi), cos_upper(x.lo))


def edge_moment(x, y, degree):
    # Integral average of the degree-th power of the affine coordinate
    # along a unit-parameter edge with endpoint values x and y.
    out = Interval(0)
    for r in range(degree + 1):
        out += x ** (degree - r) * y ** r
    return out / F(degree + 1)


def triangle_geometry(sin_a, sin_b, sin_c, cos_a):
    total = sin_a + sin_b + sin_c
    a, b, c = sin_a / total, sin_b / total, sin_c / total
    x0, x1, x2 = Interval(0), c, b * cos_a
    area = c * b * sin_a / 2
    return a, b, c, x0, x1, x2, area


def quotient_x_squared(sin_a, sin_b, sin_c, cos_a):
    a, b, c, x0, x1, x2, area = triangle_geometry(
        sin_a, sin_b, sin_c, cos_a
    )
    perimeter = a + b + c
    interior_x2 = area / 6 * (
        x0 * x0 + x1 * x1 + x2 * x2
        + x0 * x1 + x1 * x2 + x2 * x0
    )
    boundary_x2 = (
        c * edge_moment(x0, x1, 2)
        + a * edge_moment(x1, x2, 2)
        + b * edge_moment(x2, x0, 2)
    )
    boundary_x4 = (
        c * edge_moment(x0, x1, 4)
        + a * edge_moment(x1, x2, 4)
        + b * edge_moment(x2, x0, 4)
    )
    denominator = boundary_x4 - boundary_x2 * boundary_x2 / perimeter
    return 4 * interior_x2 / denominator


def quotient_x(sin_a, sin_b, sin_c, cos_a):
    a, b, c, x0, x1, x2, area = triangle_geometry(
        sin_a, sin_b, sin_c, cos_a
    )
    perimeter = a + b + c
    boundary_x = (
        c * edge_moment(x0, x1, 1)
        + a * edge_moment(x1, x2, 1)
        + b * edge_moment(x2, x0, 1)
    )
    boundary_x2 = (
        c * edge_moment(x0, x1, 2)
        + a * edge_moment(x1, x2, 2)
        + b * edge_moment(x2, x0, 2)
    )
    denominator = boundary_x2 - boundary_x * boundary_x / perimeter
    return area / denominator


def decimal(frac, digits=15):
    return f"{float(frac):.{digits}f}"


# T_{3,15}: A=pi/3, B=pi/15, C=3pi/5, and cos A=1/2.
r1 = quotient_x_squared(
    sin_angle(1, 3), sin_angle(1, 15), sin_angle(2, 5), Interval(F(1, 2))
)

# T_{5,45}: A=pi/5, B=pi/45, C=7pi/9, with sin C=sin(2pi/9).
r2 = quotient_x(
    sin_angle(1, 5), sin_angle(1, 45), sin_angle(2, 9), cos_angle(1, 5)
)

assert r1.hi < F(79, 100)
assert r2.hi < F(19, 50)

print("T_{3,15}, trial x^2:")
print(f"  [{decimal(r1.lo)}, {decimal(r1.hi)}] < 79/100")
print("T_{5,45}, trial x:")
print(f"  [{decimal(r2.lo)}, {decimal(r2.hi)}] < 19/50")
print("All assertions passed.")
