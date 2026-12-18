"""Interval lower bounds for the leaves of an envelope search (problem 1).

Usage: python3 intervals.py

A count leaf of version 0.1 certifies every completion of a branch at
once: it bounds N for the envelope V, which contains every completion,
and compares 4 pi theta N with the weight Phi(H(F)) of the hull of the
mandatory cells. On a family of shapes made of independent features, each
present or absent, the members compatible with a branch form an interval
[I, U] of the Boolean lattice: I holds the features some decided cell
forces, U those no decided cell forbids. With the two-term estimate
4 pi N(1) ~ |K| - P(K), a leaf with i = |I| and u = |U| can succeed only if

    u a - i b <= B

for numbers a, b, B fixed by the family. An interval holds at most
C(u - i, j - i) of the C(m, j) members with j features, so

    leaves >= max over j of C(m, j) / max over admissible (i, u) of C(u - i, j - i).

The combinatorics is exact; the two-term estimate is the one heuristic
step. The script prints this bound for the bump family of bumps.py, for a
disk carrying round holes, for a sweep of targets, for a leaf that
credits holes as well as any context-free bound can, and for a hole rule
that may lose c eigenvalues per undecided hole. Lengths are at eigenvalue
1. Floating point: an estimate, not a proof.
"""

from __future__ import annotations

import math
import tomllib
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.special import gammaln

from bumps import RASTER_FREE_C0, shape

PARAMETERS = Path(__file__).resolve().parents[3] / "theory" / "paper" / "parameters.toml"
LOG10_2 = math.log10(2)

# The families of note 0006: a disk of radius R_DISK, holes on a
# square lattice inside it, and the bump family of problem 1.
R_DISK = 3400
BUMPS = (3030, 381, 384)  # radius, number of bumps, bump height


def log2_binomial(n: np.ndarray, k: np.ndarray) -> np.ndarray:
    return (gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)) / math.log(2)


def interval_bound(m: int, a: float, b: float, B: float, layers: int = 400) -> float:
    """log2 of the lower bound for the number of leaves, over layers j on a
    grid: intervals with u a - i b <= B and 0 <= i <= j <= u <= m."""
    best = 0.0
    for j in np.unique(np.linspace(1, m - 1, layers).astype(int)):
        i = np.arange(0, j + 1, dtype=float)
        u = np.minimum(m, np.floor((B + i * b) / a))
        ok = u >= j
        if not ok.any():
            return math.inf  # some member of layer j fails on its own
        layer = log2_binomial(np.float64(m), np.float64(j))
        best = max(best, float(layer - log2_binomial(u[ok] - i[ok], j - i[ok]).max()))
    return best


def margin(theta: float, rho: float, area: float, perimeter: float) -> float:
    """B: the margin of the base shape, (1 - theta)|D| + (theta + rho) P(D)."""
    return (1 - theta) * area + (theta + rho) * perimeter


def bump_bits(theta: float, rho: float) -> float:
    """The bump family of problem 1: an envelope holds u bumps, the weight i."""
    R, n, h = BUMPS
    perimeter, bump = shape(R, n, h)
    dp = (perimeter - 2 * math.pi * R) / n
    B = margin(theta, rho, math.pi * R * R, 2 * math.pi * R)
    return interval_bound(n, theta * (bump - dp), bump + rho * dp, B)


def lattice_sites(R: float, d: float) -> int:
    """Points of the square lattice of spacing d at distance at most R - d from the centre."""
    k = int(R // d) + 1
    g = np.arange(-k, k + 1) * d
    X, Y = np.meshgrid(g, g)
    return int(np.sum(np.hypot(X, Y) <= R - d))


def hole_bits(theta: float, rho: float, r: float, d: float,
              scheme: str = "envelope", loss: float = 0.0) -> tuple[int, float]:
    """(sites, log2 leaves) for holes of radius r at spacing d in the disk.

    envelope: undecided holes stay filled in the envelope and are lost from
        the weight, so each costs |h| - rho P_h; a forced hole removes
        theta (|h| + P_h) from the count.
    credit: a forced hole is credited exactly, an undecided one with its own
        Dirichlet count (|h| - P_h) / 4 pi, the best context-free credit.
    lossy: a rule saying a hole removes at least |h| / (4 pi theta) - loss
        eigenvalues in every context, so an undecided hole costs 4 pi theta loss.
    """
    m = lattice_sites(R_DISK, d)
    H, PH = math.pi * r * r, 2 * math.pi * r
    B = margin(theta, rho, math.pi * R_DISK**2, 2 * math.pi * R_DISK)
    gain = theta * (H + PH) - H + rho * PH  # what a forced hole adds to the margin
    if scheme == "envelope":
        a, b = H - rho * PH, theta * (H + PH)
    elif scheme == "credit":
        a = (1 - theta) * H + (theta - rho) * PH
        b = a + gain
    elif scheme == "lossy":
        a = 4 * math.pi * theta * loss
        b = a + gain
    else:
        raise ValueError(scheme)
    return m, interval_bound(m, a, b, B, layers=200 if scheme != "envelope" else 400)


def main() -> None:
    with open(PARAMETERS, "rb") as f:
        P = {k: Fraction(v["value"]) for k, v in tomllib.load(f)["parameters"].items()}
    area_cap = 4 * math.pi * float(P["theta"] * P["J"])
    if not (R_DISK <= float(P["L"]) / 2 and math.pi * R_DISK**2 < area_cap):
        raise SystemExit("the disk must fit in the localization square and under the area cap")
    v01 = ("v0.1", float(P["theta"]), 9 * math.sqrt(3) / 19 * float(P["s"]))
    targets = [v01, ("raster-free", float(RASTER_FREE_C0), 0.0), ("theta=1", 1.0, 0.0),
               ("theta=0.99", 0.99, 0.0), ("theta=0.95", 0.95, 0.0), ("theta=0.9", 0.9, 0.0)]

    R, n, h = BUMPS
    print(f"Bumps (R={R}, n={n}, height {h}): log10 leaves")
    print("  " + "  ".join(f"{name}={bump_bits(th, rho) * LOG10_2:.1f}" for name, th, rho in targets))

    print(f"Holes in a disk of radius {R_DISK} (area {math.pi * R_DISK**2:.3g}, "
          f"A_c = {area_cap:.3g}): log10 leaves")
    for r, d in ((5, 15), (10, 30), (20, 60), (40, 120)):
        row = [f"{name}={hole_bits(th, rho, r, d)[1] * LOG10_2:.0f}" for name, th, rho in targets]
        print(f"  r={r:3} d={d:4} m={lattice_sites(R_DISK, d):6}  " + "  ".join(row))

    thetas = (v01[1], 0.95, 0.9, 0.8, 0.7, 0.6)
    print("Holes of radius 10, envelope leaves, bits per site, by spacing and theta (no perimeter weight)")
    print("  " + " " * 24 + "".join(f"{th:>9.4g}" for th in thetas))
    for d in (25, 30, 40, 60):
        row = []
        for th in thetas:
            m, bits = hole_bits(th, 0.0, 10, d)
            row.append(f"{bits / m:9.2f}")
        print(f"  d={d:3} hole fraction {math.pi * 100 / d**2:.2f}" + "".join(row))

    _, th, rho = v01
    print("v0.1, holes of radius 10 at spacing 30: log10 leaves by scheme")
    for scheme in ("envelope", "credit"):
        m, bits = hole_bits(th, rho, 10, 30, scheme)
        print(f"  {scheme:9} {bits * LOG10_2:8.0f}  ({bits / m:.2f} bits per site)")
    for c in (1, 0.5, 0.25, 0.1, 0.03):
        m, bits = hole_bits(th, rho, 10, 30, "lossy", c)
        print(f"  lossy rule, c = {c:<4} {bits * LOG10_2:8.0f}")


if __name__ == "__main__":
    main()
