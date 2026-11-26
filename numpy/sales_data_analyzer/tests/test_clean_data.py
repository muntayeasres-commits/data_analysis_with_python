import unittest
from clean_data import clean_sales_data
class TestCleanSalesData(unittest.TestCase):
    def test_valid_record(self):
        sales_records = [
    {
        "order_id": "1001",
        "product": "Laptop",
        "quantity": "2",
        "unit_price": "800",
        "unit_cost": "600",
        "region": "Addis Ababa"
    }
]
        clean_records, rejected_records = clean_sales_data(sales_records)
        self.assertEqual(len(clean_records), 1)
        self.assertEqual(len(rejected_records), 0)
        self.assertIsInstance(clean_records[0]["quantity"], int)
        self.assertIsInstance(clean_records[0]["unit_price"], float)
        self.assertEqual(clean_records[0]["quantity"], 2)
        self.assertEqual(clean_records[0]["unit_price"], 800.0)
        self.assertEqual(clean_records[0]["unit_cost"], 600.0)
    def test_negative_quantity(self):
        sales_records = [
            {
                "order_id": "1009",
                "product": "Chair",
                "quantity": "-2",
                "unit_price": "75",
                "unit_cost": "45",
                "region": "Addis Ababa"
            }
        ]

        clean_records, rejected_records = clean_sales_data(sales_records)

        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)
    def test_missing_price(self):
        sales_records = [
            {
                "order_id": "1012",
                "product": "Phone",
                "quantity": "1",
                "unit_price": "",
                "unit_cost": "280",
                "region": "Addis Ababa"
            }
        ]

        clean_records, rejected_records = clean_sales_data(sales_records)

        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)
    def test_zero_quantity(self):
        sales_records = [
            {
                "order_id": "1012",
                "product": "Phone",
                "quantity": "0",
                "unit_price": "400",
                "unit_cost": "280",
                "region": "Addis Ababa"
            }
        ]
        clean_records, rejected_records = clean_sales_data(sales_records)
        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)
    def test_invalid_quantity(self):
        sales_records = [
            {
                "order_id": "1012",
                "product": "Phone",
                "quantity": "abc",
                "unit_price": "400",
                "unit_cost": "280",
                "region": "Addis Ababa"
            }
        ]
        clean_records, rejected_records = clean_sales_data(sales_records)
        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)
    def test_invalid_unit_price(self):
        sales_records = [
            {
                "order_id": "1012",
                "product": "Phone",
                "quantity": "2",
                "unit_price": "abc",
                "unit_cost": "280",
                "region": "Addis Ababa"
            }
        ]
        clean_records, rejected_records = clean_sales_data(sales_records)
        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)
    def test_invalid_unit_cost(self):
        sales_records = [
            {
                "order_id": "1012",
                "product": "Phone",
                "quantity": "2",
                "unit_price": "400",
                "unit_cost": "abc",
                "region": "Addis Ababa"
            }
        ]
        clean_records, rejected_records = clean_sales_data(sales_records)
        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)
    
    def test_zero_unit_price(self):
        sales_records = [
            {
                "order_id": "1016",
                "product": "Laptop",
                "quantity": "2",
                "unit_price": "0",
                "unit_cost": "600",
                "region": "Addis Ababa"
            }
        ]

        clean_records, rejected_records = clean_sales_data(sales_records)

        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)

    def test_negative_unit_price(self):
        sales_records = [
            {
                "order_id": "1017",
                "product": "Laptop",
                "quantity": "2",
                "unit_price": "-800",
                "unit_cost": "600",
                "region": "Addis Ababa"
            }
        ]

        clean_records, rejected_records = clean_sales_data(sales_records)

        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)

    def test_zero_unit_cost(self):
        sales_records = [
            {
                "order_id": "1018",
                "product": "Laptop",
                "quantity": "2",
                "unit_price": "800",
                "unit_cost": "0",
                "region": "Addis Ababa"
            }
        ]

        clean_records, rejected_records = clean_sales_data(sales_records)

        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)

    def test_negative_unit_cost(self):
        sales_records = [
            {
                "order_id": "1019",
                "product": "Laptop",
                "quantity": "2",
                "unit_price": "800",
                "unit_cost": "-600",
                "region": "Addis Ababa"
            }
        ]

        clean_records, rejected_records = clean_sales_data(sales_records)

        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)

    def test_multiple_invalid_fields(self):
        sales_records = [
            {
                "order_id": "1020",
                "product": "Laptop",
                "quantity": "abc",
                "unit_price": "",
                "unit_cost": "xyz",
                "region": "Addis Ababa"
            }
        ]

        clean_records, rejected_records = clean_sales_data(sales_records)

        self.assertEqual(len(clean_records), 0)
        self.assertEqual(len(rejected_records), 1)
        self.assertEqual(
            rejected_records[0]["rejection_reason"],
            ["Missing unit price", "Invalid quantity", "Invalid unit cost"]
        )
if __name__ == "__main__":
    unittest.main()