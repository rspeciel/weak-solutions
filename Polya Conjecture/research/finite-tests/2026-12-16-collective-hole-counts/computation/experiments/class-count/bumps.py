"""The pairwise bump estimate of problem 1 in theory/open-problems.md.

Usage: python3 bumps.py [DELTA ...]

For each slack, scans the bump families that fit in the localization
square and under the area cap, and prints the one with the largest lower
estimate 2^(n (1 - H2(H_max / n))) for the number of classes a cover must
separate. The slacks are those of version 0.1 and of the raster-free
reduction of theory/notes/0003-raster-free-reduction.md, then each DELTA
given; all but the raster-free one carry the perimeter weight of version
0.1. Floating point: an estimate, not a proof.
"""

from __future__ import annotations

import math
import sys
import tomllib
from fractions import Fraction
from itertools import product
from pathlib import Path

PARAMETERS = Path(__file__).resolve().parents[3] / "theory" / "paper" / "parameters.toml"
RASTER_FREE_C0 = Fraction(997, 1000)  # the budget of note 0003


def shape(R: float, n: int, h: float, steps: int = 64) -> tuple[float, float]:
    """The perimeter of the disk with all n bumps r = R + h cos^2(n phi / 2),
    and the area of one bump. The integrands are smooth and periodic, so
    the midpoint rule converges fast."""
    width = 2 * math.pi / n
    perimeter = area = 0.0
    for k in range(steps):
        phi = -width / 2 + (k + 0.5) * width / steps
        c, s = math.cos(n * phi / 2), math.sin(n * phi / 2)
        r, dr = R + h * c * c, -h * n * c * s
        perimeter += math.hypot(r, dr)
        area += (r * r - R * R) / 2
    return n * perimeter * width / steps, area * width / steps


def entropy(p: float) -> float:
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def estimate(delta: float, rho: float, R: float, n: int, h: float) -> tuple[float, float, float]:
    """The area of the shape with every bump, H_max, and log2 of the
    number of classes."""
    perimeter, bump = shape(R, n, h)
    area = math.pi * R * R + n * bump
    radius = 2 * (delta * area + (1 + (1 + delta) * rho) * perimeter) / bump
    return area, radius, n * (1 - entropy(radius / n)) if radius < n / 2 else 0.0


def best(delta: float, rho: float, half_side: float, area_cap: float) -> tuple[float, int, int, int]:
    """(log2 classes, R, n, h) for the best family on a grid, refined once."""
    def scan(Rs, ns, hs):
        found = (0.0, 0, 0, 0)
        for R, n, h in product(Rs, ns, hs):
            if R + h <= half_side:
                area, _, bits = estimate(delta, rho, R, n, h)
                if area <= area_cap and bits > found[0]:
                    found = (bits, R, n, h)
        return found
    _, R, n, h = scan(range(500, int(half_side), 100), range(8, 801, 8), range(20, 2001, 20))
    return scan(range(R - 100, R + 101, 10), range(max(n - 8, 1), n + 9), range(max(h - 20, 2), h + 21, 2))


def main(argv: list[str]) -> None:
    with open(PARAMETERS, "rb") as f:
        P = {k: Fraction(v["value"]) for k, v in tomllib.load(f)["parameters"].items()}
    half_side = float(P["L"]) / 2
    area_cap = 4 * math.pi * float(P["theta"] * P["J"])
    rho = 9 * math.sqrt(3) / 19 * float(P["s"])
    slacks = [("version 0.1", float(1 / P["theta"] - 1), rho),
              ("raster-free (note 0003)", float(1 / RASTER_FREE_C0 - 1), 0.0)]
    slacks += [("given", float(d), rho) for d in argv[1:]]
    print(f"Disks of radius at most L/2 = {half_side:g} and area at most A_c = {area_cap:.3g}.")
    print(f"{'slack':24} {'delta':>8} {'R':>5} {'n':>4} {'width':>6} {'height':>6} {'area':>8} {'H_max':>6}  classes")
    for name, delta, r in slacks:
        _, R, n, h = best(delta, r, half_side, area_cap)
        area, radius, bits = estimate(delta, r, R, n, h)
        print(f"{name:24} {delta:8.2e} {R:5d} {n:4d} {2 * math.pi * R / n:6.1f} {h:6d} {area:8.2e} {radius:6.1f}  "
              f"2^{bits:.1f} = 10^{bits * math.log10(2):.1f}")


if __name__ == "__main__":
    main(sys.argv)
