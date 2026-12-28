# Sales Data Analyzer — Python & NumPy

A Python-based sales data analysis application that reads sales records from CSV files, validates and cleans the data, performs numerical analysis using NumPy, and generates detailed business performance reports.

The project analyzes sales performance by product and region, calculates revenue and profit, identifies top performers, and reports rejected records with their validation reasons.

## Key Features

- **CSV Data Processing:** Load sales records from CSV files.
- **Data Cleaning and Validation:** Detect missing, invalid, zero, and negative values.
- **Revenue and Profit Analysis:** Calculate total, average, and highest revenue and profit.
- **Product Analysis:** Compare product performance and identify the most profitable and best-selling products.
- **Regional Analysis:** Evaluate sales and profit performance across regions.
- **Data Rejection Reporting:** Separate invalid records and display the reasons for rejection.
- **Automated Reporting:** Generate a formatted sales analysis report in the terminal.
- **Unit Testing:** Verify application functionality using Python's unittest framework.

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

Clone the repository:

```bash
git clone https://github.com/muntayeasres-commits/data_analysis_with_python.git
```

Install NumPy:

```bash
pip install numpy
```

## Run the Project

Navigate to the repository directory and run:

```bash
python numpy/sales_data_analyzer/src/main.py
```

The application processes the sales CSV file and prints the analysis report in the terminal.

## Run Tests

From the main repository directory, configure the Python module path in Git Bash:

```bash
export PYTHONPATH="$(pwd -W)/numpy/sales_data_analyzer/src"
```

Run the tests:

```bash
python -m unittest discover -s numpy/sales_data_analyzer/tests -p "test_*.py" -v
```

**Latest verified test result: 37 tests passed.**

## Sample Analysis Results

The application was tested using the included sample sales dataset.

| Metric | Result |
|---|---:|
| Total Revenue | 8,625 ETB |
| Total Profit | 2,650 ETB |
| Average Revenue per Sale | 663.46 ETB |
| Average Profit per Sale | 203.85 ETB |
| Highest Revenue per Sale | 1,600 ETB |
| Highest Profit per Sale | 400 ETB |
| Valid Sales Records | 13 |
| Rejected Records | 2 |

### Product Insights

- Laptop generated the highest total profit: 1,000 ETB.
- Laptop also had the highest average profit per sale: 333.33 ETB.
- Desk, Headphones, and Laptop tied for the highest number of sales.

### Regional Insights

- Oromia generated the highest total revenue: 2,650 ETB.
- Oromia generated the highest total profit: 910 ETB.
- Addis Ababa had the highest average profit per sale: 260 ETB.
- Amhara and Oromia tied for the highest number of sales.

### Data Validation Examples

The application identified and rejected invalid records, including:

- Order 1009: Quantity must be greater than zero.
- Order 1012: Missing unit price.

## Skills Demonstrated

This project demonstrates practical experience with:

- Python programming and modular application design.
- NumPy arrays and numerical calculations.
- Boolean indexing and data aggregation.
- CSV file processing.
- Data validation and exception handling.
- Business and sales performance analysis.
- Unit testing with unittest.

## Author

**Asres Muntaye**

GitHub: [muntayeasres-commits](https://github.com/muntayeasres-commits)

Project Repository: [Sales Data Analyzer](https://github.com/muntayeasres-commits/data_analysis_with_python)
