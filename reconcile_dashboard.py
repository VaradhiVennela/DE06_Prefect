
import duckdb

DB_PATH = r"D:\customer_analytics.duckdb"

con = duckdb.connect(DB_PATH, read_only=True)

print("=" * 60)
print("DAY 16 - DASHBOARD SQL RECONCILIATION")
print("=" * 60)

# 1. Overview KPIs
overview_query = """
SELECT
    SUM(total_transactions) AS total_transactions,
    SUM(total_quantity) AS total_quantity,
    SUM(returned_transactions) AS returned_transactions,
    SUM(average_discount * total_transactions)
        / NULLIF(SUM(total_transactions), 0) AS weighted_average_discount,
    SUM(returned_transactions) * 100.0
        / NULLIF(SUM(total_transactions), 0) AS return_rate
FROM sales_summary
"""

print("\n1. OVERVIEW KPIs")
print(con.execute(overview_query).fetchdf().to_string(index=False))

# 2. Customer KPIs
customer_query = """
SELECT
    COUNT(*) AS total_customers,
    ROUND(AVG(age), 2) AS average_age,
    COUNT(DISTINCT city) AS unique_cities,
    COUNT(DISTINCT gender) AS gender_categories
FROM dim_customer
"""

print("\n2. CUSTOMER KPIs")
print(con.execute(customer_query).fetchdf().to_string(index=False))

# 3. Product-level reconciliation
product_query = """
SELECT
    COUNT(*) AS sales_summary_rows,
    COUNT(DISTINCT product_id) AS products,
    COUNT(DISTINCT store_id) AS stores,
    SUM(total_transactions) AS transactions,
    SUM(total_quantity) AS quantity,
    SUM(returned_transactions) AS returns
FROM sales_summary
"""

print("\n3. PRODUCT AND SALES COVERAGE")
print(con.execute(product_query).fetchdf().to_string(index=False))

# 4. Product dimension join validation
join_query = """
SELECT
    COUNT(*) AS joined_rows,
    COUNT(DISTINCT s.product_id) AS matched_products
FROM sales_summary s
INNER JOIN dim_product p
    ON s.product_id = p.product_id
"""

print("\n4. PRODUCT JOIN VALIDATION")
print(con.execute(join_query).fetchdf().to_string(index=False))

# 5. Top 5 products
top_products_query = """
SELECT
    product_id,
    SUM(total_transactions) AS transactions,
    SUM(total_quantity) AS quantity,
    SUM(returned_transactions) AS returns
FROM sales_summary
GROUP BY product_id
ORDER BY quantity DESC
LIMIT 5
"""

print("\n5. TOP 5 PRODUCTS")
print(con.execute(top_products_query).fetchdf().to_string(index=False))

print("\n" + "=" * 60)
print("RECONCILIATION QUERIES COMPLETED")
print("=" * 60)

con.close()
