
import unittest
import tempfile
import csv
from pathlib import Path
from load_data import load_sales_data


class TestLoadSalesData(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            suffix=".csv",
            delete=False
        )

        self.writer = csv.DictWriter(
            self.temp_file,
            fieldnames=[
                "order_id", "product", "quantity",
                "unit_price", "unit_cost", "region"
            ]
        )

        self.writer.writeheader()
        self.writer.writerow({
            "order_id": "1001",
            "product": "Laptop",
            "quantity": "2",
            "unit_price": "800",
            "unit_cost": "600",
            "region": "Addis Ababa"
        })
        self.temp_file.close()

    def tearDown(self):
        Path(self.temp_file.name).unlink()

    def test_load_records(self):
        records = load_sales_data(self.temp_file.name)

        self.assertEqual(len(records), 1)

    def test_load_record_values(self):
        records = load_sales_data(self.temp_file.name)

        self.assertEqual(records[0]["product"], "Laptop")
        self.assertEqual(records[0]["quantity"], "2")

    def test_empty_csv(self):
        with open(self.temp_file.name, "w", encoding="utf-8") as csv_file:
            csv_file.write(
                "order_id,product,quantity,unit_price,unit_cost,region\n"
            )

        records = load_sales_data(self.temp_file.name)

        self.assertEqual(len(records), 0)


if __name__ == "__main__":
    unittest.main()