#!/usr/bin/env python3
"""Finite conformal-density minimization with path-constraint generation.

This is a dependency-free research aid.  It is deliberately a finite graph-path
model and does not certify the continuous filling-area conjecture.
"""

from __future__ import annotations

import argparse
import dataclasses
import heapq
import json
import math
import sys
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple


FINITE_MODEL_WARNING = (
    "Finite falsification/discovery model only: the caller supplies the "
    "2-complex and boundary interpretation; graph paths, lumped area, and "
    "sampled trace data do not certify continuous boundary distances, "
    "surface topology, Riemannian smoothing, or Gromov's filling area "
    "conjecture."
)


class ModelError(ValueError):
    """Raised when an input model is malformed or finitely infeasible."""


@dataclasses.dataclass(frozen=True)
class Vertex:
    id: str
    trace_density: Optional[float]


@dataclasses.dataclass(frozen=True)
class Edge:
    id: str
    u: str
    v: str
    length: float


@dataclasses.dataclass(frozen=True)
class Commodity:
    id: str
    source: str
    target: str
    minimum_length: float


@dataclasses.dataclass(frozen=True)
class PathRecord:
    commodity_id: str
    vertices: Tuple[str, ...]
    edge_ids: Tuple[str, ...]


@dataclasses.dataclass
class LinearConstraint:
    id: str
    kind: str
    row: Dict[int, float]
    rhs: float
    path: Optional[PathRecord] = None


@dataclasses.dataclass
class FiniteModel:
    name: str
    trace_mode: str
    vertices: List[Vertex]
    edges: List[Edge]
    triangles: List[Tuple[str, str, str]]
    commodities: List[Commodity]
    density_floor: float
    area_weights: Dict[str, float]
    adjacency: Dict[str, List[Tuple[str, int]]]
    edge_index_by_id: Dict[str, int]


@dataclasses.dataclass
class MasterSolution:
    values: List[float]
    multipliers: List[float]
    converged: bool
    sweeps: int
    primal_objective: float
    dual_objective: float
    duality_gap: Optional[float]
    signed_primal_dual_residual: float
    primal_feasible: bool
    max_primal_violation: float
    max_normalized_primal_violation: float
    max_normalized_projected_gradient: float
    stationarity_residual: float
    complementarity_residual: float
    max_normalized_stationarity: float
    normalized_complementarity: float
    relative_gap: float


def _require_number(value: object, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ModelError(f"{label} must be a finite number")
    number = float(value)
    if not math.isfinite(number):
        raise ModelError(f"{label} must be finite")
    return number


def _require_id(value: object, label: str) -> str:
    if not isinstance(value, str) or not value:
        raise ModelError(f"{label} must be a nonempty string")
    return value


def _reject_unknown_keys(
    value: Mapping[str, object], allowed: Sequence[str], label: str
) -> None:
    unknown = sorted(set(value) - set(allowed))
    if unknown:
        raise ModelError(f"{label} has unknown properties: {unknown!r}")


def _triangle_area(a: float, b: float, c: float, label: str) -> float:
    if a + b <= c or b + c <= a or c + a <= b:
        raise ModelError(f"{label} is degenerate or violates a triangle inequality")
    scale = max(a, b, c)
    x, y, z = a / scale, b / scale, c / scale
    s = 0.5 * (x + y + z)
    radicand = s * (s - x) * (s - y) * (s - z)
    if radicand <= 0:
        raise ModelError(f"{label} is degenerate or violates a triangle inequality")
    area = scale * math.sqrt(radicand) * scale
    if not math.isfinite(area) or area / 3 < sys.float_info.min:
        raise ModelError(f"{label} area weight is outside normal floating-point range")
    return area


def load_model(path: Path) -> FiniteModel:
    """Load and validate a finite model from JSON."""
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ModelError(f"cannot read {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ModelError(f"invalid JSON in {path}: {exc}") from exc
    return parse_model(raw)


def parse_model(raw: object) -> FiniteModel:
    if not isinstance(raw, dict):
        raise ModelError("top-level JSON value must be an object")
    _reject_unknown_keys(
        raw,
        (
            "schema_version",
            "name",
            "trace_mode",
            "density_floor",
            "vertices",
            "edges",
            "triangles",
            "commodities",
        ),
        "model",
    )
    if _require_number(raw.get("schema_version"), "schema_version") != 1:
        raise ModelError("schema_version must equal 1")
    name = _require_id(raw.get("name"), "name")
    trace_mode = raw.get("trace_mode", "exact")
    if trace_mode not in ("exact", "relaxed"):
        raise ModelError("trace_mode must be either 'exact' or 'relaxed'")
    density_floor = _require_number(raw.get("density_floor", 0.0), "density_floor")
    if density_floor < 0:
        raise ModelError("density_floor must be nonnegative")

    raw_vertices = raw.get("vertices")
    if not isinstance(raw_vertices, list) or not raw_vertices:
        raise ModelError("vertices must be a nonempty array")
    vertices: List[Vertex] = []
    vertex_ids = set()
    for index, item in enumerate(raw_vertices):
        if not isinstance(item, dict):
            raise ModelError(f"vertices[{index}] must be an object")
        _reject_unknown_keys(
            item, ("id", "trace_density"), f"vertices[{index}]"
        )
        vertex_id = _require_id(item.get("id"), f"vertices[{index}].id")
        if vertex_id in vertex_ids:
            raise ModelError(f"duplicate vertex id {vertex_id!r}")
        vertex_ids.add(vertex_id)
        trace = (
            _require_number(
                item["trace_density"], f"vertices[{index}].trace_density"
            )
            if "trace_density" in item
            else None
        )
        if trace is not None and trace < density_floor:
            raise ModelError(
                f"trace density at {vertex_id!r} is below density_floor"
            )
        vertices.append(Vertex(vertex_id, trace))

    raw_edges = raw.get("edges")
    if not isinstance(raw_edges, list) or not raw_edges:
        raise ModelError("edges must be a nonempty array")
    edges: List[Edge] = []
    edge_ids = set()
    edge_pairs = set()
    edge_length_by_pair: Dict[Tuple[str, str], float] = {}
    adjacency: Dict[str, List[Tuple[str, int]]] = {
        vertex_id: [] for vertex_id in vertex_ids
    }
    for index, item in enumerate(raw_edges):
        if not isinstance(item, dict):
            raise ModelError(f"edges[{index}] must be an object")
        _reject_unknown_keys(
            item, ("id", "u", "v", "length"), f"edges[{index}]"
        )
        edge_id = _require_id(item.get("id"), f"edges[{index}].id")
        u = _require_id(item.get("u"), f"edges[{index}].u")
        v = _require_id(item.get("v"), f"edges[{index}].v")
        length = _require_number(item.get("length"), f"edges[{index}].length")
        if edge_id in edge_ids:
            raise ModelError(f"duplicate edge id {edge_id!r}")
        if u not in vertex_ids or v not in vertex_ids:
            raise ModelError(f"edge {edge_id!r} has an unknown endpoint")
        if u == v:
            raise ModelError(f"edge {edge_id!r} is a loop")
        if length <= 0:
            raise ModelError(f"edge {edge_id!r} must have positive length")
        pair = tuple(sorted((u, v)))
        if pair in edge_pairs:
            raise ModelError(f"parallel edge for pair {pair!r} is not supported")
        edge_ids.add(edge_id)
        edge_pairs.add(pair)
        edge_length_by_pair[pair] = length
        edge_position = len(edges)
        edges.append(Edge(edge_id, u, v, length))
        adjacency[u].append((v, edge_position))
        adjacency[v].append((u, edge_position))

    raw_triangles = raw.get("triangles")
    if not isinstance(raw_triangles, list) or not raw_triangles:
        raise ModelError("triangles must be a nonempty array")
    triangles: List[Tuple[str, str, str]] = []
    area_weights = {vertex_id: 0.0 for vertex_id in vertex_ids}
    seen_triangles = set()
    for index, item in enumerate(raw_triangles):
        if (
            not isinstance(item, list)
            or len(item) != 3
            or any(not isinstance(value, str) for value in item)
        ):
            raise ModelError(f"triangles[{index}] must be an array of three ids")
        triangle = tuple(item)
        if len(set(triangle)) != 3 or any(v not in vertex_ids for v in triangle):
            raise ModelError(f"triangles[{index}] has repeated or unknown vertices")
        canonical = tuple(sorted(triangle))
        if canonical in seen_triangles:
            raise ModelError(f"duplicate triangle {canonical!r}")
        seen_triangles.add(canonical)
        pairs = [
            tuple(sorted((triangle[0], triangle[1]))),
            tuple(sorted((triangle[1], triangle[2]))),
            tuple(sorted((triangle[2], triangle[0]))),
        ]
        try:
            lengths = [edge_length_by_pair[pair] for pair in pairs]
        except KeyError as exc:
            raise ModelError(
                f"triangles[{index}] references a missing edge {exc.args[0]!r}"
            ) from exc
        area = _triangle_area(*lengths, label=f"triangles[{index}]")
        for vertex_id in triangle:
            area_weights[vertex_id] += area / 3.0
        triangles.append(triangle)
    zero_weight = [v for v, weight in area_weights.items() if weight <= 0]
    if zero_weight:
        raise ModelError(f"vertices without positive lumped area: {zero_weight!r}")

    raw_commodities = raw.get("commodities")
    if not isinstance(raw_commodities, list) or not raw_commodities:
        raise ModelError("commodities must be a nonempty array")
    commodities: List[Commodity] = []
    commodity_ids = set()
    trace_by_id = {vertex.id: vertex.trace_density for vertex in vertices}
    for index, item in enumerate(raw_commodities):
        if not isinstance(item, dict):
            raise ModelError(f"commodities[{index}] must be an object")
        _reject_unknown_keys(
            item,
            ("id", "source", "target", "minimum_length"),
            f"commodities[{index}]",
        )
        commodity_id = _require_id(item.get("id"), f"commodities[{index}].id")
        source = _require_id(item.get("source"), f"commodities[{index}].source")
        target = _require_id(item.get("target"), f"commodities[{index}].target")
        minimum = _require_number(
            item.get("minimum_length"),
            f"commodities[{index}].minimum_length",
        )
        if commodity_id in commodity_ids:
            raise ModelError(f"duplicate commodity id {commodity_id!r}")
        if source not in vertex_ids or target not in vertex_ids or source == target:
            raise ModelError(f"commodity {commodity_id!r} has invalid endpoints")
        if (
            trace_mode == "exact"
            and (trace_by_id[source] is None or trace_by_id[target] is None)
        ):
            raise ModelError(
                f"commodity {commodity_id!r} endpoints must have exact trace "
                "densities in exact trace_mode"
            )
        if minimum <= 0:
            raise ModelError(
                f"commodity {commodity_id!r} minimum_length must be positive"
            )
        commodity_ids.add(commodity_id)
        commodities.append(Commodity(commodity_id, source, target, minimum))

    for neighbors in adjacency.values():
        neighbors.sort(key=lambda pair: (pair[0], edges[pair[1]].id))
    return FiniteModel(
        name=name,
        trace_mode=trace_mode,
        vertices=vertices,
        edges=edges,
        triangles=triangles,
        commodities=commodities,
        density_floor=density_floor,
        area_weights=area_weights,
        adjacency=adjacency,
        edge_index_by_id={edge.id: i for i, edge in enumerate(edges)},
    )


def _dot(row: Mapping[int, float], values: Sequence[float]) -> float:
    return math.fsum(a * values[j] for j, a in row.items())


def _relative(error: float, scale: float) -> float:
    """Dimensionless residual with no absolute cutoff in the input units."""
    if not math.isfinite(error) or not math.isfinite(scale) or (scale == 0 and error):
        raise ModelError("master residual exceeds floating-point range")
    return error / scale if scale else 0.0


def solve_master(
    hessian: Sequence[float],
    constraints: Sequence[LinearConstraint],
    boundary_constant: float,
    initial_multipliers: Optional[Sequence[float]] = None,
    tolerance: float = 1e-11,
    max_sweeps: int = 200_000,
) -> MasterSolution:
    """Solve min 1/2 x'Hx subject to A x >= b by dual coordinate ascent."""
    if not math.isfinite(boundary_constant):
        raise ModelError("master boundary constant must be finite")
    if not 0 < tolerance < 1:
        raise ModelError("relative master tolerance must lie strictly between 0 and 1")
    if max_sweeps < 1:
        raise ModelError("max_sweeps must be at least 1")
    if any(value <= 0 or not math.isfinite(value) for value in hessian):
        raise ModelError("master Hessian must be finite and positive diagonal")
    if initial_multipliers is None:
        multipliers = [0.0] * len(constraints)
    else:
        multipliers = list(initial_multipliers)
        if len(multipliers) > len(constraints):
            raise ModelError("too many warm-start multipliers")
        multipliers.extend([0.0] * (len(constraints) - len(multipliers)))
        if any(value < 0 or not math.isfinite(value) for value in multipliers):
            raise ModelError("warm-start multipliers must be finite and nonnegative")

    # ||H^(-1/2) a_i|| is the square root of the coordinate curvature.
    # Divide by it twice so a rescaling of a row need not be squared.
    # For nonnegative A, H^{-1} A^T lambda is already nonnegative.
    # A zero floor is then redundant. Leave its multiplier exactly zero
    # so roundoff in incremental updates cannot activate it.
    nonnegative = all(a >= 0 for c in constraints for a in c.row.values())
    row_norms = []
    for i, constraint in enumerate(constraints):
        if not math.isfinite(constraint.rhs):
            raise ModelError(f"constraint {constraint.id!r} has nonfinite target")
        norm = math.hypot(*(
            a / math.sqrt(hessian[j]) for j, a in constraint.row.items()
        ))
        if not math.isfinite(norm) or (norm == 0 and any(constraint.row.values())):
            raise ModelError(f"constraint {constraint.id!r} has unrepresentable scale")
        if norm == 0 and constraint.rhs > 0:
            raise ModelError(
                f"constraint {constraint.id!r} is impossible after trace elimination"
            )
        if norm == 0 or (nonnegative and constraint.rhs <= 0):
            multipliers[i] = 0.0
            norm = 0.0
        row_norms.append(norm)

    def dual_occupation() -> List[float]:
        terms = [[] for _ in hessian]
        for multiplier, constraint in zip(multipliers, constraints):
            for j, a in constraint.row.items():
                terms[j].append(multiplier * a)
        return [math.fsum(column) for column in terms]

    values = [v / h for v, h in zip(dual_occupation(), hessian)]
    for sweeps in range(1, max_sweeps + 1):
        for i, constraint in enumerate(constraints):
            norm = row_norms[i]
            if norm == 0:
                continue
            gradient = constraint.rhs - _dot(constraint.row, values)
            trial = multipliers[i] + gradient / norm / norm
            if not math.isfinite(trial):
                raise ModelError("master multiplier exceeds floating-point range")
            new_multiplier = max(0.0, trial)
            delta = new_multiplier - multipliers[i]
            if delta:
                multipliers[i] = new_multiplier
                for j, a in constraint.row.items():
                    values[j] += delta * a / hessian[j]

        # Reconstruct x from the dual after each sweep. Incremental updates
        # can otherwise leave drift (including negative free densities).
        occupation = dual_occupation()
        values = [v / h for v, h in zip(occupation, hessian)]
        if not all(math.isfinite(x) for x in values):
            raise ModelError("master density exceeds floating-point range")
        stationarity_residual = normalized_stationarity = 0.0
        for h, x, v in zip(hessian, values, occupation):
            error = abs(h * x - v)
            stationarity_residual = max(stationarity_residual, error)
            normalized_stationarity = max(
                normalized_stationarity, _relative(error, max(abs(h * x), abs(v)))
            )

        max_primal_violation = max_normalized_primal_violation = 0.0
        max_normalized_projected_gradient = complementarity = 0.0
        for multiplier, constraint in zip(multipliers, constraints):
            products = [a * values[j] for j, a in constraint.row.items()]
            gradient = constraint.rhs - math.fsum(products)
            scale = max(abs(constraint.rhs), math.fsum(map(abs, products)))
            violation = max(0.0, gradient)
            projected = abs(gradient) if multiplier > 0 else violation
            max_primal_violation = max(max_primal_violation, violation)
            max_normalized_primal_violation = max(
                max_normalized_primal_violation, _relative(violation, scale)
            )
            max_normalized_projected_gradient = max(
                max_normalized_projected_gradient, _relative(projected, scale)
            )
            complementarity = max(complementarity, abs(multiplier * gradient))

        # The common trace constant cancels. Adding it before subtracting
        # the two objectives can hide the entire error in the free problem.
        primal_free = 0.5 * math.fsum(h * x * x for h, x in zip(hessian, values))
        dual_free = math.fsum(
            m * c.rhs for m, c in zip(multipliers, constraints)
        ) - 0.5 * math.fsum(v * (v / h) for v, h in zip(occupation, hessian))
        primal = boundary_constant + primal_free
        dual = boundary_constant + dual_free
        if not math.isfinite(primal) or not math.isfinite(dual):
            raise ModelError("master objective exceeds floating-point range")
        if primal_free < sys.float_info.min and any(values):
            raise ModelError("master objective is below normal floating-point range")
        signed_residual = primal_free - dual_free
        objective_scale = max(primal_free, abs(dual_free))
        relative_gap = _relative(abs(signed_residual), objective_scale)
        normalized_complementarity = _relative(complementarity, objective_scale)
        primal_feasible = max_normalized_primal_violation <= tolerance
        converged = primal_feasible and max(
            max_normalized_projected_gradient,
            normalized_stationarity,
            normalized_complementarity,
            relative_gap,
        ) <= tolerance
        if converged:
            break

    duality_gap = (
        signed_residual if max_primal_violation == 0 and signed_residual >= 0 else None
    )
    return MasterSolution(
        values=values,
        multipliers=multipliers,
        converged=converged,
        sweeps=sweeps,
        primal_objective=primal,
        dual_objective=dual,
        duality_gap=duality_gap,
        signed_primal_dual_residual=signed_residual,
        primal_feasible=primal_feasible,
        max_primal_violation=max_primal_violation,
        max_normalized_primal_violation=max_normalized_primal_violation,
        max_normalized_projected_gradient=max_normalized_projected_gradient,
        stationarity_residual=stationarity_residual,
        complementarity_residual=complementarity,
        max_normalized_stationarity=normalized_stationarity,
        normalized_complementarity=normalized_complementarity,
        relative_gap=relative_gap,
    )


def _density_map(
    model: FiniteModel,
    free_vertex_ids: Sequence[str],
    free_values: Sequence[float],
) -> Dict[str, float]:
    densities = {
        vertex.id: vertex.trace_density
        for vertex in model.vertices
        if vertex.trace_density is not None
    }
    densities.update(zip(free_vertex_ids, free_values))
    return {vertex_id: float(value) for vertex_id, value in densities.items()}


def shortest_path(
    model: FiniteModel,
    densities: Mapping[str, float],
    source: str,
    target: str,
) -> Tuple[float, Tuple[str, ...], Tuple[str, ...]]:
    """Dijkstra shortest path for current linearly conformal edge lengths."""
    distances = {source: 0.0}
    parent: Dict[str, Tuple[str, int]] = {}
    queue: List[Tuple[float, str]] = [(0.0, source)]
    settled = set()
    while queue:
        distance, vertex_id = heapq.heappop(queue)
        if vertex_id in settled:
            continue
        settled.add(vertex_id)
        if vertex_id == target:
            break
        for neighbor, edge_index in model.adjacency[vertex_id]:
            edge = model.edges[edge_index]
            edge_length = (
                edge.length
                * 0.5
                * (densities[edge.u] + densities[edge.v])
            )
            candidate = distance + edge_length
            current = distances.get(neighbor, math.inf)
            if candidate < current:
                distances[neighbor] = candidate
                parent[neighbor] = (vertex_id, edge_index)
                heapq.heappush(queue, (candidate, neighbor))
    if target not in distances:
        return math.inf, (), ()
    vertices = [target]
    edge_indices = []
    current_vertex = target
    while current_vertex != source:
        previous, edge_index = parent[current_vertex]
        edge_indices.append(edge_index)
        vertices.append(previous)
        current_vertex = previous
    vertices.reverse()
    edge_indices.reverse()
    return (
        distances[target],
        tuple(vertices),
        tuple(model.edges[index].id for index in edge_indices),
    )


def _path_constraint(
    model: FiniteModel,
    commodity: Commodity,
    vertices: Tuple[str, ...],
    edge_ids: Tuple[str, ...],
    free_index: Mapping[str, int],
    trace: Mapping[str, float],
    sequence_number: int,
) -> LinearConstraint:
    coefficients: Dict[str, float] = {}
    for edge_id in edge_ids:
        edge = model.edges[model.edge_index_by_id[edge_id]]
        coefficients[edge.u] = coefficients.get(edge.u, 0.0) + edge.length / 2.0
        coefficients[edge.v] = coefficients.get(edge.v, 0.0) + edge.length / 2.0
    fixed_contribution = sum(
        coefficient * trace[vertex_id]
        for vertex_id, coefficient in coefficients.items()
        if vertex_id in trace
    )
    row = {
        free_index[vertex_id]: coefficient
        for vertex_id, coefficient in coefficients.items()
        if vertex_id in free_index
    }
    return LinearConstraint(
        id=f"path-{sequence_number:05d}",
        kind="antipodal_path",
        row=row,
        rhs=commodity.minimum_length - fixed_contribution,
        path=PathRecord(commodity.id, vertices, edge_ids),
    )


def _shortfall(distance: float, target: float) -> float:
    return max(0.0, target - distance) / target


def solve_finite_model(
    model: FiniteModel,
    separation_tolerance: float = 1e-9,
    dual_tolerance: float = 1e-11,
    max_rounds: int = 200,
    max_sweeps: int = 200_000,
) -> Dict[str, object]:
    """Run shortest-violating-path constraint generation."""
    if not (0 < separation_tolerance < 1 and 0 < dual_tolerance < 1):
        raise ModelError("relative tolerances must lie strictly between 0 and 1")
    if max_rounds < 0:
        raise ModelError("max_rounds must be nonnegative")
    if max_sweeps < 1:
        raise ModelError("max_sweeps must be at least 1")
    free_vertex_ids = [
        vertex.id for vertex in model.vertices if vertex.trace_density is None
    ]
    free_index = {vertex_id: i for i, vertex_id in enumerate(free_vertex_ids)}
    trace = {
        vertex.id: float(vertex.trace_density)
        for vertex in model.vertices
        if vertex.trace_density is not None
    }
    hessian = [2.0 * model.area_weights[v] for v in free_vertex_ids]
    boundary_constant = math.fsum(
        model.area_weights[vertex_id] * density * density
        for vertex_id, density in trace.items()
    )
    constraints = [
        LinearConstraint(
            id=f"density-floor-{i:05d}",
            kind="density_floor",
            row={i: 1.0},
            rhs=model.density_floor,
        )
        for i in range(len(free_vertex_ids))
    ]
    multipliers: List[float] = [0.0] * len(constraints)
    generated_keys = set()
    generated_count = 0
    master: Optional[MasterSolution] = None
    status = "round_limit"
    rounds_completed = 0

    for round_number in range(max_rounds + 1):
        rounds_completed = round_number
        master = solve_master(
            hessian,
            constraints,
            boundary_constant,
            initial_multipliers=multipliers,
            tolerance=dual_tolerance,
            max_sweeps=max_sweeps,
        )
        if not master.converged:
            status = "master_not_converged"
            break
        multipliers = master.multipliers
        densities = _density_map(model, free_vertex_ids, master.values)
        violations = []
        for commodity in model.commodities:
            distance, path_vertices, edge_ids = shortest_path(
                model, densities, commodity.source, commodity.target
            )
            if not math.isfinite(distance):
                raise ModelError(
                    f"commodity {commodity.id!r} endpoints are disconnected"
                )
            if _shortfall(distance, commodity.minimum_length) > separation_tolerance:
                key = (commodity.id, edge_ids)
                violations.append((commodity, path_vertices, edge_ids, key))
        if any(key in generated_keys for _, _, _, key in violations):
            status = "path_tolerance_not_met"
            break
        if not violations:
            status = "converged"
            break
        if round_number == max_rounds:
            status = "round_limit"
            break
        for commodity, path_vertices, edge_ids, key in violations:
            generated_count += 1
            constraint = _path_constraint(
                model,
                commodity,
                path_vertices,
                edge_ids,
                free_index,
                trace,
                generated_count,
            )
            if not constraint.row:
                raise ModelError(
                    f"fixed trace makes path {constraint.id!r} too short"
                )
            constraints.append(constraint)
            multipliers.append(0.0)
            generated_keys.add(key)

    if master is None:
        raise ModelError("internal error: master problem was not solved")
    densities = _density_map(model, free_vertex_ids, master.values)
    final_paths = {}
    max_shortfall = 0.0
    for commodity in model.commodities:
        distance, path_vertices, edge_ids = shortest_path(
            model, densities, commodity.source, commodity.target
        )
        if not math.isfinite(distance):
            raise ModelError(
                f"commodity {commodity.id!r} endpoints are disconnected"
            )
        shortfall = _shortfall(distance, commodity.minimum_length)
        max_shortfall = max(max_shortfall, shortfall)
        final_paths[commodity.id] = {
            "relative_shortfall": shortfall,
            "distance": distance,
            "minimum_length": commodity.minimum_length,
            "slack": distance - commodity.minimum_length,
            "vertices": list(path_vertices),
            "edge_ids": list(edge_ids),
        }

    paths_feasible = max_shortfall <= separation_tolerance
    if status == "converged" and not paths_feasible:
        status = "path_tolerance_not_met"

    edge_flow: Dict[str, Dict[str, object]] = {
        edge.id: {
            "total_multiplier": 0.0,
            "length_weighted_multiplier": 0.0,
            "by_commodity": {},
        }
        for edge in model.edges
    }
    dual_paths = []
    for constraint, multiplier in zip(constraints, master.multipliers):
        if constraint.path is None:
            continue
        path = constraint.path
        dual_paths.append(
            {
                "constraint_id": constraint.id,
                "commodity_id": path.commodity_id,
                "multiplier": multiplier,
                "vertices": list(path.vertices),
                "edge_ids": list(path.edge_ids),
                "rhs_after_trace_elimination": constraint.rhs,
            }
        )
        for edge_id in path.edge_ids:
            edge = model.edges[model.edge_index_by_id[edge_id]]
            record = edge_flow[edge_id]
            record["total_multiplier"] = float(
                record["total_multiplier"]
            ) + multiplier
            record["length_weighted_multiplier"] = float(
                record["length_weighted_multiplier"]
            ) + multiplier * edge.length
            by_commodity = record["by_commodity"]
            assert isinstance(by_commodity, dict)
            by_commodity[path.commodity_id] = (
                float(by_commodity.get(path.commodity_id, 0.0)) + multiplier
            )

    path_occupation = {vertex_id: 0.0 for vertex_id in free_vertex_ids}
    total_dual_occupation = {vertex_id: 0.0 for vertex_id in free_vertex_ids}
    density_floor_multipliers = {
        vertex_id: 0.0 for vertex_id in free_vertex_ids
    }
    for constraint, multiplier in zip(constraints, master.multipliers):
        for index, coefficient in constraint.row.items():
            vertex_id = free_vertex_ids[index]
            total_dual_occupation[vertex_id] += multiplier * coefficient
            if constraint.path is not None:
                path_occupation[vertex_id] += multiplier * coefficient
            elif constraint.kind == "density_floor":
                density_floor_multipliers[vertex_id] += multiplier

    trace_equations = [
        {
            "vertex_id": vertex_id,
            "coefficient": 1.0,
            "rhs": density,
            "value": densities[vertex_id],
            "residual": densities[vertex_id] - density,
        }
        for vertex_id, density in sorted(trace.items())
    ]
    total_area = math.fsum(
        model.area_weights[v] * density * density for v, density in densities.items()
    )
    if not math.isfinite(total_area) or (
        total_area < sys.float_info.min and any(densities.values())
    ):
        raise ModelError("lumped area is outside normal floating-point range")
    targets = {commodity.minimum_length for commodity in model.commodities}
    common_target = next(iter(targets)) if len(targets) == 1 else None
    valid_constrained_optimum = (
        status == "converged" and master.converged and paths_feasible
    )
    modulus_surrogate = (
        total_area / common_target / common_target
        if common_target is not None and valid_constrained_optimum
        else None
    )
    if modulus_surrogate is not None and (
        not math.isfinite(modulus_surrogate) or modulus_surrogate < sys.float_info.min
    ):
        raise ModelError("normalized area is outside normal floating-point range")
    result: Dict[str, object] = {
        "schema_version": 1,
        "model_name": model.name,
        "trace_mode": model.trace_mode,
        "status": status,
        "finite_model_warning": FINITE_MODEL_WARNING,
        "objective": {
            "lumped_conformal_area": total_area,
            "master_primal": master.primal_objective,
            "master_dual": master.dual_objective,
            "duality_gap": master.duality_gap if max_shortfall == 0 else None,
            "signed_primal_dual_residual": master.signed_primal_dual_residual,
            "valid_constrained_optimum": valid_constrained_optimum,
            "common_path_target": common_target,
            "unit_path_modulus_surrogate": modulus_surrogate,
        },
        "solver": {
            "constraint_generation_rounds": rounds_completed,
            "generated_path_constraints": generated_count,
            "total_master_constraints": len(constraints),
            "last_master_sweeps": master.sweeps,
            "separation_tolerance": separation_tolerance,
            "dual_tolerance": dual_tolerance,
            "final_paths_feasible": paths_feasible,
            "max_relative_path_shortfall": max_shortfall,
            "master_primal_feasible": master.primal_feasible,
            "max_primal_violation": master.max_primal_violation,
            "max_normalized_primal_violation":
                master.max_normalized_primal_violation,
            "max_normalized_projected_gradient":
                master.max_normalized_projected_gradient,
            "stationarity_residual": master.stationarity_residual,
            "complementarity_residual": master.complementarity_residual,
            "max_normalized_stationarity": master.max_normalized_stationarity,
            "normalized_complementarity": master.normalized_complementarity,
            "relative_gap": master.relative_gap,
        },
        "densities": dict(sorted(densities.items())),
        "area_weights": dict(sorted(model.area_weights.items())),
        "trace_equations": trace_equations,
        "commodities": final_paths,
        "dual_path_measure": dual_paths,
        "edge_flow": edge_flow,
        "free_vertex_path_occupation": path_occupation,
        "free_vertex_total_dual_occupation": total_dual_occupation,
        "density_floor_multipliers": density_floor_multipliers,
    }
    return result


def benchmark_example_path() -> Path:
    return Path(__file__).with_name("example_square_fan.json")


def run_self_test() -> Dict[str, object]:
    result = solve_finite_model(load_model(benchmark_example_path()))
    if result["status"] != "converged":
        raise AssertionError(f"benchmark status is {result['status']!r}")
    densities = result["densities"]
    assert isinstance(densities, dict)
    if abs(float(densities["c"]) - 1.0) > 1e-8:
        raise AssertionError(f"expected center density 1, got {densities['c']!r}")
    objective = result["objective"]
    assert isinstance(objective, dict)
    if abs(float(objective["lumped_conformal_area"]) - math.sqrt(3.0)) > 1e-8:
        raise AssertionError("benchmark objective differs from sqrt(3)")
    commodities = result["commodities"]
    assert isinstance(commodities, dict)
    for record in commodities.values():
        assert isinstance(record, dict)
        if float(record["slack"]) < -1e-8:
            raise AssertionError("benchmark retains a violating commodity")
    paths = result["dual_path_measure"]
    assert isinstance(paths, list)
    if not any(float(path["multiplier"]) > 0 for path in paths):
        raise AssertionError("benchmark has no positive path multiplier")
    return result


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Finite weighted-complex conformal-density discovery model. "
            "This program does not prove a continuous filling inequality."
        )
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    solve_parser = subparsers.add_parser("solve", help="solve a JSON model")
    solve_parser.add_argument("input", type=Path)
    solve_parser.add_argument("--output", type=Path)
    solve_parser.add_argument(
        "--separation-tol", type=float, default=1e-9,
        help="maximum relative path shortfall (default 1e-9)",
    )
    solve_parser.add_argument(
        "--dual-tol", type=float, default=1e-11,
        help="relative master optimality tolerance (default 1e-11)",
    )
    solve_parser.add_argument("--max-rounds", type=int, default=200)
    solve_parser.add_argument("--max-sweeps", type=int, default=200_000)
    solve_parser.add_argument(
        "--compact", action="store_true", help="write compact JSON"
    )
    subparsers.add_parser("self-test", help="run the analytic square-fan benchmark")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "self-test":
            result = run_self_test()
            objective = result["objective"]
            solver = result["solver"]
            assert isinstance(objective, dict) and isinstance(solver, dict)
            print("PASS finite square-fan benchmark")
            print(f"center density: {result['densities']['c']:.12g}")
            print(f"lumped area: {objective['lumped_conformal_area']:.12g}")
            print(
                "generated path constraints: "
                f"{solver['generated_path_constraints']}"
            )
            print(FINITE_MODEL_WARNING)
            return 0

        model = load_model(args.input)
        result = solve_finite_model(
            model,
            separation_tolerance=args.separation_tol,
            dual_tolerance=args.dual_tol,
            max_rounds=args.max_rounds,
            max_sweeps=args.max_sweeps,
        )
        text = json.dumps(
            result,
            indent=None if args.compact else 2,
            sort_keys=True,
            allow_nan=False,
        )
        if args.output is None:
            print(text)
        else:
            args.output.write_text(text + "\n", encoding="utf-8")
            print(
                f"{result['status']}: wrote finite-model result to {args.output}",
                file=sys.stderr,
            )
        return 0 if result["status"] == "converged" else 2
    except (ValueError, ArithmeticError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
