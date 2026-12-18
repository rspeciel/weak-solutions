"""Exact rational checks for the two radial quotients in the unit disk test."""

from fractions import Fraction as F
from math import comb, factorial


def product(*polynomials):
    result = [1]
    for poly in polynomials:
        new = [0] * (len(result) + len(poly) - 1)
        for i, x in enumerate(result):
            for j, y in enumerate(poly):
                new[i+j] += x*y
        result = new
    return result


def integral(*polynomials):
    return sum(x * F(1, i+1) for i, x in enumerate(product(*polynomials)))


def verify(n, low, high):
    def term(m, x):
        return (-x)**m / (factorial(m)*factorial(m+n))

    # Bracket a zero by the signs of alternating bounds.
    assert sum(term(m, low) for m in range(12)) > 0
    assert sum(term(m, high) for m in range(11)) < 0
    assert 81 * high < 300

    # Subtract the value at the root before dividing out 1-t.
    D = [sum(-term(m, low if m % 2 else high) for m in range(i+1, 9))
         for i in range(8)]
    U = [sum(-term(m, high if m % 2 else low) for m in range(i+1, 10))
         for i in range(9)]
    assert all(sum(D[i]*F(comb(j, i), comb(7, i)) for i in range(j+1)) > 0
               for j in range(8))

    # Geometric upper bound on 1/(1+6t(1-t)).
    P = [F(0)]*21
    for j in range(11):
        for i, x in enumerate(product(*([[1, -2]]*(2*j)))):
            P[i] += x * F(3, 5)**j * (F(2, 5) if j < 10 else 1)

    power = [0]*n + [1]
    bottom = integral(power, [1, -2, 1], D, D)
    top = integral(power, [1, -1], U, U, P)
    assert 0 < 100*top < 81*bottom
    print(f"Order {n} passes. Quotient upper bound rounded for display {float(top/bottom):.9f}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization so assertions are checked.")
    verify(0, F(1445796, 10**6), F(1445797, 10**6))
    verify(1, F(3670492, 10**6), F(3670493, 10**6))
