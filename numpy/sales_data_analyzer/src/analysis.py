import numpy as np
def analyze_sales_data(clean_records):
    products = np.array([row["product"] for row in clean_records])
    quantities = np.array([row["quantity"] for row in clean_records])
    unit_prices = np.array([row["unit_price"] for row in clean_records])
    unit_costs = np.array([row["unit_cost"] for row in clean_records])
    regions = np.array([row["region"] for row in clean_records])
    revenue = quantities * unit_prices
    profit = quantities * (unit_prices - unit_costs)
    total_revenue = np.sum(revenue)
    average_revenue = np.mean(revenue)
    highest_revenue = np.max(revenue)
    total_profit = np.sum(profit)
    average_profit = np.mean(profit)
    highest_profit = np.max(profit)
    return (
    products, regions, quantities, unit_prices, unit_costs,
    revenue, profit,
    total_revenue, average_revenue, highest_revenue,
    total_profit, average_profit, highest_profit
)