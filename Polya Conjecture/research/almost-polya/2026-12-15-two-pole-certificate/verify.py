"""Integer certificate for the pole-deleted four-circle test. Python 3.9+."""
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

S = 10**180
P = 10**13
A = 100204999                  # q at the left endpoint is A/B
B = 1658 * 10**8
E_NUM = 100205000             # E = E_NUM / 10**8
D = 30
N = 2*D + 1


def ceil_div(a, b):
    return -((-a)//b)


class Interval:
    """[lo/S, hi/S] with integer endpoints and outward rounding."""
    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi
        assert self.lo <= self.hi

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, v):
        return Interval(self.lo + v.lo, self.hi + v.hi)

    def __sub__(self, v):
        return self + (-v)

    def __mul__(self, v):
        if isinstance(v, int):
            if v < 0:
                return (-self)*(-v)
            return Interval(self.lo*v, self.hi*v)
        products = (self.lo*v.lo, self.lo*v.hi, self.hi*v.lo, self.hi*v.hi)
        return Interval(min(products)//S, ceil_div(max(products), S))

    def __truediv__(self, v):
        if isinstance(v, int):
            assert v > 0
            return Interval(self.lo//v, ceil_div(self.hi, v))
        assert v.lo > 0
        return self * Interval(S*S//v.hi, ceil_div(S*S, v.lo))

    def root(self):
        assert self.lo >= 0
        return Interval(isqrt(S*self.lo), isqrt(S*self.hi)+1)

    def rounded(self):
        # If |k| <= 1 use zero. Absolute error at most 2/P.
        k = self.lo*P//S + 1
        assert self.hi*P <= (k+1)*S
        return 0 if abs(k) <= 1 else k


one = Interval(S)


def arctan_reciprocal(x):
    assert 301*x**301 > S
    value = sum((-1)**j*(S//((2*j+1)*x**(2*j+1))) for j in range(150))
    return Interval(value-151, value+151)


pi = arctan_reciprocal(5)*16 - arctan_reciprocal(239)*4
sq2 = (one*2).root()
cos8 = [one, sq2/2, Interval(0), -sq2/2, -one, -sq2/2, Interval(0), sq2/2]
energy = one*E_NUM/10**8
sqrt_q = (Interval(A*S, (A+2)*S)/B).root()
length = pi/sqrt_q
radius = length/4 - one/100
assert length.lo > 127*S and length.hi < 128*S
assert radius.lo > 31*S and radius.hi < 32*S
assert (radius*energy.root()).lo > 3196*S//100
assert (radius*energy.root()).hi < 32*S
area = length*length - pi*radius*radius*4
assert (area*energy/(pi*4)).lo > 280*S
assert 4*B//A == 4*B//(A+2) == 6618 < 82**2
assert 1657*(A+2) < 1658*E_NUM < 1659*A
assert 1024**210*10**150 < factorial(210)**2


def bessel(u, order):
    """Return g_n = J_n(2 sqrt(u))/u**(n/2) for 0 <= n <= order."""
    assert 0 < u.lo <= u.hi < 1024*S
    g = []
    for n in [0, 1]:
        z = one
        for j in range(209, 0, -1):
            z = one - z*u/(j*(j+n))
        g.append(z + Interval(-10**30, 10**30))
    for n in range(1, order):
        g.append((g[n]*n - g[n-1])/u)
    return g


def disk_count():
    points = list(range(100, 3200, 100)) + [3196, 3200]
    samples = [bessel(one*(j*j)/40000, 32) for j in points]
    assert all(x.lo*x.hi > 0 for row in samples for x in row)
    assert all(x.lo*y.lo > 0 for x,y in zip(samples[-2], samples[-1]))
    counts = [sum(a.lo*b.lo < 0 for a,b in zip(col, col[1:]))
              for col in zip(*samples)]
    print("Disk counts for orders 0 through 32", counts, flush=True)
    assert 2*sum(counts) - counts[0] == 240


def inertia(matrix):
    """Bareiss on the upper triangle. Count negative symmetric pivots."""
    prev = 1
    negative = 0
    for k in range(N):
        cur = matrix[k][k]
        assert cur != 0
        negative += prev*cur < 0
        for i in range(k+1, N):
            for j in range(i, N):
                numerator = cur*matrix[i][j] - matrix[k][i]*matrix[k][j]
                matrix[i][j], remainder = divmod(numerator, prev)
                assert remainder == 0
        prev = cur
    return negative


def verify():
    # Freeze the nonpole sum at epsilon = -10**(-8).
    root = (one*A/B).root()
    ell = pi/root
    r = ell/4 - one/100
    t = pi/8 - root/200
    c = (pi*r*2).root()*2/ell
    blocks = [[[0]*N for _ in range(N)] for _ in range(4)]
    radial = {}
    low, count = 0, 0
    poles = []
    for a in range(1, 82):
        for b in range(1, 82):
            m = a*a + b*b
            if m > 6618:
                continue
            if m == 1658:
                poles.append((a,b))
                continue
            low += m < 1658
            count += 1
            if m not in radial:
                g = bessel(t*t*m, D)
                radial[m] = [c*g[0]]
                h = c*sq2
                for n in range(1, D+1):
                    h = h*t
                    radial[m].append(h*g[n])
            f = []
            x, y = 1, 0         # (a+ib)^n = x+iy
            for n, h in enumerate(radial[m]):
                u = cos8[(a-b+2*n)%8]
                v = cos8[(a+b+2*n)%8]
                f.append((h*(u-v)*x).rounded())
                if n:
                    f.append((h*(u+v)*(-y)).rounded())
                x, y = a*x-b*y, a*y+b*x
            w = B*P//(m*A - 1658*E_NUM)
            assert abs(w) < 1700*P
            assert len(f) == N and sum(x*x for x in f)*4 < P*P
            R = blocks[2*(a%2) + b%2]
            for i, fi in enumerate(f):
                if fi:
                    for j in range(i, N):
                        R[i][j] += w*fi*f[j]
    print("Low count, poles, retained columns, distinct m", low, poles,
          count, len(radial), flush=True)
    assert low == 1260 and poles == [(17,37), (37,17)]
    assert count == 5117 and len(radial) == 1821
    indices = []
    for R in blocks:
        for i, row in enumerate(R):
            for j in range(i, N):
                row[j] = row[j]//(P*P) + (3*P//2 if i == j else 0)
        indices.append(inertia(R))
    print("Indices in parity order 00, 01, 10, 11", indices, flush=True)
    assert indices == [6, 9, 9, 4]
    print("PASS. Exterior inclusive count at most", low + len(poles)
          - sum(indices) - 4*240)


if __name__ == "__main__":
    disk_count()
    verify()
