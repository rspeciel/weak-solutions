"""Finite-difference checks of what a hole does to the spectrum (note 0006).

Usage:
    python3 spectra.py kill [L h r ...]               # centred holes in a square
    python3 spectra.py contexts [side h r w trials seed]
    python3 spectra.py supermodular [side h trials seed]

Five-point Dirichlet Laplacian on the cells of a square grid of step h.
N(E), the number of eigenvalues at most E, is read off by Sylvester's law
of inertia: the number of negative pivots of a sparse symmetric LU
factorization of A - E I. `kill` first checks the method against the
exact five-point spectrum of the square.

kill: kill(H; K) = N(K) - N(K minus H) for a centred round hole of radius
    r in a square of side L, averaged over energies in [0.9, 1.1], against
    the two-term value (|H| + P(H)) / 4 pi, the |H| / 4 pi a weight needs,
    and the hole's own Dirichlet count (|H| - P(H)) / 4 pi.
contexts: kill(H; K) for random contexts K around the collar H_w, the disk
    of radius r + w, against kill(H; H_w) and the two-term value.
    Supermodularity of N would give kill(H; K) >= kill(H; H_w).
supermodular: N(A u B) + N(A n B) - N(A) - N(B) for random domains.

Floating point: an estimate, not a proof.
"""

from __future__ import annotations

import math
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla


def laplacian(mask: np.ndarray, h: float) -> sp.csc_matrix:
    """Dirichlet five-point Laplacian on the True cells of a boolean grid."""
    idx = -np.ones(mask.shape, dtype=np.int64)
    idx[mask] = np.arange(mask.sum())
    ii, jj = np.nonzero(mask)
    me = idx[ii, jj]
    rows, cols, vals = [me], [me], [np.full(len(me), 4.0)]
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a, b = ii + di, jj + dj
        ok = (a >= 0) & (a < mask.shape[0]) & (b >= 0) & (b < mask.shape[1])
        nb = idx[a[ok], b[ok]]
        keep = nb >= 0
        rows.append(me[ok][keep])
        cols.append(nb[keep])
        vals.append(np.full(int(keep.sum()), -1.0))
    n = len(me)
    A = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    return A / h**2


def count(mask: np.ndarray, h: float, E: float) -> int:
    """Number of eigenvalues at most E of the Laplacian on mask (E not an eigenvalue)."""
    if not mask.any():
        return 0
    A = laplacian(mask, h)
    lu = spla.splu((A - E * sp.identity(A.shape[0], format="csc")).tocsc(), permc_spec="MMD_AT_PLUS_A",
                   diag_pivot_thresh=0.0, options={"SymmetricMode": True})
    return int(np.sum(lu.U.diagonal() < 0))


def centred_grid(side: float, h: float) -> tuple[np.ndarray, np.ndarray]:
    m = int(round(side / h)) - 1
    x = (np.arange(m) + 1) * h - side / 2
    return np.meshgrid(x, x, indexing="ij")


def two_term(E: float, area: float, perimeter: float) -> float:
    return (E * area + math.sqrt(E) * perimeter) / (4 * math.pi)


def kill(L: float, h: float, radii: list[float]) -> None:
    energies = [0.9 + 0.01 * k for k in range(21)]
    X, Y = centred_grid(L, h)
    full = np.ones(X.shape, dtype=bool)
    n0 = [count(full, h, E) for E in energies]
    s2 = (4 / h**2) * np.sin(np.arange(1, X.shape[0] + 1) * math.pi / (2 * (X.shape[0] + 1)))**2
    exact = [int(np.sum(s2[:, None] + s2[None, :] <= E)) for E in energies]
    if n0 != exact:
        raise SystemExit(f"inertia counts {n0} differ from the exact square spectrum {exact}")
    print(f"Square of side {L}, step {h}: counts match the exact grid spectrum at {len(energies)} energies, "
          f"N(1) = {n0[10]}")
    print(f"{'r':>5} {'kill':>7} {'two-term':>9} {'|H|/4pi':>8} {'own count':>10}")
    for r in radii:
        holed = X**2 + Y**2 > r * r
        kills = [a - count(holed, h, E) for a, E in zip(n0, energies)]
        H, P = math.pi * r * r, 2 * math.pi * r
        two = np.mean([two_term(E, H, P) for E in energies])
        need = np.mean([E * H / (4 * math.pi) for E in energies])
        own = np.mean([two_term(E, H, -P) for E in energies])
        print(f"{r:5.1f} {np.mean(kills):7.2f} {two:9.2f} {need:8.2f} {own:10.2f}")


def random_union(rng: np.random.Generator, X: np.ndarray, Y: np.ndarray, k: int,
                 rmin: float, rmax: float, margin: float) -> np.ndarray:
    mask = np.zeros(X.shape, dtype=bool)
    for _ in range(k):
        cx, cy = rng.uniform(X.min() + margin, X.max() - margin, 2)
        rr = rng.uniform(rmin, rmax)
        mask |= (X - cx)**2 + (Y - cy)**2 < rr * rr
    return mask


def contexts(side: float, h: float, r: float, w: float, trials: int, seed: int) -> None:
    rng = np.random.default_rng(seed)
    X, Y = centred_grid(side, h)
    R2 = X**2 + Y**2
    hole, collar = R2 < r * r, R2 < (r + w)**2
    rows = []
    for _ in range(trials):
        K = collar | random_union(rng, X, Y, 5, 3, side / 3, 4)
        E = rng.uniform(0.85, 1.15)
        k_context = count(K, h, E) - count(K & ~hole, h, E)
        k_collar = count(collar, h, E) - count(collar & ~hole, h, E)
        rows.append((k_context - k_collar, k_context, two_term(E, math.pi * r * r, 2 * math.pi * r)))
    a = np.array(rows)
    vals, cnt = np.unique(a[:, 0].astype(int), return_counts=True)
    print(f"r={r} w={w}, {trials} contexts: kill(H; K) - kill(H; H_w) from {a[:, 0].min():.0f} to {a[:, 0].max():.0f}, "
          f"distribution {dict(zip(vals.tolist(), cnt.tolist()))}")
    print(f"  kill(H; K) - two-term from {(a[:, 1] - a[:, 2]).min():.2f} to {(a[:, 1] - a[:, 2]).max():.2f}")


def supermodular(side: float, h: float, trials: int, seed: int) -> None:
    rng = np.random.default_rng(seed)
    X, Y = centred_grid(side, h)
    defects = []
    for _ in range(trials):
        A = random_union(rng, X, Y, 4, 2.0, side / 4, side / 4)
        B = random_union(rng, X, Y, 4, 2.0, side / 4, side / 4)
        E = rng.uniform(0.8, 1.2)
        defects.append(count(A | B, h, E) + count(A & B, h, E) - count(A, h, E) - count(B, h, E))
    vals, cnt = np.unique(defects, return_counts=True)
    print(f"side={side} h={h}, {trials} pairs: N(AuB) + N(AnB) - N(A) - N(B) distributed as "
          f"{dict(zip(vals.tolist(), cnt.tolist()))}, negative in {np.mean(np.array(defects) < 0) * 100:.1f}%")


def main(argv: list[str]) -> None:
    command, args = (argv[1], [float(a) for a in argv[2:]]) if len(argv) > 1 else ("", [])
    if command == "kill":
        L, h, *radii = args or [44, 0.125, 3, 5, 8, 12]
        kill(L, h, radii)
    elif command == "contexts":
        side, h, r, w, trials, seed = args or [48, 0.2, 5, 8, 60, 8]
        contexts(side, h, r, w, int(trials), int(seed))
    elif command == "supermodular":
        side, h, trials, seed = args or [24, 0.2, 200, 1]
        supermodular(side, h, int(trials), int(seed))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv)
