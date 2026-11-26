import numpy as np
def analyze_regions(regions, revenue, profit):
    unique_regions = np.unique(regions)
    region_results = []
    highest_revenue = 0
    highest_revenue_regions = []
    highest_profit = 0
    highest_profit_regions = []
    highest_average_profit = 0
    highest_average_profit_regions = []
    most_sales = 0
    most_selling_regions = []
    for region in unique_regions:
        region_mask = regions == region
        region_revenue = revenue[region_mask]
        region_profit = profit[region_mask]
        region_total_revenue = np.sum(region_revenue)
        region_total_profit = np.sum(region_profit)
        number_of_sales = np.sum(region_mask)
        average_region_revenue = region_total_revenue / number_of_sales
        average_region_profit = region_total_profit / number_of_sales
        region_results.append({
    "region": region,
    "number_of_sales": number_of_sales,
    "total_revenue": region_total_revenue,
    "average_revenue": average_region_revenue,
    "total_profit": region_total_profit,
    "average_profit": average_region_profit
                            })
        if region_total_revenue > highest_revenue:
            highest_revenue = region_total_revenue
            highest_revenue_regions = [region]
        elif region_total_revenue == highest_revenue:
            highest_revenue_regions.append(region)
        if region_total_profit > highest_profit:
            highest_profit = region_total_profit
            highest_profit_regions = [region]
        elif region_total_profit == highest_profit:
            highest_profit_regions.append(region)
        if average_region_profit > highest_average_profit:
            highest_average_profit = average_region_profit
            highest_average_profit_regions = [region]
        elif average_region_profit == highest_average_profit:
            highest_average_profit_regions.append(region)
        if number_of_sales > most_sales:
            most_sales = number_of_sales
            most_selling_regions = [region]
        elif number_of_sales == most_sales:
            most_selling_regions.append(region)
    return (
    region_results,
    highest_revenue_regions,
    highest_profit_regions,
    highest_average_profit_regions,
    most_selling_regions
)