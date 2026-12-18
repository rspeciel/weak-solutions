"""Integral upper certificates for square-lattice Dirichlet interstices.

Run with Python 3. No dependencies outside the standard library.
Coordinates start at one. Each row stores its upper triangle.
"""

P = 10**14
C = 17  # numerator for c = 17/1000


def threshold(n, numerator, denominator):
    """Strict upper round of P * 9 b / (9 (2n)^2 - b), b = num / den."""
    return (9 * numerator * P) // (9 * (2*n)**2 * denominator - numerator) + 1


def outside(u, v, n):
    return 2500**2 * (u*u + v*v) > 2499**2 * n*n


def negative_bound(vertices, diagonal, shift):
    rows = {v: {} for v in vertices}
    for x, y in vertices:
        row = rows[x, y]
        row[x, y] = P * diagonal(x, y) - shift
        for w in ((x+1, y), (x, y+1)):
            if w in rows:
                row[w] = -P
    count = 0
    for v in vertices:
        row = rows.pop(v)
        d = row.pop(v)
        if d == 0:
            raise ArithmeticError("zero pivot")
        count += (d < 0)
        W = sorted(row)
        for i, u in enumerate(W):
            B = rows[u]
            for w in W[i:]:
                B[w] = B.get(w, 0) - (row[u] * row[w]) // d
            B[u] -= len(W)
    return count


def partial(mask, q, j):
    n = 56
    m = 2*n
    def keep(x, y):
        index = (x > n) + 2 * (y > n)
        return (mask >> index) & 1 and outside(min(x, m+1-x), min(y, m+1-y), n)
    def diagonal(x, y):
        return 4 - (x in (1, m)) - (y in (1, m))
    grid = range(1, m+1)
    vertices = [(x, y) for x in grid for y in grid if keep(x, y)]
    return negative_bound(vertices, diagonal, threshold(n, min(4096*q*C, 4000*j), q*C))


def full(j):
    n = 60
    grid = range(1, n+1)
    vertices = [(x, y) for x in grid for y in grid if outside(x, y, n)]
    shift = threshold(n, min(4096*C, 1000*j), C)
    def sector(s, t):
        def diagonal(x, y):
            return 4 - (x == 1) - (y == 1) - s*(x == n) - t*(y == n)
        return negative_bound(vertices, diagonal, shift)
    pp, pm, mm = sector(1, 1), sector(1, -1), sector(-1, -1)
    k = pp + 2*pm + mm
    print("threshold", j, "parities", pp, pm, mm, "sum", k, flush=True)
    return k


if __name__ == "__main__":
    j = (4096*C)//1000 + 1
    first = True
    while j:
        k = full(j)
        if k >= j or (first and k > 67):
            raise ArithmeticError("inconclusive full interstice")
        first = False
        j = k
    for q, mask, limit in ((1, 1, 14), (2, 3, 31), (3, 7, 48)):
        j = (4096*q*C)//4000 + 1
        first = True
        while j:
            k = partial(mask, q, j)
            print("mask", mask, "threshold", j, "bound", k, flush=True)
            if k >= j or (first and k > limit):
                raise ArithmeticError("inconclusive partial interstice")
            first = False
            j = k
    print("PASS")
