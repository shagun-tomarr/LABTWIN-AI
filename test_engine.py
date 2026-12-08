import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import calculate_gain, compare_gains, diagnose_evidence, analyze_experiment


class TestLabTwinEngine(unittest.TestCase):
    def test_gain(self):
        self.assertAlmostEqual(calculate_gain(0.1, 1.0), 10.0)
        self.assertAlmostEqual(calculate_gain(0.1, 0.12), 1.2)

    def test_invalid_input_voltage(self):
        with self.assertRaises(ValueError):
            calculate_gain(0, 1)

    def test_compare(self):
        diff, error = compare_gains(10.0, 1.2)
        self.assertAlmostEqual(diff, 8.8)
        self.assertAlmostEqual(error, 88.0)

    def test_evidence_next_question(self):
        hypotheses, next_question = diagnose_evidence({
            "supply": "Verified",
            "bias": "Not checked",
            "components": "Not checked",
            "measurement": "Verified",
        })
        self.assertIn("base-emitter", next_question)
        self.assertTrue(hypotheses)

    def test_analysis_report(self):
        report, record = analyze_experiment(
            0.1, 1.0, 0.12,
            "Verified", "Needs attention", "Not checked", "Verified"
        )
        self.assertIn("Percentage error", report)
        self.assertIsNotNone(record)
        self.assertEqual(record["verification_status"], "unverified")


if __name__ == "__main__":
    unittest.main()
