"""Exact arithmetic for Theorem 1. The analytic error estimates are in the TeX run."""

from fractions import Fraction
from math import factorial

M = 128
Q = 10**15
P = 10**100
B = 5135622301840683
CENTER = (1112686728321226, 814851171004227, 1172135363755760, 939300860239456)
A = ((3611, 771, 4381, 4528),
     (-1524, 1247, 1618, -2857),
     (-1615, -5983, -4236, 2409),
     (5465, -1627, -5741, -1254))


def check_boundaries():
    # The brackets for J_2 use the alternating terms k=0 through k=31 or 32.
    for b, sign, end in ((B-1, 1, 31), (B, -1, 32)):
        x = Fraction(b, 2*Q)
        s = sum((-1)**j * x**(2*j+2) / (factorial(j)*factorial(j+2))
                for j in range(end+1))
        assert sign*s*10**16 > 1
    assert sum(CENTER) - 4*10**6 > 4*Q
    assert sum(CENTER) + 4*10**6 < 41*Q//10
    assert min(CENTER) > 10**6
    assert max(CENTER) + 10**7 < 6*Q//5
    assert B < 52*Q//10
    assert (B+8*Q + sum(r*(t+10**6) for t, r in zip(CENTER, (4, 2, 4, 2)))
            < 28*Q)
    assert 4*28**M * 10**28 < factorial(M)
    assert 2*160**801 * 10**200 < factorial(801)
    assert 2*7**51 * 10**87 < factorial(51)**2


def check_inverse():
    # Invert A/10000 over Q.
    rows = [[Fraction(x, 10000) for x in row]
            + [Fraction(i == j) for j in range(4)] for i, row in enumerate(A)]
    for i in range(4):
        p = rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(4):
            if i != j:
                rows[j] = [x - rows[j][i]*y for x, y in zip(rows[j], p)]
    assert all(row[:4] == [int(i == j) for j in range(4)]
               for i, row in enumerate(rows))
    assert max(sum(map(abs, row[4:])) for row in rows) < 11


def bessel(n):
    """Integer approximation to P J_n(B/Q)."""
    if n == -1:
        return -bessel(1)
    term = P
    for j in range(1, n+1):
        term = B*term // (2*Q*j)
    total = term
    for j in range(1, 51):
        term = -B*B*term // (4*Q*Q*j*(j+n))
        total += term
    return total


def step(x, y, t, r=0):
    """r=0 applies exp((t/Q)Y). Otherwise apply exp(i(t/Q)H_r)."""
    u, v = x.copy(), y.copy()
    for k in range(1, 801):
        if r == 0:
            x = [t*(a-b)//(2*Q*k) for a, b in zip([0]+x, x[1:]+[0])]
            y = [t*(a-b)//(2*Q*k) for a, b in zip([0]+y, y[1:]+[0])]
        else:
            def angular(z, d):
                return [d*(j*w-r//2*(a+b))//(Q*k)
                        for j, (w, a, b) in enumerate(zip(z, [0]+z, z[1:]+[0]))]
            x, y = angular(y, -t), angular(x, t)
        u = [a+b for a, b in zip(u, x)]
        v = [a+b for a, b in zip(v, y)]
    return u, v


def overlaps(angles):
    """Return the four real coordinates at scale P^2."""
    u, v = [P]+[0]*(M-1), [0]*M
    prev = 0
    for r, theta in zip((4, 2, 4, 2), angles):
        u, v = step(u, v, (r-prev)*Q)
        u, v = step(u, v, theta, r)
        prev = r
    u, v = step(u, v, B-prev*Q)
    return [sum(a*bessel(j-p) for j, a in enumerate(w))
            for p in (-3, 1) for w in (u, v)]


def check_angles():
    y = overlaps(CENTER)
    assert max(map(abs, y))*10**14 < P**2
    for j in range(4):
        t = list(CENTER)
        t[j] += 10**7  # forward difference with h=10^-8
        z = overlaps(t)
        for i in range(4):
            assert abs((z[i]-y[i])*10**12-A[i][j]*P**2) < P**2


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check_boundaries()
    check_inverse()
    check_angles()
    print("PASS. Bessel signs, tail bounds, inverse, residual and all 16 differences.")
