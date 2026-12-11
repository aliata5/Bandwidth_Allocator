import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from allocator import User, allocate_bandwidth


class AllocatorTests(unittest.TestCase):
    def test_priority_weighted_split(self):
        result = allocate_bandwidth(40, [User("A", 100, 1), User("B", 100, 3)])
        self.assertAlmostEqual(result[0]["allocated_mbps"], 10)
        self.assertAlmostEqual(result[1]["allocated_mbps"], 30)

    def test_demand_caps_and_redistribution(self):
        result = allocate_bandwidth(50, [User("A", 5, 1), User("B", 100, 1)])
        self.assertAlmostEqual(result[0]["allocated_mbps"], 5)
        self.assertAlmostEqual(result[1]["allocated_mbps"], 45)

    def test_capacity_exceeds_total_demand(self):
        result = allocate_bandwidth(100, [User("A", 10, 1), User("B", 20, 2)])
        self.assertAlmostEqual(sum(x["allocated_mbps"] for x in result), 30)

    def test_zero_bandwidth(self):
        result = allocate_bandwidth(0, [User("A", 10, 1)])
        self.assertEqual(result[0]["allocated_mbps"], 0)

    def test_invalid_priority(self):
        with self.assertRaises(ValueError):
            allocate_bandwidth(10, [User("A", 5, 0)])

    def test_never_exceeds_capacity(self):
        result = allocate_bandwidth(17, [User("A", 50, 1), User("B", 50, 2), User("C", 50, 4)])
        self.assertLessEqual(sum(x["allocated_mbps"] for x in result), 17.000001)


if __name__ == "__main__":
    unittest.main()
