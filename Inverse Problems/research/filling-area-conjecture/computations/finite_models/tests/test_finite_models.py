import json
import math
import tempfile
import unittest
from pathlib import Path

from computations.finite_models import visual_inversion, wall_criterion


HERE = Path(__file__).resolve().parent
MODULE_DIR = HERE.parent


class VisualInversionTests(unittest.TestCase):
    def test_monotone_fan(self):
        samples = visual_inversion.sample_map("monotone", 256)
        coefficients = visual_inversion.fourier_coefficients(samples)
        radius = 0.91
        self.assertAlmostEqual(
            visual_inversion.poisson_visual_area(coefficients, radius),
            radius**2,
            places=11,
        )
        self.assertIsNone(
            visual_inversion.smallest_inversion(samples, max_points=64)
        )

    def test_degree_three(self):
        samples = visual_inversion.sample_map("degree_three", 256)
        coefficients = visual_inversion.fourier_coefficients(samples)
        radius = 0.95
        self.assertAlmostEqual(
            visual_inversion.poisson_visual_area(coefficients, radius),
            3.0 * radius**6,
            places=10,
        )
        inversion = visual_inversion.smallest_inversion(samples, max_points=64)
        self.assertIsNotNone(inversion)
        self.assertLessEqual(inversion["minimum_gap_grid_steps"], 4)

    def test_interval_exchange_overrotates_and_localizes(self):
        result = visual_inversion.analyze_example(
            "interval_exchange", 2048, [0.995], inversion_points=96
        )
        spectral = result["areas"][0]["spectral_visual_area"]
        target = 1.0 + 3.0 * math.sqrt(3.0) / (4.0 * math.pi)
        self.assertGreater(spectral, 1.1)
        self.assertLess(abs(spectral - target), 0.08)
        self.assertLess(
            abs(result["areas"][0]["cross_check_error"]),
            0.01,
        )
        self.assertIsNotNone(result["smallest_sampled_inversion"])
        self.assertLess(
            result["smallest_sampled_inversion"]["minimum_gap_radians"],
            0.1,
        )

    def test_noninjective_step_counterexample_has_nonlocal_inversions(self):
        result = visual_inversion.analyze_example(
            "three_step_degree_three", 2048, [0.999], inversion_points=96
        )
        self.assertGreater(result["areas"][0]["spectral_visual_area"], 1.1)
        inversion = result["smallest_sampled_inversion"]
        self.assertIsNotNone(inversion)
        self.assertGreater(inversion["minimum_gap_radians"], 0.5)

    def test_public_area_helpers_validate_spectrum_and_radius(self):
        with self.assertRaises(ValueError):
            visual_inversion.poisson_visual_area([0.0j, 1.0j, 0.0j], 0.9)
        with self.assertRaises(ValueError):
            visual_inversion.poisson_polygon_area([0.0j, 1.0j, 0.0j], 0.9)
        with self.assertRaises(ValueError):
            visual_inversion.poisson_polygon_area([0.0j] * 8, 1.0)

    def test_inversion_search_requires_three_points_and_reports_subsampling(self):
        samples = visual_inversion.sample_map("degree_three", 256)
        with self.assertRaises(ValueError):
            visual_inversion.smallest_inversion(samples, max_points=2)
        result = visual_inversion.analyze_example(
            "degree_three", 256, [0.9], inversion_points=32
        )
        self.assertEqual(result["inversion_search_point_count"], 32)
        self.assertEqual(
            result["smallest_sampled_inversion"]["searched_point_count"],
            32,
        )


class WallCriterionTests(unittest.TestCase):
    def test_strict_equality_and_failure(self):
        fixture = MODULE_DIR / "example_walls.jsonl"
        records = [
            wall_criterion.evaluate_record(raw)
            for _, raw in wall_criterion.read_jsonl(fixture)
        ]
        strict, equality, failure = records
        self.assertTrue(strict["passes_strict_least_genus_target"])
        self.assertEqual(equality["comparison"], "equality")
        self.assertEqual(failure["comparison"], "fails")

    def test_crossing_representations_agree(self):
        pairs = [[0, 1], [0, 3], [2, 3]]
        count = wall_criterion.evaluate_record(
            {"id": "count", "n": 4, "k": 1, "crossing_count": 3}
        )
        explicit = wall_criterion.evaluate_record(
            {"id": "pairs", "n": 4, "k": 1, "crossing_pairs": pairs}
        )
        mask = wall_criterion.evaluate_record(
            {"id": "mask", "n": 4, "k": 1, "crossing_mask": 0b100101}
        )
        self.assertEqual(count["wall_crossing_count"], 3)
        self.assertEqual(explicit["wall_crossing_count"], 3)
        self.assertEqual(mask["wall_crossing_count"], 3)

    def test_malformed_pairs_rejected(self):
        with self.assertRaises(wall_criterion.WallRecordError):
            wall_criterion.evaluate_record(
                {
                    "id": "bad",
                    "n": 4,
                    "k": 1,
                    "crossing_pairs": [[0, 1], [1, 0]],
                }
            )

    def test_required_id_positive_loop_and_mask_bounds(self):
        with self.assertRaises(wall_criterion.WallRecordError):
            wall_criterion.evaluate_record(
                {"n": 4, "k": 1, "crossing_count": 3}
            )
        with self.assertRaises(wall_criterion.WallRecordError):
            wall_criterion.evaluate_record(
                {"id": "zero", "n": 4, "k": 0, "crossing_count": 3}
            )
        with self.assertRaises(wall_criterion.WallRecordError):
            wall_criterion.evaluate_record(
                {"id": "mask", "n": 4, "k": 1, "crossing_mask": 1 << 6}
            )
        large = wall_criterion.evaluate_record(
            {"id": "large", "n": 1_000_000, "k": 1, "crossing_mask": 0}
        )
        self.assertEqual(large["wall_crossing_count"], 0)

    def test_cli_output_is_an_array_with_or_without_indent(self):
        fixture = MODULE_DIR / "example_walls.jsonl"
        with tempfile.TemporaryDirectory() as directory:
            for indent in (None, "2"):
                output = Path(directory) / f"walls-{indent}.json"
                arguments = [str(fixture), "--output", str(output)]
                if indent is not None:
                    arguments.extend(["--indent", indent])
                self.assertEqual(wall_criterion.main(arguments), 0)
                payload = json.loads(output.read_text(encoding="utf-8"))
                self.assertIsInstance(payload, list)
                self.assertEqual(len(payload), 3)


if __name__ == "__main__":
    unittest.main()
