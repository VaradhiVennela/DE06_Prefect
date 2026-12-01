
def transform_customers(customers):
    cleaned_customers = []
    seen_ids = set()

    for customer in customers:

        # Check for null values
        if customer["id"] is None or customer["name"] is None:
            continue

        # Remove duplicate customer IDs
        if customer["id"] in seen_ids:
            continue

        seen_ids.add(customer["id"])

        cleaned_customers.append(customer)

    return cleaned_customers
