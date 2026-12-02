

\# Day 16 – Sales Analytics Dashboard Documentation



\## 1. Project Overview



\*\*Project:\*\* Sales Analytics Dashboard  

\*\*Module:\*\* DE08 – Data Engineering  

\*\*Week:\*\* 4  

\*\*Day:\*\* 16  

\*\*Technology:\*\* Python, Streamlit, DuckDB, Pandas



\### Objective



Build a usable analytics application that presents sales performance,

product information, and customer demographics using data stored in DuckDB.



\## 2. Database Details



\*\*Database:\*\* `D:\\customer\_analytics.duckdb`



The application reads the database in read-only mode.



| Table | Description | Records |

|---|---|---:|

| dim\_customer | Customer demographic information | 24,212 |

| dim\_product | Product identifiers | 29,119 |

| dim\_store | Store identifiers | 6 |

| sales\_summary | Aggregated sales metrics | 40,400 |



\## 3. Application Pages



\### Page 1 – Overview



Displays:

\- Total transactions

\- Total quantity sold

\- Total customers

\- Returned transactions

\- Weighted average discount

\- Return rate

\- Sales performance by store

\- Top 10 products by quantity sold



\### Page 2 – Product Analytics



Displays:

\- Product-level sales information

\- Product ID filter

\- Store ID filter

\- Transaction count

\- Quantity sold

\- Returned transactions

\- Weighted average discount

\- Return rate

\- Top 10 products by quantity

\- Downloadable filtered CSV data



\### Page 3 – Customer Analytics



Displays:

\- Total customers

\- Average customer age

\- Number of cities

\- Number of gender categories

\- City filter

\- Gender filter

\- Age-range filter

\- Customer distribution by gender

\- Customer distribution by city

\- Customer age distribution

\- Downloadable filtered CSV data



\## 4. Metric Definitions



| Metric | Calculation |

|---|---|

| Total Transactions | SUM(total\_transactions) |

| Total Quantity | SUM(total\_quantity) |

| Returned Transactions | SUM(returned\_transactions) |

| Weighted Average Discount | SUM(average\_discount × total\_transactions) / SUM(total\_transactions) |

| Return Rate | Returned Transactions / Total Transactions × 100 |

| Total Customers | COUNT(\*) from dim\_customer |

| Average Age | AVG(age) from dim\_customer |



\*\*Note:\*\* The weighted discount uses the stored group-level average discounts, which are rounded to four decimal places in the sales mart.



\## 5. SQL Reconciliation Results



The following values were obtained by executing independent SQL queries against DuckDB.



| Metric | Verified Result |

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

| Products with Sales | 29,119 |

| Stores with Sales | 6 |

| Sales Summary Rows | 40,400 |



\### Product Join Validation



All 40,400 sales summary rows matched the product dimension using product\_id.



\## 6. Technology and Implementation



\- \*\*Python:\*\* Application programming and database queries.

\- \*\*Streamlit:\*\* Interactive dashboard interface.

\- \*\*DuckDB:\*\* Analytical database.

\- \*\*Pandas:\*\* Data processing and tabular display.

\- \*\*CSV:\*\* Download format for filtered results.

\- \*\*uv:\*\* Python dependency and environment management.



\## 7. Data Privacy



\- The application connects to DuckDB in read-only mode.

\- Customer email addresses are masked in the source table.

\- No raw customer email addresses are displayed.

\- Filtered customer data retains masked email values.



\## 8. Known Limitations



\- Product dimension currently contains only product IDs.

\- Store dimension currently contains only store IDs.

\- Product names, categories, and store names are unavailable.

\- Sales summary does not contain customer IDs, so customer-level sales analysis is not possible.

\- Revenue and profit metrics cannot be calculated because the required fields are unavailable.



\## 9. How to Run the Application



From the project root directory:



```powershell

uv run streamlit run app.py

```



The application normally opens at:



`http://localhost:8501`



\## 10. Reconciliation Script



Run the independent SQL verification script:



```powershell

uv run python reconcile\_dashboard.py

```



The script verifies overview KPIs, customer metrics, product coverage,

dimension joins, and top products.



\## 11. Deliverables



\- Streamlit application with three pages.

\- Interactive filters.

\- Downloadable CSV tables.

\- DuckDB SQL reconciliation script.

\- SQL verification results.

\- Dashboard documentation.



