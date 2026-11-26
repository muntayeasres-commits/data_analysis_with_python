import csv
from pathlib import Path
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "sales.csv"
def load_sales_data(file_path):
    with open(file_path, "r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        raw_records = []
        for row in reader:
            raw_records.append(row.copy())
    return raw_records
sales_records = load_sales_data(file_path)