
def clean_sales_data(sales_records):
    clean_records = []
    rejected_records = []

    for row in sales_records:
        row = row.copy()

        row["unit_price"] = row["unit_price"].strip()
        row["quantity"] = row["quantity"].strip()
        row["unit_cost"] = row["unit_cost"].strip()

        is_valid = True
        rejection_reasons = []

        if row["unit_price"] == "":
            rejection_reasons.append("Missing unit price")
            is_valid = False
        else:
            try:
                row["unit_price"] = float(row["unit_price"])
            except ValueError:
                rejection_reasons.append("Invalid unit price")
                is_valid = False

        if row["quantity"] == "":
            rejection_reasons.append("Missing quantity")
            is_valid = False
        else:
            try:
                row["quantity"] = int(row["quantity"])
            except ValueError:
                rejection_reasons.append("Invalid quantity")
                is_valid = False

        if row["unit_cost"] == "":
            rejection_reasons.append("Missing unit cost")
            is_valid = False
        else:
            try:
                row["unit_cost"] = float(row["unit_cost"])
            except ValueError:
                rejection_reasons.append("Invalid unit cost")
                is_valid = False

        if isinstance(row["unit_price"], float) and row["unit_price"] <= 0:
            rejection_reasons.append("Unit price must be greater than zero")
            is_valid = False

        if isinstance(row["quantity"], int) and row["quantity"] <= 0:
            rejection_reasons.append("Quantity must be greater than zero")
            is_valid = False

        if isinstance(row["unit_cost"], float) and row["unit_cost"] <= 0:
            rejection_reasons.append("Unit cost must be greater than zero")
            is_valid = False

        if is_valid:
            clean_records.append(row)
        else:
            row["rejection_reason"] = rejection_reasons
            rejected_records.append(row)

    return clean_records, rejected_records
