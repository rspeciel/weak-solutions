#!/usr/bin/env python3
"""Numerical stress tests for Poisson visual area and local inversions.

The calculations in this file are finite-grid diagnostics.  They provide no
error bounds and do not decide whether a sampled circle map is realizable as a
Riemannian visual fan.
"""

from __future__ import annotations

import argparse
import cmath
import json
import math
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Tuple


TAU = 2.0 * math.pi
FINITE_MODEL_WARNING = (
    "Finite-grid diagnostic only: FFT aliasing, discontinuity sampling, and "
    "triple enumeration are not rigorous estimates or realizability tests."
)


def _fft(values: Sequence[complex], inverse: bool = False) -> List[complex]:
    """Return the radix-2 FFT, with the inverse normalized by the length."""
    size = len(values)
    if size == 0 or size & (size - 1):
        raise ValueError("FFT length must be a positive power of two")
    result = [complex(value) for value in values]

    target = 0
    for source in range(1, size):
        bit = size >> 1
        while target & bit:
            target ^= bit
            bit >>= 1
        target ^= bit
        if source < target:
            result[source], result[target] = result[target], result[source]

    block = 2
    sign = 1.0 if inverse else -1.0
    while block <= size:
        root = cmath.exp(sign * 2j * math.pi / block)
        half = block // 2
        for start in range(0, size, block):
            factor = 1.0 + 0.0j
            for offset in range(half):
                even = result[start + offset]
                odd = factor * result[start + offset + half]
                result[start + offset] = even + odd
                result[start + offset + half] = even - odd
                factor *= root
        block *= 2

    if inverse:
        result = [value / size for value in result]
    return result


def _monotone(alpha: float) -> complex:
    return cmath.exp(1j * alpha)


def _degree_three(alpha: float) -> complex:
    return cmath.exp(3j * alpha)


def _interval_exchange(alpha: float) -> complex:
    alpha %= TAU
    if alpha < 2.0 * math.pi / 3.0:
        phase = alpha + 4.0 * math.pi / 3.0
    elif alpha < 4.0 * math.pi / 3.0:
        phase = alpha
    else:
        phase = alpha - 4.0 * math.pi / 3.0
    return cmath.exp(1j * phase)


def _three_step_degree_three(alpha: float) -> complex:
    """The noninjective measurable counterexample h(3 alpha)."""
    phase = (3.0 * alpha) % TAU
    block = min(2, int(3.0 * phase / TAU))
    return cmath.exp(2j * math.pi * block / 3.0)


EXAMPLES: Dict[str, Callable[[float], complex]] = {
    "monotone": _monotone,
    "interval_exchange": _interval_exchange,
    "degree_three": _degree_three,
    "three_step_degree_three": _three_step_degree_three,
}


def sample_map(name: str, sample_count: int) -> List[complex]:
    if name not in EXAMPLES:
        raise ValueError(f"unknown example {name!r}")
    if sample_count < 8 or sample_count & (sample_count - 1):
        raise ValueError("sample_count must be a power of two at least 8")
    function = EXAMPLES[name]
    return [function(TAU * index / sample_count) for index in range(sample_count)]


def fourier_coefficients(samples: Sequence[complex]) -> List[complex]:
    size = len(samples)
    return [value / size for value in _fft(samples)]


def signed_frequency(index: int, size: int) -> int:
    return index if index < size // 2 else index - size


def _validate_spectrum(coefficients: Sequence[complex], radius: float) -> int:
    size = len(coefficients)
    if size < 2 or size & (size - 1):
        raise ValueError("coefficient count must be a power of two at least 2")
    if not 0.0 < radius < 1.0:
        raise ValueError("radius must lie in (0,1)")
    return size


def poisson_visual_area(coefficients: Sequence[complex], radius: float) -> float:
    """Compute sum n r^(2|n|) |qhat(n)|^2, omitting Nyquist."""
    size = _validate_spectrum(coefficients, radius)
    total = 0.0
    for index, coefficient in enumerate(coefficients):
        if index == size // 2:
            continue
        frequency = signed_frequency(index, size)
        total += (
            frequency
            * radius ** (2 * abs(frequency))
            * abs(coefficient) ** 2
        )
    return total


def poisson_polygon_area(coefficients: Sequence[complex], radius: float) -> float:
    """Independently reconstruct q_r and compute normalized polygonal area."""
    size = _validate_spectrum(coefficients, radius)
    spectrum = []
    for index, coefficient in enumerate(coefficients):
        if index == size // 2:
            spectrum.append(0.0j)
            continue
        frequency = signed_frequency(index, size)
        spectrum.append(size * coefficient * radius ** abs(frequency))
    curve = _fft(spectrum, inverse=True)
    twice_area = 0.0
    for index, value in enumerate(curve):
        following = curve[(index + 1) % size]
        twice_area += (value.conjugate() * following).imag
    return 0.5 * twice_area / math.pi


def _positive_target_order(a: float, b: float, c: float) -> bool:
    return ((b - a) % TAU) < ((c - a) % TAU)


def smallest_inversion(
    samples: Sequence[complex],
    max_points: int = 96,
    collision_tolerance: float = 1e-10,
) -> Optional[Dict[str, object]]:
    """Return the inverted sampled triple with the smallest domain gap."""
    size = len(samples)
    if size < 3:
        raise ValueError("at least three samples are required")
    if max_points < 3:
        raise ValueError("max_points must be at least 3")
    point_count = min(max_points, size)
    indices = sorted({(position * size) // point_count for position in range(point_count)})
    best: Optional[Tuple[int, Tuple[int, int, int]]] = None

    for first_position in range(len(indices) - 2):
        first = indices[first_position]
        for second_position in range(first_position + 1, len(indices) - 1):
            second = indices[second_position]
            for third_position in range(second_position + 1, len(indices)):
                third = indices[third_position]
                values = (samples[first], samples[second], samples[third])
                if (
                    abs(values[0] - values[1]) <= collision_tolerance
                    or abs(values[1] - values[2]) <= collision_tolerance
                    or abs(values[2] - values[0]) <= collision_tolerance
                ):
                    continue
                angles = tuple(cmath.phase(value) % TAU for value in values)
                if _positive_target_order(*angles):
                    continue
                gaps = (second - first, third - second, size - third + first)
                minimum_gap = min(gaps)
                if best is None or minimum_gap < best[0]:
                    best = (minimum_gap, (first, second, third))

    if best is None:
        return None
    gap, witness = best
    return {
        "minimum_gap_grid_steps": gap,
        "minimum_gap_radians": TAU * gap / size,
        "searched_point_count": len(indices),
        "searched_grid_spacing_radians": TAU / len(indices),
        "witness_indices": list(witness),
        "witness_parameters": [TAU * index / size for index in witness],
        "witness_image_angles": [
            cmath.phase(samples[index]) % TAU for index in witness
        ],
    }


def analyze_example(
    name: str,
    sample_count: int,
    radii: Iterable[float],
    inversion_points: int = 96,
) -> Dict[str, object]:
    if inversion_points < 3:
        raise ValueError("inversion_points must be at least 3")
    samples = sample_map(name, sample_count)
    coefficients = fourier_coefficients(samples)
    areas = []
    for radius in radii:
        spectral = poisson_visual_area(coefficients, radius)
        polygonal = poisson_polygon_area(coefficients, radius)
        areas.append(
            {
                "radius": radius,
                "spectral_visual_area": spectral,
                "visual_excess": spectral - 1.0,
                "polygonal_visual_area": polygonal,
                "cross_check_error": polygonal - spectral,
            }
        )
    return {
        "example": name,
        "sample_count": sample_count,
        "inversion_search_point_count": min(inversion_points, sample_count),
        "areas": areas,
        "smallest_sampled_inversion": smallest_inversion(
            samples, max_points=inversion_points
        ),
        "finite_model_warning": FINITE_MODEL_WARNING,
    }


def _parse_radii(raw: str) -> List[float]:
    try:
        values = [float(value) for value in raw.split(",") if value.strip()]
    except ValueError as exc:
        raise argparse.ArgumentTypeError("radii must be comma-separated numbers") from exc
    if not values or any(not 0.0 < value < 1.0 for value in values):
        raise argparse.ArgumentTypeError("every radius must lie in (0,1)")
    return values


def _at_least_three(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("value must be an integer") from exc
    if value < 3:
        raise argparse.ArgumentTypeError("value must be at least 3")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("example", choices=sorted(EXAMPLES) + ["all"])
    parser.add_argument("--samples", type=int, default=1024)
    parser.add_argument("--radii", type=_parse_radii, default=[0.9, 0.99])
    parser.add_argument("--inversion-points", type=_at_least_three, default=96)
    parser.add_argument("--indent", type=int, default=2)
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    names = sorted(EXAMPLES) if args.example == "all" else [args.example]
    try:
        results = [
            analyze_example(
                name,
                args.samples,
                args.radii,
                inversion_points=args.inversion_points,
            )
            for name in names
        ]
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    payload: object = results if args.example == "all" else results[0]
    print(json.dumps(payload, indent=args.indent, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
