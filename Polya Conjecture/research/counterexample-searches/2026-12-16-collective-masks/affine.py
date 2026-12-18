"""Unit-mesh affine hats. Run with Python 3.12, NumPy 2.3.5."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
import math
import numpy as np


def box(n):
    return frozenset((x, y) for x in range(n) for y in range(n))


def tri(x, y, d=0):
    return frozenset(((x, y), (x + 1 - d, y + d), (x + 1, y + 1)))


def stars(J):
    return {(x - a, y - b, d) for x, y in J for d in (0, 1)
            for a, b in tri(0, 0, d)}


def forms(J):
    V = np.array(sorted(J))
    D = V[:, None] - V
    axial = np.abs(D).sum(axis=-1) == 1
    diag = (D[..., 0] == D[..., 1]) & (np.abs(D[..., 0]) == 1)
    I = np.eye(len(J), dtype=int)
    return 4 * I - axial, 6 * I + (axial | diag)


def direct(J, T):
    """Exact leading determinant signs, positive scale 12*den(T)."""
    p, q = T.numerator, T.denominator
    K, M = forms(J)
    H = (12 * q * K - p * M).tolist()
    old, neg = 1, 0
    for i, row in enumerate(H):
        new = row[i]
        assert new
        neg += (new * old < 0)
        for j in range(i + 1, len(J)):
            w = H[j]
            for k in range(j, len(J)):
                w[k], rem = divmod(new * w[k] - row[j] * row[k], old)
                assert not rem
        old = new
    return neg


def spectrum(J):
    K, M = forms(J)
    U = np.linalg.inv(np.linalg.cholesky(M / 12))
    return np.linalg.eigvalsh(U @ K @ U.T)


def best(e, a):
    r = (4 * math.pi / a) * (np.arange(1, len(e) + 1) / e)
    b = int(np.argmax(r))
    return b + 1, round(float(r[b]), 10)


def summarize(J):
    return len(J), len(stars(J)), best(spectrum(J), len(stars(J)) / 2)


def first():
    J, S = box(6), tri(1, 1)
    R = {(5 - x, 5 - y) for x, y in S}
    masks = [J, J-S, J-R, J-S-R]
    assert [len(stars(A)) for A in masks] == [96, 95, 95, 94]
    for T, check in [(F(1,2), [1,0,0,0]), (F(7,10), [1,1,1,0])]:
        data = [direct(m, T) for m in masks]
        assert data == check
        print(6, T, data)


def second():
    n = 8
    J = box(n)
    tris = [(x, y, d) for x in range(1,n-2) for y in range(1,n-2)
            for d in range(2)]
    E = {None: spectrum(J)}
    for s in tris:
        E[s] = spectrum(J - tri(*s))
    low = F(27,100)
    assert direct(J,low)==1
    assert all(direct(J-tri(*s),low)==0 for s in tris)
    lower = {s: F(math.ceil(1e6*E[s][0]),10**6) for s in tris}
    assert direct(J,max(lower.values()))==1 and min(lower.values())>low
    assert all(direct(J-tri(*s),lower[s])==1 for s in tris)
    D = Counter()
    margin = 100.0
    mx = {}
    examples = {}
    for s, u in combinations(tris, 2):
        S, U = tri(*s), tri(*u)
        masks = [J, J-S, J-U, J-S-U]
        areas = [len(stars(A)) for A in masks]
        z = min((x-a)**2+(y-b)**2 for x, y in S for a, b in U)
        tag = 'overlap' if z==0 else 'near' if z<4 else 'apart'
        e = [E[None], E[s], E[u], spectrum(masks[-1])]
        Tplus = max(lower[s], lower[u])
        assert direct(masks[-1], Tplus)==0
        margin = min(margin, float(e[-1][0]) - float(Tplus))
        k, r = best(e[-1], areas[-1]/2)
        if tag not in mx or r > mx[tag][0] + 1e-10:
            mx[tag] = (r, k, s, u, areas[-1])
        ticks = np.unique(np.rint(np.concatenate([v[:6] for v in e]) * 10000).astype(int))
        signs = set()
        for lo, hi in zip(ticks, ticks[1:]):
            if hi-lo<8: continue
            T = F(int(lo+hi), 20000)
            a,b,c,d = counts = [int(np.searchsorted(v,float(T))) for v in e]
            sign = int(np.sign(b+c-a-d))
            signs.add(sign)
            # Compare the two interaction signs under exactly additive savings,
            # selecting the widest gap with at most six occupied host modes.
            key = tag, sign
            if (tag!='overlap' and sign and areas[-1]==158 and a<=6
                    and (key not in examples or hi-lo>examples[key][0])):
                examples[key] = (hi-lo, s, u, T, masks, counts)
        D[tag, tuple(sorted(signs))] += 1
    print('first brackets', low, min(lower.values()),max(lower.values()),'smallest gap estimate',round(margin,9))
    print('8 host', summarize(J), 'pairs', sum(D.values()))
    print('signs', sorted(D.items()))
    print('best pair masks', sorted(mx.items()))
    for key, (_, s, u, T, masks, counts) in sorted(examples.items()):
        assert counts == [direct(m, T) for m in masks]
        print('exact', key, s, u, T, counts, [summarize(m) for m in masks])
    S, U, B = tri(1, 1), tri(5, 5, 1), tri(3, 3)
    R = J-S-U-B
    T = F(3,5)
    for m in (J-S-U, R, R|S, R|tri(-1,2,1)):
        print('exchange', T, direct(m, T), summarize(m))


if __name__ == '__main__':
    first()
    second()
