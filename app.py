
import duckdb
import pandas as pd
import streamlit as st
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

DB_PATH = Path(r"D:\customer_analytics.duckdb")


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

@st.cache_data(ttl=300)
def run_query(query):
    """Execute a read-only DuckDB query and return a DataFrame."""

    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    con = duckdb.connect(str(DB_PATH), read_only=True)

    try:
        return con.execute(query).fetchdf()
    finally:
        con.close()


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("Sales Analytics Dashboard")

st.markdown(
    """
    Welcome to the analytics dashboard.

    Explore sales performance, product metrics, and customer demographics
    using data stored in DuckDB.
    """
)

st.divider()


# --------------------------------------------------
# DATABASE VALIDATION
# --------------------------------------------------

try:
    summary = run_query("""
        SELECT
            SUM(total_transactions) AS total_transactions,
            SUM(total_quantity) AS total_quantity,
            SUM(returned_transactions) AS returned_transactions,

            SUM(average_discount * total_transactions)
                / NULLIF(SUM(total_transactions), 0)
                AS weighted_average_discount

        FROM sales_summary
    """)

    customer_count = run_query("""
        SELECT COUNT(*) AS total_customers
        FROM dim_customer
    """)

    store_data = run_query("""
        SELECT
            store_id,
            SUM(total_transactions) AS transactions,
            SUM(total_quantity) AS quantity
        FROM sales_summary
        GROUP BY store_id
        ORDER BY quantity DESC
    """)

    top_products = run_query("""
        SELECT
            product_id,
            SUM(total_quantity) AS total_quantity
        FROM sales_summary
        GROUP BY product_id
        ORDER BY total_quantity DESC
        LIMIT 10
    """)

except Exception as error:
    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# --------------------------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------------------------

total_transactions = int(
    summary.loc[0, "total_transactions"] or 0
)

total_quantity = int(
    summary.loc[0, "total_quantity"] or 0
)

total_returns = int(
    summary.loc[0, "returned_transactions"] or 0
)

average_discount = (
    summary.loc[0, "weighted_average_discount"] or 0
)

total_customers = int(
    customer_count.loc[0, "total_customers"]
)

return_rate = (
    total_returns / total_transactions * 100
    if total_transactions else 0
)

st.subheader("Business Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Transactions",
    f"{total_transactions:,}"
)

col2.metric(
    "Total Quantity Sold",
    f"{total_quantity:,}"
)

col3.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Returned Transactions",
    f"{total_returns:,}"
)

col5.metric(
    "Weighted Average Discount",
    f"{average_discount * 100:.2f}%"
)

col6.metric(
    "Return Rate",
    f"{return_rate:.2f}%"
)

st.divider()


# --------------------------------------------------
# SALES BY STORE
# --------------------------------------------------

st.subheader("Sales Performance by Store")

st.bar_chart(
    store_data.set_index("store_id")[["quantity"]]
)

st.dataframe(
    store_data,
    use_container_width=True,
    hide_index=True
)

st.divider()


# --------------------------------------------------
# TOP PRODUCTS
# --------------------------------------------------

st.subheader("Top 10 Products by Quantity Sold")

st.bar_chart(
    top_products.set_index("product_id")
)

st.dataframe(
    top_products,
    use_container_width=True,
    hide_index=True
)

st.divider()


# --------------------------------------------------
# INFORMATION
# --------------------------------------------------

st.subheader("Dashboard Information")

st.write(f"**Database:** `{DB_PATH}`")
st.write("**Data source:** DuckDB analytics mart")
st.write("**Sales table:** `sales_summary`")
st.write("**Customer table:** `dim_customer`")

st.info(
    "Use the pages in the sidebar to explore detailed "
    "product analytics and customer demographics."
)

with st.expander("Metric calculation details"):
    st.markdown(
        """
        - **Total Transactions:** Sum of transaction counts.
        - **Total Quantity:** Sum of quantities sold.
        - **Total Customers:** Number of records in dim_customer.
        - **Returned Transactions:** Sum of returned transaction counts.
        - **Weighted Average Discount:** Average discount weighted by
          transaction counts.
        - **Return Rate:** Returned transactions divided by total
          transactions.
        """
    )
