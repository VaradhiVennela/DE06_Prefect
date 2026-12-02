import duckdb

con = duckdb.connect(r"D:\customer_analytics.duckdb", read_only=True)

queries = {
    "CUSTOMER FILTER VALUES": """
        SELECT
            COUNT(DISTINCT city) AS cities,
            COUNT(DISTINCT gender) AS gender_categories,
            MIN(age) AS minimum_age,
            MAX(age) AS maximum_age,
            COUNT(*) FILTER (WHERE age IS NULL) AS missing_age
        FROM dim_customer
    """,

    "SALES COVERAGE": """
        SELECT
            COUNT(DISTINCT product_id) AS products_with_sales,
            COUNT(DISTINCT store_id) AS stores_with_sales,
            SUM(total_transactions) AS transactions,
            SUM(total_quantity) AS quantity,
            SUM(returned_transactions) AS returns,
            ROUND(
                SUM(average_discount * total_transactions)
                / NULLIF(SUM(total_transactions), 0),
                4
            ) AS weighted_average_discount
        FROM sales_summary
    """,

    "PRODUCT JOIN CHECK": """
        SELECT
            COUNT(DISTINCT p.product_id) AS products_in_dimension,
            COUNT(DISTINCT s.product_id) AS products_in_sales,
            COUNT(DISTINCT p.product_id) FILTER (
                WHERE s.product_id IS NOT NULL
            ) AS products_with_matching_sales
        FROM dim_product p
        LEFT JOIN sales_summary s
            ON p.product_id = s.product_id
    """,

    "GENDER DISTRIBUTION": """
        SELECT gender, COUNT(*) AS customers
        FROM dim_customer
        GROUP BY gender
        ORDER BY customers DESC
    """,

    "TOP 5 PRODUCTS": """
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
}

for title, query in queries.items():
    print(f"\n--- {title} ---")
    print(con.execute(query).fetchdf().to_string(index=False))

con.close()
