#!/usr/bin/env python3
"""Check the exact even-wall deficit versus cut-and-cap inequality."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Mapping, Optional, Sequence, Tuple


FINITE_MODEL_WARNING = (
    "Simple-arrangement arithmetic only: this does not verify even "
    "cellularity, orientability, topology, boundary distances, surgery, "
    "realizability, or smoothing."
)


class WallRecordError(ValueError):
    """Raised when a wall-system summary record is malformed."""


def _integer(value: object, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise WallRecordError(f"{label} must be an integer")
    return value


def _crossing_pairs(raw: object, wall_count: int) -> int:
    if not isinstance(raw, list):
        raise WallRecordError("crossing_pairs must be an array")
    pairs = set()
    for index, value in enumerate(raw):
        if (
            not isinstance(value, list)
            or len(value) != 2
            or any(isinstance(item, bool) or not isinstance(item, int) for item in value)
        ):
            raise WallRecordError(
                f"crossing_pairs[{index}] must contain two wall indices"
            )
        first, second = value
        if not 0 <= first < wall_count or not 0 <= second < wall_count:
            raise WallRecordError(f"crossing_pairs[{index}] is out of range")
        if first == second:
            raise WallRecordError(f"crossing_pairs[{index}] is a self-pair")
        pair = tuple(sorted((first, second)))
        if pair in pairs:
            raise WallRecordError(f"duplicate crossing pair {pair}")
        pairs.add(pair)
    return len(pairs)


def crossing_count(record: Mapping[str, object], wall_count: int) -> int:
    representations = [
        key
        for key in ("crossing_count", "crossing_pairs", "crossing_mask")
        if key in record
    ]
    if len(representations) != 1:
        raise WallRecordError(
            "provide exactly one of crossing_count, crossing_pairs, crossing_mask"
        )
    maximum = wall_count * (wall_count - 1) // 2
    key = representations[0]
    if key == "crossing_count":
        count = _integer(record[key], key)
    elif key == "crossing_pairs":
        count = _crossing_pairs(record[key], wall_count)
    else:
        raw_mask = record[key]
        if isinstance(raw_mask, str):
            try:
                mask = int(raw_mask, 0)
            except ValueError as exc:
                raise WallRecordError("crossing_mask string is not an integer") from exc
        else:
            mask = _integer(raw_mask, key)
        if mask < 0 or mask.bit_length() > maximum:
            raise WallRecordError("crossing_mask exceeds the lexicographic pair range")
        count = bin(mask).count("1")
    if not 0 <= count <= maximum:
        raise WallRecordError(
            f"crossing count must lie between 0 and {maximum}"
        )
    return count


def evaluate_record(raw: object) -> Dict[str, object]:
    if not isinstance(raw, dict):
        raise WallRecordError("record must be a JSON object")
    identifier = raw.get("id")
    if not isinstance(identifier, str) or not identifier:
        raise WallRecordError("id must be a nonempty string")
    n = _integer(raw.get("n"), "n")
    k = _integer(raw.get("k"), "k")
    if n < 2:
        raise WallRecordError("n must be at least 2")
    if k < 1:
        raise WallRecordError("k must be at least 1")
    crossings = crossing_count(raw, n)
    hemispherical_count = n * (n - 1) // 2
    deficit = hemispherical_count - crossings
    cap_cost = k * (k - 1)
    if cap_cost < deficit:
        comparison = "strict"
    elif cap_cost == deficit:
        comparison = "equality"
    else:
        comparison = "fails"
    return {
        "id": identifier,
        "n": n,
        "boundary_length": 2 * n,
        "k": k,
        "loop_wall_length": 2 * k,
        "hemispherical_crossing_count": hemispherical_count,
        "wall_crossing_count": crossings,
        "deficit": deficit,
        "cap_cost": cap_cost,
        "passes_strict_least_genus_target": cap_cost < deficit,
        "comparison": comparison,
        "finite_model_warning": FINITE_MODEL_WARNING,
    }


def read_jsonl(path: Path) -> Iterator[Tuple[int, object]]:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise WallRecordError(f"cannot read {path}: {exc}") from exc
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            yield line_number, json.loads(line)
        except json.JSONDecodeError as exc:
            raise WallRecordError(f"{path}:{line_number}: invalid JSON: {exc}") from exc


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSONL wall summary records")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--indent", type=int)
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    results: List[Dict[str, object]] = []
    try:
        for line_number, raw in read_jsonl(args.input):
            try:
                results.append(evaluate_record(raw))
            except WallRecordError as exc:
                raise WallRecordError(f"{args.input}:{line_number}: {exc}") from exc
    except WallRecordError as exc:
        raise SystemExit(str(exc)) from exc

    text = json.dumps(results, indent=args.indent, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
