
def generate_report(
    total_revenue, average_revenue, highest_revenue,
    total_profit, average_profit, highest_profit,
    product_results, most_profitable_products,
    highest_average_profit_products, most_selling_products,
    region_results, highest_revenue_regions,
    highest_profit_regions, highest_average_profit_regions,
    most_selling_regions, rejected_records
):
    print("SALES ANALYSIS REPORT")
    print(f"Total revenue: {total_revenue:.2f} ETB")
    print(f"Total profit: {total_profit:.2f} ETB")
    print(f"Average revenue: {average_revenue:.2f} ETB")
    print(f"Highest revenue: {highest_revenue:.2f} ETB")
    print(f"Average profit: {average_profit:.2f} ETB")
    print(f"Highest profit: {highest_profit:.2f} ETB")
    print("\nPRODUCT ANALYSIS")
    for result in product_results:
        print("Product:", result["product"])
        print("Number of sales:", result["number_of_sales"])
        print(f"Total revenue: {result['total_revenue']:.2f} ETB")
        print(f"Average revenue: {result['average_revenue']:.2f} ETB")
        print(f"Total profit: {result['total_profit']:.2f} ETB")
        print(f"Average profit: {result['average_profit']:.2f} ETB")
        print()
    print("Most profitable products:", ", ".join(most_profitable_products))
    print("Highest average profit products:", ", ".join(highest_average_profit_products))
    print("Most selling products:", ", ".join(most_selling_products))
    print("\nREGIONAL ANALYSIS")
    for result in region_results:
        print("Region:", result["region"])
        print("Number of sales:", result["number_of_sales"])
        print(f"Total revenue: {result['total_revenue']:.2f} ETB")
        print(f"Average revenue: {result['average_revenue']:.2f} ETB")
        print(f"Total profit: {result['total_profit']:.2f} ETB")
        print(f"Average profit: {result['average_profit']:.2f} ETB")
        print()
    print("Highest revenue regions:", ", ".join(highest_revenue_regions))
    print("Highest profit regions:", ", ".join(highest_profit_regions))
    print("Highest average profit regions:", ", ".join(highest_average_profit_regions))
    print("Most selling regions:", ", ".join(most_selling_regions))
    print("\nREJECTED RECORDS")
    for record in rejected_records:
        print("Order ID:", record["order_id"])
        print("Product:", record["product"])
        print("Reasons:", ", ".join(record["rejection_reason"]))
        print()
