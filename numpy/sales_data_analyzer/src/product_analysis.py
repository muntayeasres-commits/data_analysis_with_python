import numpy as np
def analyze_products(products, revenue, profit):
    unique_product=np.unique(products)
    highest_product_profit = 0
    most_profitable_products = []
    product_results = []
    highest_average_profit = 0
    highest_average_profit_products = []
    most_sales = 0
    most_selling_products = []
    for product in unique_product:
        product_mask = products == product
        product_revenue = revenue[product_mask]
        product_profit=profit[product_mask]
        product_total_revenue = np.sum(product_revenue)
        product_total_profit = np.sum(product_profit)
        number_of_sales = np.sum(product_mask)
        average_product_revenue = product_total_revenue / number_of_sales
        average_product_profit = product_total_profit / number_of_sales
        product_results.append({
    "product": product,
    "number_of_sales": number_of_sales,
    "total_revenue": product_total_revenue,
    "average_revenue": average_product_revenue,
    "total_profit": product_total_profit,
    "average_profit": average_product_profit
                            })
        if product_total_profit>highest_product_profit:
            highest_product_profit=product_total_profit
            most_profitable_products=[product]
        elif product_total_profit==highest_product_profit:
            most_profitable_products.append(product)
        if average_product_profit>highest_average_profit:
            highest_average_profit=average_product_profit
            highest_average_profit_products = [product]
        elif average_product_profit == highest_average_profit:
            highest_average_profit_products.append(product)
        if number_of_sales>most_sales:
            most_sales=number_of_sales
            most_selling_products=[product]
        elif number_of_sales == most_sales:
            most_selling_products.append(product)
    return (
    product_results,
    most_profitable_products,
    highest_average_profit_products,
    most_selling_products
)

