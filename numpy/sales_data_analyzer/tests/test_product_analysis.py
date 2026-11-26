
import unittest
import numpy as np
from product_analysis import analyze_products


class TestAnalyzeProducts(unittest.TestCase):

    def setUp(self):
        self.products = np.array([
            "Laptop", "Laptop", "Phone", "Phone", "Desk"
        ])

        self.revenue = np.array([
            1600, 800, 1200, 400, 500
        ])

        self.profit = np.array([
            400, 200, 360, 120, 180
        ])

    def test_product_count(self):
        results = analyze_products(
            self.products, self.revenue, self.profit
        )

        product_results = results[0]

        self.assertEqual(len(product_results), 3)

    def test_laptop_total_revenue(self):
        results = analyze_products(
            self.products, self.revenue, self.profit
        )

        laptop = next(
            item for item in results[0]
            if item["product"] == "Laptop"
        )

        self.assertEqual(laptop["total_revenue"], 2400)

    def test_laptop_total_profit(self):
        results = analyze_products(
            self.products, self.revenue, self.profit
        )

        laptop = next(
            item for item in results[0]
            if item["product"] == "Laptop"
        )

        self.assertEqual(laptop["total_profit"], 600)

    def test_most_profitable_products(self):
        results = analyze_products(
            self.products, self.revenue, self.profit
        )

        self.assertEqual(results[1], ["Laptop"])

    def test_highest_average_profit_products(self):
        results = analyze_products(
            self.products, self.revenue, self.profit
        )

        self.assertEqual(results[2], ["Laptop"])

    def test_most_selling_products(self):
        results = analyze_products(
            self.products, self.revenue, self.profit
        )

        self.assertEqual(
            set(results[3]),
            {"Laptop", "Phone"}
        )


if __name__ == "__main__":
    unittest.main()
