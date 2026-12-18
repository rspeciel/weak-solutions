"""Integer certificate for four centered square holes near multiple poles.

Each interval is covered by bracketing at its left endpoint and charging
area at the right endpoint. All fixed-point quantities use denominator P.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import isqrt

P = 10**12
PI = 3141592653589
DELTA = P // 1000
ROBIN = [0, 100, 200, 300, 50, 150, 250, 350, 400, 450, 500, 600, 700, 800,
         900, 1000] + list(range(25, 1000, 50))


def check_pi():
    # Machin's identity, alternating series (16 terms then 17).
    def bounds(k):
        lo = sum(Fraction((-1)**i, (2*i + 1)*k**(2*i + 1)) for i in range(16))
        return lo, lo + Fraction(1, 33*k**33)
    a, b = bounds(5)
    c, d = bounds(239)
    if not PI < P*(16*a - 4*d) < P*(16*b - 4*c) < PI+1:
        raise ArithmeticError("pi")


def root(num, den=1):
    return isqrt((num*P*P)//den)


def levels(M):
    return [(i, j) for i in range(1, isqrt(M)+1)
            for j in [isqrt(M-i*i)] if i*i+j*j == M and j > 0]


def square(r):
    return sum(isqrt(r*r-i*i*P*P)//P for i in range(1, r//P+1))


def atan(x):
    """Enclose P atan(x/P) for integer x >= 0."""
    if x > P:
        lo, hi = atan(P*P//x)
        return PI//2-hi-2, (PI+2)//2-lo+1
    if x > P//2:
        lo, hi = atan((P-x)*P//(P+x))
        return PI//4-hi-2, (PI+4)//4-lo+1
    v, t = 0, x
    for i in range(19):
        v += (-1)**i * (t//(2*i+1))
        t = t*x*x//(P*P)
    return v-100, v+100


@lru_cache(8192)
def angle(x, b):
    """Enclose P atan(x/b)/pi. At b=0 use the right limit."""
    if b == 0:
        return P//2, P//2
    lo, hi = atan(x*P//b)
    return lo*P//(PI+1), (hi+1)*P//PI+1


def horizontal(R, L, b, k):
    count = 0
    for i in range(1, R//P+1):
        x = root(R*R-i*i*P*P, R*R)+1
        count += (L*x//P + k*angle(x, b)[1])//P
    return count


def vertical(W, A, b):
    count = 0
    if A <= 2:
        raise ArithmeticError("empty lower interval for vertical length")
    i = 0
    while True:
        i += 1
        d = W*W-i*i*P*P
        if d > 0:
            x = root(d, W*W)
            count += (A*(x+1)//P + 2*P - 2*angle(x, b)[0])//P
        else:
            # No evanescent mode if u^2 > b^2 + 4/(9 length^2).
            if (-d*P*P-b*b*W*W)*9*(A-2)**2 > 4*P**4*W*W:
                return count
            count += int(b > 0 or d == 0)
            count += int(b > 0 and -d*P*P <= b*b*W*W)


def cuts(R, left):
    A = R*left//(2*P)+1
    w = R*(P-left)//(2*P)+1
    t = w//2+1
    for j in ROBIN:
        b = j*P//1000
        yield (horizontal(R, w, b, 2) + 2*horizontal(R, t, b, 1)
               + 2*vertical(w, A, b) + 4*vertical(t, A, b))


def sinpi(x):
    x = x % (2*P)
    if x > P:
        return -sinpi(x-P)
    if x > P//2:
        return sinpi(P-x)
    z = x*PI//P
    t = v = z
    for i in range(1, 14):
        t = t*z*z//(P*P*2*i*(2*i+1))
        v += (-1)**i*t
    return v


def positive_lower(T):
    """Positive pivot count via exact fraction-free symmetric elimination."""
    ans, prev = 0, 1
    for i in range(len(T)):
        pivot = T[i][i]
        if not pivot:
            return ans
        ans += int(pivot*prev > 0)
        for j in range(i+1, len(T)):
            for k in range(i+1, len(T)):
                T[j][k], rem = divmod(T[j][k]*pivot-T[j][i]*T[i][k], prev)
                if rem:
                    raise ArithmeticError("nonexact elimination")
        prev = pivot
    return ans


def loss(M, left):
    pairs = levels(M)
    if len(pairs) > 8:
        raise ArithmeticError("Gram matrix exceeds verified size")
    a, b = (P-left)//4, (P+left)//4

    def integral(n):
        if not n:
            return b-a
        return (sinpi(n*b)-sinpi(n*a))*P//(PI*n)

    def gram(m, n, r, s):
        if (m+r) % 2 or (n+s) % 2:
            return 0
        disc = sinpi(m*a)*sinpi(r*a)+sinpi(m*b)*sinpi(r*b)
        return 8*disc*(integral(n-s)-integral(n+s))//(P*P)

    T = [[gram(m,n,r,s)+gram(n,m,s,r) for r,s in pairs] for m,n in pairs]
    cost = (P*18*(isqrt(M)+1)*DELTA)//(P-DELTA)+1+10**6
    for i in range(len(T)):
        T[i][i] -= cost
    return positive_lower(T)


def verify(M):
    R = root(M*P+DELTA, P)+1
    ambient = square(R)
    stats = Counter()

    def walk(left, right):
        cap = (PI*(M*P-DELTA)*(P*P-right*right)*4999-1)//(20000*P**4)
        N = ambient-4*square((R-1)*left//(2*P))
        if N <= cap:
            stats["filling"] += 1
            return
        if left > 0 and right-left <= P//8:
            for j, B in enumerate(cuts(R, left)):
                if B <= cap or (right == P and B == 0):
                    stats["Robin" if j else "Neumann"] += 1
                    return
            if N-loss(M, left) <= cap:
                stats["pole"] += 1
                return
        if right-left <= P//16384:
            raise ArithmeticError(("uncovered", M, left, right))
        mid = (left+right)//2
        walk(left, mid)
        walk(mid, right)

    walk(0, P)
    print(M, len(levels(M)), dict(stats), flush=True)
    return stats


if __name__ == "__main__":
    check_pi()
    total = Counter()
    for M in range(2, 1701):
        if len(levels(M)) >= 6:
            total.update(verify(M))
    print("Covered", sum(total.values()), "intervals", dict(total))
