# Sales Data Analyzer

A Python data analysis project that processes sales records from a CSV file, cleans invalid data, and performs numerical, product, and regional analysis using NumPy.

## Features

- Load sales records from CSV files.
- Clean and validate sales data.
- Identify and separate invalid records with rejection reasons.
- Calculate total revenue and profit.
- Calculate average and highest revenue and profit.
- Analyze sales performance by product.
- Analyze sales performance by region.
- Identify the most profitable and best-selling products and regions.
- Generate a formatted sales analysis report.

## Technologies Used

- Python 3
- NumPy
- CSV module
- pathlib
- unittest

## Project Structure

```text
sales_data_analyzer/
├── data/
│   └── sales.csv
├── reports/
├── src/
│   ├── load_data.py
│   ├── clean_data.py
│   ├── analysis.py
│   ├── product_analysis.py
│   ├── region_analysis.py
│   ├── report.py
│   └── main.py
└── tests/
    ├── test_load_data.py
    ├── test_clean_data.py
    ├── test_analysis.py
    ├── test_product_analysis.py
    ├── test_region_analysis.py
    └── test_report.py
```

## Installation

Install NumPy:

```bash
pip install numpy
```

## Run the Project

From the main repository directory:

```bash
python numpy/sales_data_analyzer/src/main.py
```

## Run Tests

In PowerShell, configure the Python module path:

```powershell
$env:PYTHONPATH = "numpy\sales_data_analyzer\src"
```

Run all tests:

```powershell
python -m unittest discover -s numpy/sales_data_analyzer/tests -p "test_*.py" -v
```

## Data Validation

The project rejects records with invalid data, including:

- Missing unit prices.
- Invalid numerical values.
- Zero or negative quantities.
- Zero or negative prices and costs.

Rejected records are displayed with their reasons.

## Learning Objectives

This project demonstrates practical use of Python functions, modules, CSV processing, exception handling, NumPy arrays, Boolean indexing, data aggregation, and unit testing.

## Author

Asres Muntaye