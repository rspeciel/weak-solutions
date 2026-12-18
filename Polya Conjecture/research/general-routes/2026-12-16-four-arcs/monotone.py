"""Exact arithmetic for the monotone-radius obstruction in Theorem 2."""

from math import isqrt

N = 20
Q = 100000
D = 33000
assert N*D*5 == Q*33


def count(i, x, correction):
    # Sturm pivots via determinants. Index k=0 is the first row.
    p, q, changes = 0, 1, 0
    for k in range(16):
        last = correction if k == 15 else 0
        z = (Q*(k-last)-x)*q - i*D*Q*p
        assert z != 0
        changes += int(z*q < 0)
        p, q = q, z
    return changes


def lower(i, j):
    if i == 0:
        return j*Q
    l, h = -6*Q, 3*Q
    while l+1 < h:
        x = (l+h)//2
        if count(i, x, 0) > j:
            h = x
        else:
            l = x
    assert count(i, h, 0) > j
    assert count(i, l-1, 3) <= j
    return l-1


def verify():
    low = [[lower(i, j) for j in range(3)] for i in range(N+1)]
    high = [[x+2 for x in row] for row in low]
    assert low[-1][1] > -2*Q
    total = 0
    for i in range(N):
        a = high[i][0] - low[i+1][0]
        b = high[i][1] - low[i+1][1]
        c = D-low[i][0]+high[i+1][0]-low[i][1]+high[i+1][1]
        g = low[i+1][1] - high[i][0]
        f = low[i+1][2] - high[i][0]
        assert min(a, b, c, g, f) > 0
        total += 1 + isqrt(10**10*a*(b*f*f+c*g*g)//(g*g*f*f))
    assert total == 152484
    print("PASS. All Sturm enclosures and the angle bound", total, "/ 100000.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    verify()
