import duckdb

con = duckdb.connect(
    r"D:\customer_analytics.duckdb",
    read_only=True
)

tables = ["dim_customer", "dim_product", "dim_store", "sales_summary"]

for table in tables:
    print(f"\n--- {table} ---")
    print("Rows:", con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0])
    print(con.execute(f"SELECT * FROM {table} LIMIT 3").fetchdf().to_string(index=False))

print("\n--- SALES TOTALS ---")

query = """
SELECT
    SUM(total_transactions) AS transactions,
    SUM(total_quantity) AS quantity,
    ROUND(AVG(average_discount), 4) AS avg_discount,
    SUM(returned_transactions) AS returns
FROM sales_summary
"""

print(con.execute(query).fetchdf().to_string(index=False))

con.close()
