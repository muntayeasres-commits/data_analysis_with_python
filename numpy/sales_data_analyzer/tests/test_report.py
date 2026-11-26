import unittest
from unittest.mock import patch
from report import generate_report


class TestGenerateReport(unittest.TestCase):

    def test_report_content(self):
        with patch("builtins.print") as mock_print:
            generate_report(
                1000, 500, 800,
                400, 200, 300,
                [
                    {
                        "product": "Laptop",
                        "number_of_sales": 2,
                        "total_revenue": 1000,
                        "average_revenue": 500,
                        "total_profit": 400,
                        "average_profit": 200
                    }
                ],
                ["Laptop"],
                ["Laptop"],
                ["Laptop"],
                [
                    {
                        "region": "Addis Ababa",
                        "number_of_sales": 2,
                        "total_revenue": 1000,
                        "average_revenue": 500,
                        "total_profit": 400,
                        "average_profit": 200
                    }
                ],
                ["Addis Ababa"],
                ["Addis Ababa"],
                ["Addis Ababa"],
                ["Addis Ababa"],
                [
                    {
                        "order_id": "1009",
                        "product": "Chair",
                        "rejection_reason": [
                            "Quantity must be greater than zero"
                        ]
                    }
                ]
            )

        printed_output = "\n".join(
            " ".join(str(value) for value in call.args)
            for call in mock_print.call_args_list
        )

        self.assertIn("SALES ANALYSIS REPORT", printed_output)
        self.assertIn("PRODUCT ANALYSIS", printed_output)
        self.assertIn("REGIONAL ANALYSIS", printed_output)
        self.assertIn("REJECTED RECORDS", printed_output)
        self.assertIn("Most profitable products: Laptop", printed_output)
        self.assertIn("Order ID: 1009", printed_output)


if __name__ == "__main__":
    unittest.main()

