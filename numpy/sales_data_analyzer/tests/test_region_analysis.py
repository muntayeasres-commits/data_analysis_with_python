
import unittest
import numpy as np
from region_analysis import analyze_regions


class TestAnalyzeRegions(unittest.TestCase):

    def setUp(self):
        self.regions = np.array([
            "Addis Ababa", "Addis Ababa",
            "Oromia", "Oromia", "Amhara"
        ])

        self.revenue = np.array([
            1000, 900, 1500, 1000, 500
        ])

        self.profit = np.array([
            300, 200, 500, 400, 150
        ])

    def test_region_count(self):
        results = analyze_regions(
            self.regions, self.revenue, self.profit
        )

        self.assertEqual(len(results[0]), 3)

    def test_oromia_total_revenue(self):
        results = analyze_regions(
            self.regions, self.revenue, self.profit
        )

        oromia = next(
            item for item in results[0]
            if item["region"] == "Oromia"
        )

        self.assertEqual(oromia["total_revenue"], 2500)

    def test_oromia_total_profit(self):
        results = analyze_regions(
            self.regions, self.revenue, self.profit
        )

        oromia = next(
            item for item in results[0]
            if item["region"] == "Oromia"
        )

        self.assertEqual(oromia["total_profit"], 900)

    def test_highest_revenue_region(self):
        results = analyze_regions(
            self.regions, self.revenue, self.profit
        )

        self.assertEqual(results[1], ["Oromia"])

    def test_highest_profit_region(self):
        results = analyze_regions(
            self.regions, self.revenue, self.profit
        )

        self.assertEqual(results[2], ["Oromia"])

    def test_highest_average_profit_region(self):
        results = analyze_regions(
            self.regions, self.revenue, self.profit
        )

        self.assertEqual(results[3], ["Oromia"])

    def test_most_selling_regions(self):
        results = analyze_regions(
            self.regions, self.revenue, self.profit
        )

        self.assertEqual(
            set(results[4]),
            {"Addis Ababa", "Oromia"}
        )


if __name__ == "__main__":
    unittest.main()
