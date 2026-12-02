# Day 16 – Streamlit Analytics Dashboard Documentation

## 1. Project Overview

This project builds a multi-page analytics dashboard using Streamlit and DuckDB.

**Module:** DE08 – Data Engineering  
**Week:** 4  
**Day:** 16  
**Objective:** Structure a data story using an audience, main message, and supporting visuals.

## 2. Technologies Used

- Python
- Streamlit
- DuckDB
- Pandas
- SQL
- Git

## 3. Database Information

**Database:** `D:\customer_analytics.duckdb`

| Table | Description |
|---|---|
| dim_customer | Customer demographic information |
| dim_product | Product identifiers |
| dim_store | Store identifiers |
| sales_summary | Aggregated sales and return metrics |

## 4. Dashboard Pages

### Overview – app.py

Displays the main business metrics:
- Total transactions
- Total quantity sold
- Total customers
- Returned transactions
- Weighted average discount
- Return rate

It also includes sales performance by store and the top 10 products by quantity.

### Product Analytics – pages/1_Product_Analytics.py

Provides:
- Product and store filters
- Product-level transaction and quantity metrics
- Return and discount analysis
- Top 10 products chart
- Filtered data table
- CSV download

### Customer Analytics – pages/2_Customer_Analysis.py

Provides:
- City, gender, and age filters
- Total customer count
- Average customer age
- Unique city count
- Gender category count
- Customer demographic charts
- Filtered customer table
- CSV download

Customer email addresses are masked in the database.

## 5. Metric Definitions

| Metric | Definition |
|---|---|
| Total Transactions | Sum of total_transactions |
| Total Quantity | Sum of total_quantity |
| Returned Transactions | Sum of returned_transactions |
| Weighted Average Discount | Sum of average_discount multiplied by total_transactions, divided by total transactions |
| Return Rate | Returned transactions divided by total transactions, multiplied by 100 |
| Average Customer Age | Average of customer age |

**Note:** Weighted average discount is calculated from the aggregated sales summary table. It uses transaction counts as weights and therefore reflects the stored group-level average discount values.

## 6. SQL Reconciliation Results

The dashboard metrics were independently checked using `reconcile_dashboard.py`.

| Metric | Reconciled Result |
|---|---:|
| Total Transactions | 44,187 |
| Total Quantity | 110,734 |
| Returned Transactions | 4,390 |
| Weighted Average Discount | 5.84% |
| Return Rate | 9.94% |
| Total Customers | 24,212 |
| Average Customer Age | 42.47 |
| Unique Cities | 5 |
| Gender Categories | 3 |
| Product IDs | 29,119 |
| Stores | 6 |
| Sales Summary Rows | 40,400 |

### Product Join Validation

All 40,400 sales summary rows matched the product dimension during the join validation.

The product with the highest quantity in the reconciliation output was `P999999`, with 450 units across 179 transactions.

## 7. Data Privacy and Access

- Dashboard database connections use read-only access.
- Customer email addresses are masked.
- The dashboard does not display raw customer email addresses.
- Customer analytics are based on demographic information available in `dim_customer`.

## 8. Data Limitations

- Product and store dimensions currently contain identifiers only.
- Product names, categories, and store names are not available.
- The sales summary table does not contain customer identifiers, so customer-level sales analysis is not supported.
- Revenue and profit metrics cannot be calculated because those fields are unavailable.

## 9. How to Run the Dashboard

From the project root directory:

```powershell
uv run streamlit run app.py
