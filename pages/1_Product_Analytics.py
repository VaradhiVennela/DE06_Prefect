
import duckdb
import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Product Analytics",
    page_icon="📦",
    layout="wide"
)

DB_PATH = Path(r"D:\customer_analytics.duckdb")


@st.cache_data(ttl=300)
def load_product_data():
    con = duckdb.connect(str(DB_PATH), read_only=True)

    try:
        query = """
            SELECT
                s.product_id,
                s.store_id,
                s.total_transactions,
                s.total_quantity,
                s.average_discount,
                s.returned_transactions
            FROM sales_summary s
            INNER JOIN dim_product p
                ON s.product_id = p.product_id
        """

        return con.execute(query).fetchdf()

    finally:
        con.close()


st.title("Product Analytics")
st.write("Explore product performance across different stores.")
st.divider()

try:
    df = load_product_data()
except Exception as error:
    st.error(f"Unable to load product data: {error}")
    st.stop()

# --------------------------------------------------
# FILTERS
# --------------------------------------------------

st.subheader("Filters")

col1, col2 = st.columns(2)

with col1:
    products = sorted(df["product_id"].dropna().unique().tolist())

    selected_products = st.multiselect(
        "Select Product IDs",
        options=products,
        default=[]
    )

with col2:
    stores = sorted(df["store_id"].dropna().unique().tolist())

    selected_stores = st.multiselect(
        "Select Store IDs",
        options=stores,
        default=[]
    )

filtered_df = df.copy()

if selected_products:
    filtered_df = filtered_df[
        filtered_df["product_id"].isin(selected_products)
    ]

if selected_stores:
    filtered_df = filtered_df[
        filtered_df["store_id"].isin(selected_stores)
    ]

st.divider()

# --------------------------------------------------
# PRODUCT KPIs
# --------------------------------------------------

st.subheader("Product Performance")

transactions = int(filtered_df["total_transactions"].sum())
quantity = int(filtered_df["total_quantity"].sum())
returns = int(filtered_df["returned_transactions"].sum())

weighted_discount = (
    (
        filtered_df["average_discount"]
        * filtered_df["total_transactions"]
    ).sum() / transactions
    if transactions > 0 else 0
)

return_rate = returns / transactions * 100 if transactions else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Transactions", f"{transactions:,}")
col2.metric("Quantity Sold", f"{quantity:,}")
col3.metric("Returned Transactions", f"{returns:,}")
col4.metric("Weighted Discount", f"{weighted_discount * 100:.2f}%")

st.metric("Return Rate", f"{return_rate:.2f}%")

st.caption(f"Showing {len(filtered_df):,} sales summary records.")

st.divider()

# --------------------------------------------------
# PRODUCT SUMMARY
# --------------------------------------------------

st.subheader("Top 10 Products by Quantity")

product_summary = (
    filtered_df.groupby("product_id", as_index=False)
    .agg(
        total_transactions=("total_transactions", "sum"),
        total_quantity=("total_quantity", "sum"),
        returned_transactions=("returned_transactions", "sum")
    )
    .sort_values("total_quantity", ascending=False)
    .head(10)
)

if not product_summary.empty:
    st.bar_chart(
        product_summary.set_index("product_id")["total_quantity"]
    )
else:
    st.info("No product data available for the selected filters.")

st.divider()

# --------------------------------------------------
# DOWNLOADABLE DATA
# --------------------------------------------------

st.subheader("Filtered Product Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Product Data (CSV)",
    data=csv_data,
    file_name="filtered_product_analytics.csv",
    mime="text/csv"
)
