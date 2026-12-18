"""The cost of a Neumann cut through the bulk (note 0006).

Usage: python3 cut.py [L ...]

Counts, by separation of variables, the Dirichlet eigenvalues at most E of
a square of side L and of its two halves with a Neumann condition on the
cut between them, and prints the difference averaged over energies in
[0.9, 1.1]. The two-term prediction is 2L / (4 pi) eigenvalues: 2 per unit
length of cut in units of 4 pi N, twice what a Dirichlet boundary gives
back. Standard library only; floating point.
"""

from __future__ import annotations

import math
import sys


def cut_cost(L: float, E: float) -> int:
    """N(two halves, Neumann on the cut) - N(square), at energy E.

    Square: (p^2 + q^2) (pi / L)^2 <= E with p, q >= 1. A half of width L/2
    with a Neumann side has modes ((2k - 1)^2 + q^2) (pi / L)^2 <= E, k >= 1,
    so each half counts the odd p of the square once more.
    """
    full = halves = 0
    for q in range(1, int(L * math.sqrt(E) / math.pi) + 2):
        rest = E * L * L / math.pi**2 - q * q
        if rest < 1:
            break
        full += math.isqrt(int(rest))
        halves += 2 * ((int(math.sqrt(rest)) + 1) // 2)
    return halves - full


def main(argv: list[str]) -> None:
    sides = [float(a) for a in argv[1:]] or [50, 100, 200, 400]
    energies = [0.9 + 0.005 * k for k in range(41)]
    print(f"{'L':>5} {'cost':>8} {'two-term':>9} {'per unit length (4 pi N)':>25}")
    for L in sides:
        mean = sum(cut_cost(L, E) for E in energies) / len(energies)
        print(f"{L:5g} {mean:8.2f} {2 * L / (4 * math.pi):9.2f} {4 * math.pi * mean / L:25.3f}")


if __name__ == "__main__":
    main(sys.argv)
