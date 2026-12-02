\# Sales Summary – Data Dictionary



\## 1. Overview



\- \*\*Mart Name:\*\* sales\_summary

\- \*\*Module:\*\* DE06 – Data Engineering

\- \*\*Purpose:\*\* Provides aggregated sales information grouped by store and product.

\- \*\*Owner:\*\* Sales Analytics Team

\- \*\*Source:\*\* cleaned\_sales.csv



\## 2. Column Definitions



| Column | Data Type | Description | Example | Owner |

|---|---|---|---|---|

| store\_id | VARCHAR | Identifier of the store associated with sales transactions. | STORE\_101 | Sales Analytics Team |

| product\_id | VARCHAR | Identifier of the product associated with sales transactions. | PROD\_201 | Sales Analytics Team |

| total\_transactions | BIGINT | Total number of transactions for each store and product combination. | 150 | Sales Analytics Team |

| total\_quantity | HUGEINT | Total quantity of products sold for each store and product combination. | 450 | Sales Analytics Team |

| average\_discount | DOUBLE | Average discount applied to transactions, rounded to four decimal places. | 0.1250 | Sales Analytics Team |

| returned\_transactions | HUGEINT | Total number of returned transactions for each store and product combination. | 12 | Sales Analytics Team |



\## 3. Allowed Values and Validation Rules



| Column | Allowed Values / Rules |

|---|---|

| store\_id | Must reference an existing store identifier. |

| product\_id | Must reference an existing product identifier. |

| total\_transactions | Must be a positive whole number. |

| total\_quantity | Must be non-negative. |

| average\_discount | Must follow the discount range defined in the source data. |

| returned\_transactions | Must be non-negative and cannot exceed total\_transactions. |



\## 4. Why This Data Dictionary Is Important



\- Helps developers understand the meaning of each column.

\- Maintains consistent definitions across teams.

\- Identifies data ownership and responsibility.

\- Helps detect invalid or unexpected data.

\- Improves communication between data engineers and analysts.

\- Makes the data warehouse easier to maintain.



\## 5. Source SQL Operations



| SQL Operation | Purpose |

|---|---|

| COUNT(\*) | Counts transactions. |

| SUM(quantity) | Calculates total quantity sold. |

| AVG(discount) | Calculates average discount. |

| ROUND(AVG(discount), 4) | Rounds the average discount to four decimal places. |

| SUM(returned) | Calculates returned transaction totals. |

| GROUP BY | Aggregates results by store and product. |



\*\*Note:\*\* Example values are illustrative and not actual database records. Data types are verified against the generated dbt catalog.

