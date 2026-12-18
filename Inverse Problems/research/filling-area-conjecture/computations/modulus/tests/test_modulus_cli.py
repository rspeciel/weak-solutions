import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from computations.modulus import modulus_cli


HERE = Path(__file__).resolve().parent
MODULE_DIR = HERE.parent
EXAMPLE = MODULE_DIR / "example_square_fan.json"


def square_fan(scale=1.0, mode="exact"):
    raw = json.loads(EXAMPLE.read_text(encoding="utf-8"))
    for edge in raw["edges"]:
        edge["length"] *= scale
    for commodity in raw["commodities"]:
        commodity["minimum_length"] *= scale
    raw["trace_mode"] = mode
    if mode == "relaxed":
        for vertex in raw["vertices"]:
            vertex.pop("trace_density", None)
    return raw


class FiniteModulusTests(unittest.TestCase):
    def test_area_weights_and_exact_trace(self):
        model = modulus_cli.load_model(EXAMPLE)
        self.assertAlmostEqual(sum(model.area_weights.values()), math.sqrt(3.0))
        result = modulus_cli.solve_finite_model(model)
        self.assertEqual(result["status"], "converged")
        self.assertEqual(
            max(abs(item["residual"]) for item in result["trace_equations"]),
            0.0,
        )

    def test_machine_readable_schema(self):
        schema = json.loads(
            (MODULE_DIR / "schema.json").read_text(encoding="utf-8")
        )
        self.assertEqual(schema["properties"]["schema_version"]["const"], 1)
        self.assertIn("commodities", schema["required"])

    def test_parser_matches_strict_schema_contract(self):
        raw = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        raw["schema_version"] = True
        with self.assertRaises(modulus_cli.ModelError):
            modulus_cli.parse_model(raw)

        raw = square_fan()
        del raw["name"]
        with self.assertRaises(modulus_cli.ModelError):
            modulus_cli.parse_model(raw)

        raw = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        raw["misspelled_option"] = True
        with self.assertRaises(modulus_cli.ModelError):
            modulus_cli.parse_model(raw)

        raw = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        raw["vertices"][0]["trace_density"] = None
        with self.assertRaises(modulus_cli.ModelError):
            modulus_cli.parse_model(raw)

    def test_analytic_square_fan_optimum_and_dual_flow(self):
        result = modulus_cli.run_self_test()
        self.assertAlmostEqual(result["densities"]["c"], 1.0, places=8)
        self.assertAlmostEqual(
            result["objective"]["lumped_conformal_area"],
            math.sqrt(3.0),
            places=8,
        )
        self.assertLess(result["objective"]["duality_gap"], 1e-8)
        self.assertGreater(
            result["solver"]["generated_path_constraints"], 0
        )
        for commodity in result["commodities"].values():
            self.assertGreaterEqual(commodity["slack"], -1e-8)
        self.assertTrue(
            any(
                path["multiplier"] > 0
                for path in result["dual_path_measure"]
            )
        )
        self.assertTrue(
            any(
                edge["total_multiplier"] > 0
                for edge in result["edge_flow"].values()
            )
        )

    def test_commodity_endpoints_require_trace_equations(self):
        raw = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        del raw["vertices"][0]["trace_density"]
        with self.assertRaises(modulus_cli.ModelError):
            modulus_cli.parse_model(raw)

    def test_relaxed_trace_free_mode(self):
        raw = square_fan(mode="relaxed")
        result = modulus_cli.solve_finite_model(modulus_cli.parse_model(raw))
        self.assertEqual(result["status"], "converged")
        self.assertEqual(result["trace_mode"], "relaxed")
        self.assertEqual(result["trace_equations"], [])
        self.assertIsNotNone(
            result["objective"]["unit_path_modulus_surrogate"]
        )

    def test_cli_writes_json_result(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "result.json"
            process = subprocess.run(
                [
                    sys.executable,
                    str(MODULE_DIR / "modulus_cli.py"),
                    "solve",
                    str(EXAMPLE),
                    "--output",
                    str(output),
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(process.returncode, 0, process.stderr)
            result = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(result["status"], "converged")
            self.assertIn("Finite falsification/discovery model", result["finite_model_warning"])

    def test_round_limit_reports_one_consistent_master_state(self):
        model = modulus_cli.load_model(EXAMPLE)
        result = modulus_cli.solve_finite_model(model, max_rounds=0)
        self.assertEqual(result["status"], "round_limit")
        self.assertFalse(result["objective"]["valid_constrained_optimum"])
        self.assertIsNone(result["objective"]["duality_gap"])
        self.assertEqual(result["solver"]["max_relative_path_shortfall"], 0.5)
        self.assertEqual(result["solver"]["generated_path_constraints"], 0)
        self.assertEqual(result["solver"]["total_master_constraints"], 1)
        self.assertIsNone(
            result["objective"]["unit_path_modulus_surrogate"]
        )

    def test_nonconverged_master_recomputes_final_paths(self):
        raw = square_fan(mode="relaxed")
        model = modulus_cli.parse_model(raw)
        result = modulus_cli.solve_finite_model(model, max_sweeps=1)
        self.assertEqual(result["status"], "master_not_converged")
        self.assertIsNone(
            result["objective"]["unit_path_modulus_surrogate"]
        )
        for commodity in model.commodities:
            distance, _, _ = modulus_cli.shortest_path(
                model,
                result["densities"],
                commodity.source,
                commodity.target,
            )
            self.assertAlmostEqual(
                result["commodities"][commodity.id]["distance"],
                distance,
            )

    def test_solver_rejects_nonfinite_controls(self):
        model = modulus_cli.load_model(EXAMPLE)
        for value in (math.nan, math.inf, 0.0, -1.0, 1.0):
            with self.assertRaises(modulus_cli.ModelError):
                modulus_cli.solve_finite_model(
                    model, separation_tolerance=value
                )
            with self.assertRaises(modulus_cli.ModelError):
                modulus_cli.solve_finite_model(model, dual_tolerance=value)
        with self.assertRaises(modulus_cli.ModelError):
            modulus_cli.solve_finite_model(model, max_rounds=-1)
        with self.assertRaises(modulus_cli.ModelError):
            modulus_cli.solve_finite_model(model, max_sweeps=0)

    def test_master_convergence_is_invariant_under_constraint_scaling(self):
        scale = 1.0e12 / math.sqrt(2.0)
        constraints = [
            modulus_cli.LinearConstraint(
                id="scaled",
                kind="test",
                row={0: scale, 1: scale},
                rhs=5.0e12,
            ),
            modulus_cli.LinearConstraint(
                id="x-floor",
                kind="test",
                row={0: 1.0},
                rhs=10.0,
            ),
        ]
        solution = modulus_cli.solve_master(
            [1.0, 1.0],
            constraints,
            boundary_constant=0.0,
            tolerance=1e-11,
        )
        self.assertTrue(solution.converged)
        self.assertAlmostEqual(solution.values[0], 10.0, places=9)
        self.assertAlmostEqual(solution.values[1], 0.0, places=9)
        self.assertAlmostEqual(solution.primal_objective, 50.0, places=8)
        self.assertLess(solution.duality_gap, 1e-8)

    def test_rescaled_square_fans(self):
        for mode in ("exact", "relaxed"):
            for scale in (1e-120, 1e-12, 1.0, 1e12, 1e120):
                with self.subTest(mode=mode, scale=scale):
                    model = modulus_cli.parse_model(square_fan(scale, mode))
                    result = modulus_cli.solve_finite_model(model)
                    self.assertEqual(result["status"], "converged")
                    objective, solver = result["objective"], result["solver"]
                    self.assertTrue(objective["valid_constrained_optimum"])
                    self.assertTrue(solver["final_paths_feasible"])
                    self.assertAlmostEqual(result["densities"]["c"], 1.0, places=9)
                    self.assertAlmostEqual(
                        objective["lumped_conformal_area"] / scale**2,
                        math.sqrt(3.0), places=9,
                    )
                    self.assertAlmostEqual(
                        objective["unit_path_modulus_surrogate"],
                        math.sqrt(3.0) / 4, places=9,
                    )
                    for path in result["commodities"].values():
                        self.assertLessEqual(
                            max(0, -path["slack"]) / path["minimum_length"],
                            solver["separation_tolerance"],
                        )
                    if mode == "exact":
                        self.assertEqual(solver["generated_path_constraints"], 2)
                        self.assertAlmostEqual(
                            result["free_vertex_path_occupation"]["c"] / scale**2,
                            2 * math.sqrt(3.0) / 3, places=9,
                        )

    def test_rescaled_master_rejects_premature_stop(self):
        # The trace constant can swamp the entire free objective.
        for scale, constant in ((1e-12, 0.0), (1e-12, 1e40), (1e12, 0.0)):
            with self.subTest(scale=scale, constant=constant):
                constraints = [
                    modulus_cli.LinearConstraint("x", "test", {0: scale}, scale),
                    modulus_cli.LinearConstraint(
                        "sum", "test", {0: scale, 1: scale}, 2 * scale
                    ),
                ]
                args = ([scale**2, scale**2], constraints, constant)
                first = modulus_cli.solve_master(*args, max_sweeps=1)
                self.assertFalse(first.converged)
                self.assertAlmostEqual(first.relative_gap, 0.4)
                self.assertAlmostEqual(first.normalized_complementarity, 0.4)
                self.assertAlmostEqual(first.max_normalized_projected_gradient, 1 / 3)
                result = modulus_cli.solve_master(*args)
                self.assertTrue(result.converged)
                for coordinate in result.values:
                    self.assertAlmostEqual(coordinate, 1.0, places=9)
                if not constant:
                    self.assertAlmostEqual(result.primal_objective / scale**2, 1.0)

    def test_mixed_row_scales_and_warm_start(self):
        constraints = [
            modulus_cli.LinearConstraint("sum", "test", {0: 1e-170, 1: 1e-170}, 2e-170),
            modulus_cli.LinearConstraint("floor", "test", {0: 1e170}, 1.5e170),
            modulus_cli.LinearConstraint("redundant", "test", {}, 0.0),
        ]
        solution = modulus_cli.solve_master(
            [1.0, 1.0], constraints, 0.0, initial_multipliers=[1e170]
        )
        self.assertTrue(solution.converged)
        self.assertAlmostEqual(solution.values[0], 1.5, places=9)
        self.assertAlmostEqual(solution.values[1], 0.5, places=9)
        self.assertAlmostEqual(solution.primal_objective, 1.25, places=9)

    def test_zero_floor_does_not_acquire_a_spurious_multiplier(self):
        scale = 1e40
        rows = [(6, 3, 2), (6, 6, 11), (1, 0, 12), (3, 3, 10), (0, 1, 0)]
        constraints = [
            modulus_cli.LinearConstraint(
                str(i), "test", {0: a * scale, 1: b * scale}, c * scale
            )
            for i, (a, b, c) in enumerate(rows)
        ]
        solution = modulus_cli.solve_master(
            [6 * scale**2, 7 * scale**2], constraints, 0.0, max_sweeps=10
        )
        self.assertTrue(solution.converged)
        self.assertAlmostEqual(solution.values[0], 12.0)
        self.assertEqual(solution.values[1], 0.0)
        self.assertEqual(solution.multipliers[-1], 0.0)

    def test_short_fixed_path_is_detected_at_tiny_scale(self):
        raw = square_fan(1e-12)
        raw["vertices"][-1]["trace_density"] = 0.0
        model = modulus_cli.parse_model(raw)
        with self.assertRaisesRegex(modulus_cli.ModelError, "fixed trace"):
            modulus_cli.solve_finite_model(model)

    def test_negative_slack_within_tolerance_is_visible(self):
        raw = square_fan(1e-12)
        raw["vertices"][-1]["trace_density"] = 1 - 1e-10
        model = modulus_cli.parse_model(raw)
        result = modulus_cli.solve_finite_model(model)
        self.assertEqual(result["status"], "converged")
        path = result["commodities"]["antipodal-02"]
        self.assertLess(path["slack"], 0.0)
        self.assertAlmostEqual(path["relative_shortfall"], 5e-11, delta=1e-15)
        self.assertIsNone(result["objective"]["duality_gap"])
        with self.assertRaises(modulus_cli.ModelError):
            modulus_cli.solve_finite_model(model, separation_tolerance=1e-12)

    def test_stricter_path_check_withholds_optimum(self):
        model = modulus_cli.parse_model(square_fan(1e-12, "relaxed"))
        result = modulus_cli.solve_finite_model(
            model, separation_tolerance=1e-14, dual_tolerance=1e-7
        )
        self.assertEqual(result["status"], "path_tolerance_not_met")
        self.assertFalse(result["solver"]["final_paths_feasible"])
        self.assertGreater(result["solver"]["max_relative_path_shortfall"], 1e-14)
        self.assertFalse(result["objective"]["valid_constrained_optimum"])
        self.assertIsNone(result["objective"]["unit_path_modulus_surrogate"])
        self.assertIsNone(result["objective"]["duality_gap"])

    def test_triangle_area_at_extreme_scales(self):
        # A subnormal area can lose several percent before the first sweep.
        with self.assertRaisesRegex(modulus_cli.ModelError, "area weight"):
            modulus_cli.parse_model(square_fan(1e-160))
        self.assertGreater(
            modulus_cli._triangle_area(1.0, 1.0, 1e-8, "thin"),
            0.0,
        )
        area = modulus_cli._triangle_area(1e80, 1e80, 1e80, "large")
        self.assertTrue(math.isfinite(area))
        self.assertAlmostEqual(area / 1e160, math.sqrt(3.0) / 4.0)

    def test_shortest_path_has_no_absolute_scale_cutoff(self):
        vertices = [
            modulus_cli.Vertex(vertex_id, 1.0)
            for vertex_id in ("a", "b", "c", "d")
        ]
        edges = [
            modulus_cli.Edge("ab", "a", "b", 1.0e-15),
            modulus_cli.Edge("bd", "b", "d", 1.001e-15),
            modulus_cli.Edge("ac", "a", "c", 1.5e-15),
            modulus_cli.Edge("cd", "c", "d", 0.0011e-15),
        ]
        adjacency = {vertex.id: [] for vertex in vertices}
        for index, edge in enumerate(edges):
            adjacency[edge.u].append((edge.v, index))
            adjacency[edge.v].append((edge.u, index))
        model = modulus_cli.FiniteModel(
            name="tiny-paths",
            trace_mode="relaxed",
            vertices=vertices,
            edges=edges,
            triangles=[],
            commodities=[],
            density_floor=0.0,
            area_weights={vertex.id: 1.0 for vertex in vertices},
            adjacency=adjacency,
            edge_index_by_id={edge.id: i for i, edge in enumerate(edges)},
        )
        distance, path, _ = modulus_cli.shortest_path(
            model,
            {vertex.id: 1.0 for vertex in vertices},
            "a",
            "d",
        )
        self.assertAlmostEqual(distance, 1.5011e-15, places=27)
        self.assertEqual(path, ("a", "c", "d"))


if __name__ == "__main__":
    unittest.main()
