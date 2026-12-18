"""The bump estimate when a certificate may also cut, for note 0007.

Usage: python3 cuts.py [--staircase f] [DELTA ...]

bumps.py estimates how many classes a cover must separate when every
certificate is monotone: two shapes covered by one certificate give a
union that it also covers. A Neumann cut along the base of each bump
(theory/notes/0007-cut-factorization.md) escapes that argument: the count
splits into a core term and one term per cut bump.

Same disks with n bumps of height h as bumps.py, same two-term Weyl
heuristic 4 pi N = area - Dirichlet length + free length. A class fixes a
set P of bumps present, left uncut in the core, and a set T of bumps not
forbidden, and cuts the bases of T - P. A cut costs the core unit =
theta (w + c), with w the base width and c = f w the length of the cut
(f = STAIRCASE = 4/pi for staircases on a square grid, 1 for straight
cuts); a present cut bump releases m in its own piece, and a present
uncut bump releases uncut = m + theta (c - w) in the core. M0 is the
margin of the bare disk. Two models of what one class covers:

- box: what the excess theorem of note 0007 gives on a branch of the
  search. A free bump may be absent, so its piece earns nothing, and the
  class covers every pattern S with P <= S <= T once
  (unit + max(0, -m)) |T - P| <= M0 + uncut |P|.
- member: a stronger certificate, not available in the search as it
  stands, that credits every cut bump present in each member: it covers
  a pattern S with P <= S <= T when
  unit |T - P| <= M0 + uncut |P| + m |S - P|.

For each level k (patterns with k bumps) a cover needs at least C(n, k)
classes over the most patterns of size k that one class covers, so at
least the largest of these over k; one class spans many levels, so they
do not add up. The class P = S, T = S is always admissible, since uncut
> 0. The script prints, for the family whose better strategy is worst,
the plain estimate and the estimate with cuts, in both models, and the
estimates for the family of bumps.py. The better strategy is taken per
family, not per level. Floating point: an estimate, not a proof. It
needs numpy (make setup) and takes a few minutes per slack.
"""

from __future__ import annotations

import math
import sys
import tomllib
from fractions import Fraction
from itertools import product

import numpy as np

from bumps import PARAMETERS, estimate, shape

# A cut runs along the lines of a square grid, so it approximates the base
# of a bump by a staircase, longer than the base by 4/pi on average over
# directions.
STAIRCASE = 4 / math.pi

LOG2 = math.log(2)
LGAMMA = np.array([math.lgamma(i + 1) for i in range(4000)]) / LOG2  # log2 i!


def log2_binomial(n, k):
    """log2 C(n, k) for integer arrays with 0 <= k <= n."""
    return LGAMMA[n] - LGAMMA[k] - LGAMMA[n - k]


def margins(delta: float, rho: float, R: float, n: int, h: float,
            staircase: float) -> tuple[float, float, float, float]:
    """(unit, M0, m, uncut) for one family. The weight of a base is charged
    to the core, so a present bump adds rho (top - w) to its own piece."""
    theta = 1 / (1 + delta)
    perimeter, bump = shape(R, n, h)
    w = 2 * math.pi * R / n
    cut = staircase * w
    top = perimeter / n
    unit = theta * (w + cut)
    disk_margin = (1 - theta) * math.pi * R * R + (theta + rho) * 2 * math.pi * R
    m = bump + rho * (top - w) - theta * (bump - top + cut)
    uncut = bump + rho * (top - w) - theta * (bump - top + w)
    return unit, disk_margin, m, uncut


def classes(n: int, unit: float, M0: float, m: float, uncut: float,
            box: bool, stride: int = 1) -> float:
    """log2 of the classes needed with cuts, in the box or member model.
    With stride > 1 only every stride-th |P| is tried, which gives an upper
    bound, several times faster."""
    k = np.arange(n + 1)[None, :]
    p = np.arange(0, n + 1, stride)[:, None]
    j = k - p                                               # |S - P|
    if box:  # the same room at every level
        room = np.broadcast_to((M0 + uncut * p) / (unit + max(0.0, -m)), j.shape)
    else:
        room = (M0 + uncut * p + m * j) / unit
    free = np.minimum(np.floor(room), n - p)                # largest |T - P|
    ok = (j >= 0) & (j <= free)
    covered = log2_binomial(np.where(ok, free, 0).astype(int), np.where(ok, j, 0))
    best = np.where(ok, covered, -np.inf).max(axis=0)
    level = log2_binomial(n, k[0])
    return float(np.where(np.isfinite(best), level - best, level).max())


def worst(delta: float, rho: float, half_side: float, area_cap: float, staircase: float, box: bool):
    """(bits, plain bits, R, n, h) for the family whose better strategy is
    worst, on a grid refined once around the maximum. The better strategy
    never needs more than the plain estimate, so families are tried by
    decreasing plain estimate, the scan stops once the plain estimate
    falls below the worst found, and a strided bound skips a family that
    cannot beat it."""
    def scan(Rs, ns, hs, found):
        plain = []
        for R, n, h in product(Rs, ns, hs):
            if R + h > half_side or R < 1 or n < 1 or h < 1:
                continue
            area, _, bits = estimate(delta, rho, R, n, h)
            if area <= area_cap:
                plain.append((bits, R, n, h))
        for bits, R, n, h in sorted(plain, reverse=True):
            if bits <= found[0]:
                break
            margin = margins(delta, rho, R, n, h, staircase)
            if classes(n, *margin, box, stride=8) <= found[0]:
                continue
            cut = classes(n, *margin, box)
            if min(bits, cut) > found[0]:
                found = (min(bits, cut), bits, R, n, h)
        return found
    found = scan(range(100, int(half_side), 100), range(8, 801, 8), range(4, 2001, 8), (0.0, 0.0, 0, 0, 0))
    _, _, R, n, h = found
    return scan(range(R - 100, R + 101, 10), range(max(n - 8, 1), n + 9), range(max(h - 8, 1), h + 9), found)


def main(argv: list[str]) -> None:
    args = argv[1:]
    staircase = STAIRCASE
    if args[:1] == ["--staircase"]:
        staircase, args = float(args[1]), args[2:]
    with open(PARAMETERS, "rb") as f:
        P = {k: Fraction(v["value"]) for k, v in tomllib.load(f)["parameters"].items()}
    half_side = float(P["L"]) / 2
    area_cap = 4 * math.pi * float(P["theta"] * P["J"])
    rho = 9 * math.sqrt(3) / 19 * float(P["s"])
    deltas = [float(1 / P["theta"] - 1)] + [float(d) for d in args]
    log10 = math.log10(2)
    print(f"Cuts {staircase:.3f} times as long as the bases.")
    print(f"{'delta':>8} {'model':>6} {'R':>5} {'n':>4} {'width':>6} {'height':>6}  {'plain':>8}  with cuts")
    for delta in deltas:
        for box in (True, False):
            bits, plain, R, n, h = worst(delta, rho, half_side, area_cap, staircase, box)
            print(f"{delta:8.2e} {'box' if box else 'member':>6} {R:5d} {n:4d} {2 * math.pi * R / n:6.1f} {h:6d}  "
                  f"{'10^%.1f' % (plain * log10):>8}  10^{bits * log10:.1f}", flush=True)
        _, _, tall = estimate(delta, rho, 3030, 381, 384)
        margin = margins(delta, rho, 3030, 381, 384, staircase)
        box, member = classes(381, *margin, True), classes(381, *margin, False)
        print(f"{'':8} the family of bumps.py (R 3030, n 381, h 384): 10^{tall * log10:.1f} plain, "
              f"10^{box * log10:.1f} box, 10^{member * log10:.1f} member", flush=True)


if __name__ == "__main__":
    main(sys.argv)
