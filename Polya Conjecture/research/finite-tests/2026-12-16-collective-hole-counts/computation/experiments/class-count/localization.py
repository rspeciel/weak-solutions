"""The bump estimate as the localization square shrinks, for note 0008.

Usage: python3 localization.py [--credit c] [--mask eta] [--holes] [L ...]

bumps.py scans the disks with bumps that fit in the square of version
0.1. This scans them in a square of side L, on a grid scaled to L, in two
cases:

- the slack of version 0.1 (delta = 1/theta - 1), as if the collar
  localization could be made as cheap at side L as it is at 6830, which
  is the question of theory/conjectures/dirichlet-localization.tex;
- the Neumann localization of note 0008, raster-free (rho = 0), where
  gamma = beta (1 + 4c/L) leaves the slack delta = 1/gamma - 1, with c the
  credit per unit of free boundary (default 1; whether c = 1 suffices is
  open, theory/conjectures/mixed-polya-square.tex). The corner term
  4C/L^2 is left out. With --mask eta, the Neumann localization is used
  with masks instead (theory/conjectures/raster-domination.tex): the
  slack also pays (1 + eta)^2, and the perimeter weight of version 0.1
  is kept.

In the first case, rows with 6.48e-3 L < 4 (L below about 620) ask for a
localization loss below the heuristic floor 4/L of Dirichlet pieces, so
they are marked "below floor". The R and h grids scale with L; n runs
from 4 to 800.

With --holes it prints instead, at the Neumann slack, the interval bound
of intervals.py for its holes of radius 10 at spacing 30 in a disk of
radius L/2 - 15 (3400 at L = 6830, as there), with and without the
context-free credit. That needs numpy and scipy.

Floating point: an estimate, not a proof. It takes a few minutes per L,
or seconds with --holes.
"""

from __future__ import annotations

import math
import sys
import tomllib
from fractions import Fraction
from itertools import product

from bumps import PARAMETERS, estimate

SIDES = [500, 700, 1000, 2000, 3000, 4000, 6830]


def best(delta: float, rho: float, half_side: float, area_cap: float) -> tuple[float, int, int, int]:
    """(log2 classes, R, n, h) for the best family on a grid scaled to the
    square, refined once."""
    def scan(Rs, ns, hs):
        found = (0.0, 0, 0, 0)
        for R, n, h in product(Rs, ns, hs):
            if R + h <= half_side:
                area, _, bits = estimate(delta, rho, R, n, h)
                if area <= area_cap and bits > found[0]:
                    found = (bits, R, n, h)
        return found
    step = max(int(half_side) // 60, 5)
    hstep = max(step // 5, 2)
    _, R, n, h = scan(range(step, int(half_side), step), range(4, 801, 4), range(hstep, int(half_side), hstep))
    return scan(range(max(R - step, 1), R + step + 1, max(step // 10, 1)),
                range(max(n - 4, 1), n + 5),
                range(max(h - hstep, 2), h + hstep + 1, max(step // 50, 1)))


def holes(L: float, delta: float, rho: float) -> tuple[int, float, float]:
    """(sites, log10 leaves, log10 leaves with the context-free credit)
    for the holes of intervals.py in a disk of radius L/2 - 15, with the
    target theta = 1/(1 + delta)."""
    import intervals
    intervals.R_DISK = L / 2 - 15
    theta = 1 / (1 + delta)
    sites, envelope = intervals.hole_bits(theta, rho, 10, 30)
    _, credit = intervals.hole_bits(theta, rho, 10, 30, "credit")
    return sites, envelope * math.log10(2), credit * math.log10(2)


def main(argv: list[str]) -> None:
    with open(PARAMETERS, "rb") as f:
        P = {k: Fraction(v["value"]) for k, v in tomllib.load(f)["parameters"].items()}
    beta, theta = float(P["beta"]), float(P["theta"])
    rho = 9 * math.sqrt(3) / 19 * float(P["s"])
    args = argv[1:]
    credit, mask, hole_family = 1.0, None, False
    while args[:1] in (["--credit"], ["--mask"], ["--holes"]):
        if args[0] == "--holes":
            hole_family, args = True, args[1:]
            continue
        if args[0] == "--credit":
            credit = float(args[1])
        else:
            mask = float(args[1])
        args = args[2:]
    sides = [float(a) for a in args] or SIDES
    log10 = math.log10(2)
    if hole_family:
        print(f"Holes of radius 10 at spacing 30, Neumann localization with credit c = {credit:g}.")
        print(f"{'L':>6} {'Neumann slack':>13} {'sites':>7} {'leaves':>9} {'with credit':>12}")
        for L in sides:
            delta = 1 / (beta * (1 + 4 * credit / L) * (1 + (mask or 0.0)) ** 2) - 1
            if delta <= 0:
                print(f"{L:6g} {delta:13.2e}  none")
                continue
            sites, envelope, credited = holes(L, delta, rho if mask is not None else 0.0)
            print(f"{L:6g} {delta:13.2e} {sites:7d} {'10^%.0f' % envelope:>9} {'10^%.0f' % credited:>12}", flush=True)
        return
    print(f"Neumann localization with credit c = {credit:g}"
          + (f", with masks of loss eta = {mask:g}." if mask is not None else ", raster-free."))
    collar_factor = 1.0064847  # the localization factor of version 0.1 at L = 6830
    print(f"{'L':>6} {'ranks':>9}  {'v0.1 slack':>10} {'classes':>8}{'':>12}  {'Neumann slack':>13} {'classes':>8}")
    for L in sides:
        ranks = L * L / (4 * math.pi)
        collar = best(1 / theta - 1, rho, L / 2, 4 * math.pi * theta * ranks)[0] * log10
        factor = beta * (1 + 4 * credit / L) * (1 + (mask or 0.0)) ** 2
        delta = 1 / factor - 1
        neumann = "none"
        if delta > 0:
            weight = rho if mask is not None else 0.0
            neumann = "10^%.1f" % (best(delta, weight, L / 2, L * L)[0] * log10)
        floor = " below floor" if (collar_factor - 1) * L < 4 else ""
        print(f"{L:6g} {ranks:9.2e}  {1 / theta - 1:10.2e} {'10^%.1f' % collar:>8}{floor:>12}  "
              f"{delta:13.2e} {neumann:>8}", flush=True)


if __name__ == "__main__":
    main(sys.argv)
