
import duckdb
import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Customer Analytics",
    page_icon="👥",
    layout="wide"
)

DB_PATH = Path(r"D:\customer_analytics.duckdb")


@st.cache_data(ttl=300)
def load_customer_data():
    con = duckdb.connect(str(DB_PATH), read_only=True)

    try:
        query = """
            SELECT
                customer_id,
                age,
                gender,
                city,
                email_masked
            FROM dim_customer
        """

        return con.execute(query).fetchdf()

    finally:
        con.close()


st.title("Customer Analytics")
st.write("Explore customer demographics and distribution.")
st.divider()

try:
    df = load_customer_data()
except Exception as error:
    st.error(f"Unable to load customer data: {error}")
    st.stop()

# --------------------------------------------------
# FILTERS
# --------------------------------------------------

st.subheader("Customer Filters")

col1, col2, col3 = st.columns(3)

with col1:
    cities = sorted(df["city"].dropna().unique().tolist())

    selected_cities = st.multiselect(
        "Select Cities",
        options=cities,
        default=[]
    )

with col2:
    genders = sorted(df["gender"].dropna().unique().tolist())

    selected_genders = st.multiselect(
        "Select Gender",
        options=genders,
        default=[]
    )

with col3:
    min_age = int(df["age"].min())
    max_age = int(df["age"].max())

    selected_age = st.slider(
        "Select Age Range",
        min_value=min_age,
        max_value=max_age,
        value=(min_age, max_age)
    )

filtered_df = df.copy()

if selected_cities:
    filtered_df = filtered_df[
        filtered_df["city"].isin(selected_cities)
    ]

if selected_genders:
    filtered_df = filtered_df[
        filtered_df["gender"].isin(selected_genders)
    ]

filtered_df = filtered_df[
    filtered_df["age"].between(
        selected_age[0],
        selected_age[1]
    )
]

st.divider()

# --------------------------------------------------
# CUSTOMER KPIs
# --------------------------------------------------

st.subheader("Customer Overview")

total_customers = len(filtered_df)

average_age = (
    filtered_df["age"].mean()
    if total_customers > 0 else 0
)

unique_cities = filtered_df["city"].nunique()

unique_genders = filtered_df["gender"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col2.metric(
    "Average Age",
    f"{average_age:.1f}"
)

col3.metric(
    "Cities",
    f"{unique_cities:,}"
)

col4.metric(
    "Gender Categories",
    f"{unique_genders:,}"
)

st.divider()

# --------------------------------------------------
# GENDER DISTRIBUTION
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("Customers by Gender")

    gender_summary = (
        filtered_df.groupby("gender")
        .size()
        .reset_index(name="customers")
    )

    if not gender_summary.empty:
        st.bar_chart(
            gender_summary.set_index("gender")
        )
    else:
        st.info("No gender data for the selected filters.")

with col2:
    st.subheader("Customers by City")

    city_summary = (
        filtered_df.groupby("city")
        .size()
        .reset_index(name="customers")
        .sort_values("customers", ascending=False)
    )

    if not city_summary.empty:
        st.bar_chart(
            city_summary.set_index("city")
        )
    else:
        st.info("No city data for the selected filters.")

st.divider()

# --------------------------------------------------
# AGE DISTRIBUTION
# --------------------------------------------------

st.subheader("Customer Age Distribution")

if not filtered_df.empty:
    age_summary = (
        filtered_df.groupby("age")
        .size()
        .reset_index(name="customers")
        .sort_values("age")
    )

    st.line_chart(
        age_summary.set_index("age")
    )
else:
    st.info("No customer data for the selected filters.")

st.divider()

# --------------------------------------------------
# CUSTOMER TABLE AND DOWNLOAD
# --------------------------------------------------

st.subheader("Customer Details")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Customer Data (CSV)",
    data=csv_data,
    file_name="filtered_customer_analytics.csv",
    mime="text/csv"
)

st.caption(
    "Email addresses are masked in the source data to protect customer privacy."
)
