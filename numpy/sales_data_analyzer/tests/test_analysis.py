
import unittest
import numpy as np
from analysis import analyze_sales_data


class TestAnalyzeSalesData(unittest.TestCase):

    def setUp(self):
        self.records = [
            {
                "product": "Laptop",
                "region": "Addis Ababa",
                "quantity": 2,
                "unit_price": 800.0,
                "unit_cost": 600.0
            },
            {
                "product": "Phone",
                "region": "Oromia",
                "quantity": 3,
                "unit_price": 400.0,
                "unit_cost": 280.0
            }
        ]

    def test_revenue_calculation(self):
        results = analyze_sales_data(self.records)

        revenue = results[5]

        np.testing.assert_array_equal(revenue, [1600, 1200])

    def test_profit_calculation(self):
        results = analyze_sales_data(self.records)

        profit = results[6]

        np.testing.assert_array_equal(profit, [400, 360])

    def test_total_revenue(self):
        results = analyze_sales_data(self.records)

        self.assertEqual(results[7], 2800)

    def test_average_revenue(self):
        results = analyze_sales_data(self.records)

        self.assertEqual(results[8], 1400)

    def test_highest_revenue(self):
        results = analyze_sales_data(self.records)

        self.assertEqual(results[9], 1600)

    def test_total_profit(self):
        results = analyze_sales_data(self.records)

        self.assertEqual(results[10], 760)

    def test_average_profit(self):
        results = analyze_sales_data(self.records)

        self.assertEqual(results[11], 380)

    def test_highest_profit(self):
        results = analyze_sales_data(self.records)

        self.assertEqual(results[12], 400)


if __name__ == "__main__":
    unittest.main()
