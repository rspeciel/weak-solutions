"""Integer checker for Note 11, sections on intermediate disk radii.

Run with Python 3.10 or later, without -O. No external packages are used.
Each row reports the minimum surplus AFTER charging the next endpoint.
"""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('Verification requires assertions')

# Fixed-point scales for series, elementary functions, phase, and correlations.
P = 10 ** 450
U = 10 ** 25
Z = 10 ** 9
B = 10 ** 7
Pi = 31415926535897932384626433
Ga = 5772156649015328606065120

def logSmall(a, b):
    """Return log(a/b) at scale U for 1 <= a/b <= 2."""
    y = (a - b) * U // (a + b)
    z = y
    v = 0
    for k in range(38):
        v += z // (2 * k + 1)
        z = z * y * y // (U * U)
    return 2 * v
ln2 = logSmall(2, 1)

def ln(a, b):
    n = 0
    while a < b:
        a *= 2
        n -= 1
    while a >= 2 * b:
        b *= 2
        n += 1
    return logSmall(a, b) + n * ln2

def atan(z):
    if z > U:
        return Pi // 2 - atan(U * U // z)
    if z > U // 2:
        return Pi // 4 - atan(U * (U - z) // (U + z))
    v = 0
    y = z
    for j in range(39):
        v += y // (2 * j + 1)
        y = -y * z * z // (U * U)
    return v

def bes(a, b, n):
    """J and Y for orders 0 through n at a/b, at scale P."""
    H = 0
    t = P
    j0 = P
    j1 = 0
    y0 = 0
    y1 = -P
    for k in range(1, 1301):
        t = -t * a * a // (4 * b * b * k * k)
        if -1 <= t <= 1 and k > 260:
            break
        H += P // k
        v = H * t // P
        j0 += t
        j1 -= 2 * k * t
        y0 -= v
        y1 += 2 * k * v - t
    assert k < 1300
    J = [j0, j1 * b // a]
    V = [y0, y1 * b // a]
    for k in range(1, n):
        J.append(2 * k * b * J[-1] // a - J[-2])
        V.append(2 * k * b * V[-1] // a - V[-2])
    g = ln(a, 2 * b) + Ga
    Y = [2 * (v * U + j * g) // Pi for j, v in zip(J, V)]
    assert all((P // 10 ** 11 < abs(j) < P * 10 for j in J))
    assert J[-1] > 0 and max(map(abs, Y)) < P * 10 ** 6
    return (J, Y)

def angles(a, b, n):
    """Lower lifted phases / pi at scale Z and components of f at scale B."""
    J, Y = bes(a, b, n)
    h = []
    x = []
    y = []
    counter = 0
    sign = 1
    for j, l in zip(J[::-1], Y[::-1]):
        if j * sign < 0:
            counter += 1
            sign = -sign
        t = atan(abs(l) * U // abs(j))
        val = Pi // 2 + (t if l * j > 0 else -t)
        h.append(counter * Z + val * Z // Pi - 2)
        x.append(-j * l * B // (j * j + l * l))
        y.append(-j * j * B // (j * j + l * l))
    assert min(h) > 0
    return [v + v[-2::-1] for v in [h, x, y]]

def rightcost(a, b, n):
    """Lower bound using the squared Hilbert-Schmidt norm."""
    h, x, y = angles(a, b, n)
    L = len(x)

    # The balanced base-2**64 digits encode both autocorrelations.
    def pack(q):
        v = 0
        for w in q:
            v = (v << 64) + w
        return v
    z = sum((pack(q) * pack(q[::-1]) for q in (x, y)))
    corr = []
    for _ in range(2 * L - 1):
        v = (z + (1 << 63)) % (1 << 64) - (1 << 63)
        corr.append(v)
        z = z - v >> 64
    assert z == 0
    ips = sum((int(corr[L - 1 + i]) * U // (i * i) for i in range(1, L, 2)))
    # Include a 0.000002 L error allowance.
    hs = Z * int(corr[L - 1]) // B ** 2 - 8 * Z * U * ips // (Pi * Pi * B ** 2) + 2000 * L
    return F(1000 * sum(h) - 62 * Z * L - 438 * hs, 1000 * Z)

def med(lo, hi, st):
    mn = 100
    for a in range(lo, hi, st):
        n = a // 100 + 1 if a < 1200 else (a + 99) // 100 + 1
        cost = rightcost(a, 100, n)
        gain = cost - F((a + st) ** 2, 40000)
        assert gain > 0, (a, gain)
        if gain < mn:
            mn = gain
            at = a
    assert mn > F({20: 446, 100: 4929, 500: 5763, 1200: 10960}[lo], 100000)
    print('ok', lo, hi, st, 'minimum', float(mn), at)

def mmprod(x, y):
    return [[sum((a * b for a, b in zip(r, c))) for c in zip(*y)] for r in x]

def smallproof(a, b, n):
    """Lower bound using the trace norm and rational matrix majorants."""
    h, x, y = angles(a, b, n)
    L = len(h)

    def entry(i, j):
        k = abs(i - j)
        if k == 0:
            return Z // 2 + 30
        return [0, 1, 0, -1][k % 4] * (Z * U // (k * Pi))
    A = [[entry(i, j) * h[j] for j in range(L)] for i in range(L)]
    C = [[(-1) ** (i + j) * A[i][j] for j in range(L)] for i in range(L)]
    M = mmprod(A, C)
    # Newton identities for the characteristic polynomial.
    traces = [0]
    coef = [1]
    W = M
    for t in range(1, L + 1):
        traces.append(sum((r[i] for i, r in enumerate(W))))
        v = -sum((coef[t - j] * traces[j] for j in range(1, t + 1)))
        assert v % t == 0
        coef.append(v // t)
        W = mmprod(W, M)

    def greater(k):
        """Number of eigenvalues exceeding k squared, by real-rootedness."""
        co = coef.copy()
        z = k * k
        for m in range(L):
            for j in range(1, L - m + 1):
                co[j] += z * co[j - 1]
        s = [1 if v > 0 else -1 for v in co if v]
        return sum((x != y for x, y in zip(s, s[1:])))

    def cost(i):
        """Upper bound for the i-th largest singular value at scale Z squared."""
        l = 0
        r = 5 * Z ** 2
        while r - l > 10 ** 10:
            m = (l + r) // 2
            if greater(m) >= i:
                l = m
            else:
                r = m
        return r
    return F(sum(h) * Z - 2 * sum((cost(i) for i in range(1, L + 1))), Z ** 2)

def tiny(lo, hi, st):
    mn = 100
    for a in range(lo, hi, st):
        n = a // 100 + 2
        cost = smallproof(a, 100, n)
        gain = cost - F((a + st) ** 2, 40000)
        assert gain > 0, (a, gain)
        if gain < mn:
            mn = gain
            at = a
    assert mn > F({20: 446, 100: 4929, 500: 5763, 1200: 10960}[lo], 100000)
    print('ok', lo, hi, st, 'minimum', float(mn), at)


if __name__ == '__main__':
    # Endpoints and increments are in hundredths of a unit.
    tiny(20, 100, 1)
    tiny(100, 500, 4)
    med(500, 1200, 4)
    med(1200, 25600, 10)
