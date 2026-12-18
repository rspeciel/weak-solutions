"""A hole centred in a disk: the exact kill count (note 0006).

Usage:
    python3 concentric.py [r Rmin Rmax step]   # scan disk radii
    python3 concentric.py check r R ...        # independent check at given radii

kill(R) = N(disk of radius R) - N(annulus r < |x| < R), Dirichlet, at
eigenvalue 1. In angular mode n, of multiplicity 2 for n >= 1, the disk
counts the zeros of J_n in (0, R], and the annulus the zeros of
J_n(p) - (J_n(r) / Y_n(r)) Y_n(p) in (r, R]: by Sturm's theorem, growing the
outer radius past a zero brings one eigenvalue below 1. The scan prints the
range of the kill over disk radii against |H| / 4 pi, the count a hole
must remove for cutting it out not to raise 4 pi theta N - Phi.

`check` recounts both domains with second-order radial finite differences,
mode by mode, at two resolutions, and prints how close the nearest
eigenvalue comes to 1. Floating point: an estimate, not a proof.
"""

from __future__ import annotations

import math
import sys

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import jv, yv

STEP = 0.01  # grid for bracketing zeros, which are about pi apart


def zeros(f, a: float, b: float) -> np.ndarray:
    """The zeros of f in (a, b], bracketed on a grid and refined by Brent's method."""
    x = np.arange(a + 1e-9, b + 2 * STEP, STEP)
    s = np.sign(f(x))
    found = [brentq(f, x[i], x[i + 1], xtol=1e-13) for i in np.nonzero(s[:-1] * s[1:] < 0)[0]]
    return np.array([z for z in found if z <= b])


def kill_curve(r: float, radii: np.ndarray) -> np.ndarray:
    Rmax = float(np.max(radii))
    out = np.zeros(len(radii))
    for n in range(int(Rmax) + 6):
        disk = zeros(lambda p: jv(n, p), 0.0, Rmax)
        with np.errstate(all="ignore"):
            yr = yv(n, r)
            c = jv(n, r) / yr if np.isfinite(yr) else 0.0
        if abs(c) < 1e-30:
            annulus = disk[disk > r]  # the hole moves this mode by less than 1e-30
        else:
            annulus = zeros(lambda p: jv(n, p) - c * yv(n, p), r, Rmax)
        mult = 1 if n == 0 else 2
        out += mult * (np.searchsorted(disk, radii, side="right") - np.searchsorted(annulus, radii, side="right"))
    return out


def radial_count(a: float, b: float, points: int) -> tuple[int, float]:
    """Eigenvalues at most 1 of the Dirichlet Laplacian on a < |x| < b (a = 0: the disk),
    and the distance from 1 of the nearest one."""
    total, nearest = 0, math.inf
    h = (b - a) / points
    p = a + h * np.arange(1, points)
    mid = a + h * (np.arange(points) + 0.5)
    for n in range(int(b) + 3):
        # -(1/p)(p u')' + (n/p)^2 u = lam u, symmetrized with the weight p
        diag = ((mid[:-1] + mid[1:]) / (h * h) + n * n / p) / p
        off = -mid[1:-1] / (h * h) / np.sqrt(p[:-1] * p[1:])
        lam = eigh_tridiagonal(diag, off, select="v", select_range=(-1, 1.5))[0]
        total += (1 if n == 0 else 2) * int(np.sum(lam <= 1))
        if len(lam):
            nearest = min(nearest, float(np.min(np.abs(lam - 1))))
    return total, nearest


def main(argv: list[str]) -> None:
    if len(argv) > 2 and argv[1] == "check":
        r = float(argv[2])
        for R in map(float, argv[3:]):
            exact = kill_curve(r, np.array([R]))[0]
            for points in (4000, 8000):
                disk, d1 = radial_count(1e-9, R, points)
                annulus, d2 = radial_count(r, R, points)
                print(f"r={r} R={R} points={points}: kill {disk - annulus} (Bessel zeros: {exact:.0f}), "
                      f"nearest eigenvalue {min(d1, d2):.1e} from 1")
        return
    r, lo, hi, step = (float(a) for a in argv[1:5]) if len(argv) >= 5 else (5.0, 15.0, 220.0, 0.193)
    radii = np.arange(lo, hi, step)
    k = kill_curve(r, radii)
    H, P = math.pi * r * r, 2 * math.pi * r
    need = H / (4 * math.pi)
    print(f"r={r}: two-term (|H|+P)/4pi = {(H + P) / (4 * math.pi):.2f}, needed |H|/4pi = {need:.2f}, "
          f"own Dirichlet count (|H|-P)/4pi = {(H - P) / (4 * math.pi):.2f}")
    print(f"  disk radii {lo:g} to {hi:g} in steps of {step:g}: kill from {k.min():.0f} to {k.max():.0f}, "
          f"mean {k.mean():.2f}; below |H|/4pi at {np.mean(k < need) * 100:.1f}% of radii, "
          f"smallest at R = {radii[np.argmin(k)]:.3f}")


if __name__ == "__main__":
    main(sys.argv)
