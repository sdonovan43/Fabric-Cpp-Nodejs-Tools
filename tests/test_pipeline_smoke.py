"""End-to-end smoke test: generate messy data, run the medallion pipeline,
and assert the deterministic counts produced by the reference run (seed 42).
"""
import tempfile
import unittest
from pathlib import Path

from fabric_tools import generate_data, pipeline

EXPECTED_QUARANTINE = {"bad_date": 81, "null_price": 60, "bad_qty": 39}
EXPECTED_TOTAL_REVENUE = 1_689_914.49


class PipelineSmokeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        root = Path(cls._tmp.name)
        cls.raw = root / "orders_raw.csv"
        generate_data.write_csv(generate_data.generate_orders(), cls.raw)
        cls.s = pipeline.run_pipeline(cls.raw, root)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def test_row_counts(self):
        self.assertEqual(self.s["raw"], 5330)
        self.assertEqual(self.s["bronze"], 5330)
        self.assertEqual(self.s["silver"], 5000)

    def test_quarantine_breakdown(self):
        self.assertEqual(self.s["quarantine"], EXPECTED_QUARANTINE)

    def test_gold_layer(self):
        self.assertEqual(self.s["gold_days"], 331)
        self.assertEqual(self.s["gold_products"], 7)
        self.assertAlmostEqual(self.s["total_revenue"], EXPECTED_TOTAL_REVENUE, places=2)


if __name__ == "__main__":
    unittest.main()
