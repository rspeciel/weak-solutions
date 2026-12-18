"""Deterministic masks, full integer pencils and exact score checks."""
from fractions import Fraction as Q
from functools import lru_cache


def square(n):
    return frozenset((x, y) for x in range(n) for y in range(n))


def triangle(x, y):
    return frozenset(((x, y), (x+1, y), (x+1, y+1)))


def count_triangles(mask):
    triangles = set()
    for x, y in mask:
        for a in (x-1, x):
            for b in (y-1, y):
                for corner in ((a+1, b), (a, b+1)):
                    simplex = ((a, b), corner, (a+1, b+1))
                    if (x, y) in simplex:
                        triangles.add(simplex)
    return len(triangles)


S = triangle(1, 1)
R6 = frozenset((5-x, 5-y) for x, y in S)
B = triangle(3, 1)
C = triangle(5, 5)
D = triangle(4, 3)
F = triangle(1, 3)
H = triangle(8, 3)
P = triangle(3, 2)
MASKS = {}
for key, mask in (("6", square(6)), ("8", square(8))):
    MASKS[key] = mask
    MASKS[key+"S"] = mask - S
    for name, tr in ([("R", R6)] if key == "6" else
                     [("B", B), ("C", C), ("D", D), ("F", F)]):
        MASKS[key+name] = mask - tr
        MASKS[key+"S"+name] = mask - S - tr
MASKS["8SC+H"] = MASKS["8SC"] | H
MASKS["8SCB"] = MASKS["8SC"] - B
MASKS["8SCBP"] = MASKS["8SCB"] - P


@lru_cache(None)
def count(key, T):
    """Strict inertia by integer symmetric elimination on each full pencil."""
    p, q = T.numerator, T.denominator
    nodes = sorted(MASKS[key])
    n = len(nodes)

    def entry(x, y):
        i, j = x[0]-y[0], x[1]-y[1]
        if (i, j) == (0, 0):
            return 48*q - 6*p
        if abs(i) + abs(j) == 1:
            return -12*q - p
        if (i, j) in [(1, 1), (-1, -1)]:
            return -p
        return 0

    a = [[entry(x, y) for y in nodes] for x in nodes]
    prev, neg = 1, 0
    for i in range(n):
        pivot = a[i][i]
        if not pivot:
            raise ArithmeticError(("zero pivot", key, T, i))
        neg += int(pivot*prev < 0)
        for j in range(i+1, n):
            for k in range(j, n):
                a[j][k], rem = divmod(a[j][k]*pivot - a[i][j]*a[i][k], prev)
                if rem:
                    raise ArithmeticError("non-exact division")
        prev = pivot
    return neg


# (number of triangles, unique maximizing rank, floor(10^4 * score)).
SCORES = {
    "6":     (96, 3, 6839),     "6S":    (95, 10, 5397),
    "6R":    (95, 10, 5397),    "6SR":   (94, 9, 5209),
    "8":     (160, 3, 7137),    "8S":    (159, 7, 5963),
    "8B":    (159, 6, 5876),    "8SB":   (158, 18, 5558),
    "8C":    (159, 7, 5963),    "8SC":   (158, 15, 5715),
    "8D":    (159, 12, 6009),   "8SD":   (158, 11, 5644),
    "8F":    (159, 6, 6023),    "8SF":   (158, 12, 5620),
    "8SC+H": (168, 16, 5683),   "8SCB":  (157, 14, 5498),
    "8SCBP": (153, 14, 5327),
}


def check(condition):
    if not condition:
        raise ArithmeticError("check failed")


def check_interactions():
    rows = [
        ("6", "R", 50, (1, 0, 0, 0)), ("6", "R", 70, (1, 1, 1, 0)),
        ("8", "B", 26, (1, 0, 0, 0)), ("8", "B", 36, (1, 1, 1, 0)),
        ("8", "B", 138, (6, 4, 4, 4)),
        ("8", "C", 26, (1, 0, 0, 0)), ("8", "C", 32, (1, 1, 1, 0)),
        ("8", "C", 131, (4, 4, 4, 2)), ("8", "C", 138, (6, 4, 4, 4)),
        ("8", "D", 26, (1, 0, 0, 0)), ("8", "D", 43, (1, 1, 1, 0)),
        ("8", "F", 26, (1, 0, 0, 0)), ("8", "F", 38, (1, 1, 1, 0)),
        ("8", "F", 140, (6, 4, 4, 4)),
    ]
    for box, other, p, expected in rows:
        names = [box, box+"S", box+other, box+"S"+other]
        data = tuple(count(x, Q(p, 100)) for x in names)
        check(data == expected)
        print(box, other, p, data, "defect", data[1]+data[2]-data[0]-data[3])
    for name, expected in (("8SC+H", (2, 4)), ("8SCB", (2, 4)),
                           ("8SCBP", (2, 3)), ("8S", (4, 4))):
        data = tuple(count(name, Q(p, 100)) for p in (131, 138))
        check(data == expected)
        print(name, data)


def atan_partial(x, n):
    return sum((-1)**i * x**(2*i+1)/(2*i+1) for i in range(n))


def check_scores():
    lo = Q(31415926, 10**7)
    hi = Q(31415927, 10**7)
    check(lo < 16*atan_partial(Q(1, 5), 8) - 4*atan_partial(Q(1, 239), 9))
    check(hi > 16*atan_partial(Q(1, 5), 9) - 4*atan_partial(Q(1, 239), 8))
    check(MASKS.keys() == SCORES.keys())
    for key, (nt, k, s) in SCORES.items():
        check(count_triangles(MASKS[key]) == nt)
        check(1 <= k <= len(MASKS[key]))
        check(count(key, 80000*lo*k/(nt*s)) >= k)
        check(count(key, 80000*hi*k/(nt*(s+1))) < k)
        # For j != k, show score(j) < s/10000. If the count at the
        # tested energy for j is b < j, all ranks in (b,j] pass.
        for j, last in ((len(MASKS[key]), k), (k-1, 0)):
            while j > last:
                b = count(key, 80000*hi*j/(nt*s))
                check(last <= b < j)
                j = b
        print(key, nt, k, s, flush=True)


if __name__ == "__main__":
    check_interactions()
    check_scores()
    print("PASS", count.cache_info().misses, "integer pencils")
