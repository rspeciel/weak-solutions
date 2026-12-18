"""Optional floating-point search for the certificate, no proof claims."""
from verify_lift import GAMMA, STENCILS, tests

MATRICES = [[[tuple(map(float, terms)) for terms in row]
             for row in block] for block in STENCILS]


def dual(T, c, u):
    # Minimize the interpolation form at one ratio D/K = u.
    r = (1/c - c)/2
    E = T/(1 + T*(1 + u)/12)
    D = E*u
    weights = (1 - E/8 - D/8, (E-D)/8, D/4)
    h = [[[c*k + r*d - float(GAMMA)*T*m for k, d, m in row]
          for row in q] for q in MATRICES]
    n = len(h[0])
    a = [[sum(b[i][j]*w for b, w in zip(h, weights))
          for j in range(n)] for i in range(n)]
    for j in reversed(range(1, n)):
        if a[j][j] <= 0:
            return -100., [1]*n
        for i in range(j):
            v = a[i][j]/a[j][j]
            for k in range(j):
                a[i][k] -= v*a[j][k]
    x = [1]
    for i in range(1, n):
        x.append(-sum(v*y for v, y in zip(a[i], x))/a[i][i])
    return a[0][0], x


def fixed_metric(T, c):
    lo, hi = 0., 2.
    for _ in range(19):
        l, h = (2*lo + hi)/3, (lo + 2*hi)/3
        if dual(T, c, l)[0] < dual(T, c, h)[0]:
            lo = l
        else:
            hi = h
    return dual(T, c, (lo+hi)/2)


def optimize(T):
    lo, hi = .66, 1.2
    for _ in range(20):
        l, h = (2*lo + hi)/3, (lo + 2*hi)/3
        if fixed_metric(T, l)[0] > fixed_metric(T, h)[0]:
            lo = l
        else:
            hi = h
    c = (lo+hi)/2
    _, x = fixed_metric(T, c)
    return [round(10000*y) for y in [c] + x[1:]]


if __name__ == '__main__':
    for t in [1.4, 1.5, 1.55, 1.6, 1.65, 1.7, 1.75, 1.8, 2.4, 3.5, 6.0, 10.0]:
        p = optimize(t)
        valid = [i for i in range(130, 1301)
                 if max(tests(i/100, [v/10000 for v in p],
                              float(GAMMA), MATRICES)) < 0]
        print(t, p, (min(valid), max(valid)) if valid else None, flush=True)
