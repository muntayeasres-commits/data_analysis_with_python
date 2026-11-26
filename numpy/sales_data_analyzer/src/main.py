from load_data import load_sales_data, file_path
from clean_data import clean_sales_data
from analysis import analyze_sales_data
from product_analysis import analyze_products
from region_analysis import analyze_regions
from report import generate_report
sales_records = load_sales_data(file_path)
clean_records, rejected_records = clean_sales_data(sales_records)
(
    products, regions, quantities, unit_prices, unit_costs,
    revenue, profit,
    total_revenue, average_revenue, highest_revenue,
    total_profit, average_profit, highest_profit
) = analyze_sales_data(clean_records)
product_results, most_profitable_products,highest_average_profit_products,most_selling_products = analyze_products(
    products, revenue, profit
)
(
    region_results,
    highest_revenue_regions,
    highest_profit_regions,
    highest_average_profit_regions,
    most_selling_regions
) = analyze_regions(regions, revenue, profit)
generate_report(
    total_revenue,
    average_revenue,
    highest_revenue,
    total_profit,
    average_profit,
    highest_profit,
    product_results,
    most_profitable_products,
    highest_average_profit_products,
    most_selling_products,
    region_results,
    highest_revenue_regions,
    highest_profit_regions,
    highest_average_profit_regions,
    most_selling_regions,
    rejected_records
)