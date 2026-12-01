\# Day 15 – Data Impact Analysis



\## 1. Objective

Understand how changes in a data warehouse model affect upstream data, downstream models, data quality and reporting consumers.



\## 2. Change Scenario

Consider renaming or modifying the masking logic of the `email\_masked` column in the `dim\_customer` model.



Current columns:

\- customer\_id

\- age

\- gender

\- city

\- email\_masked



The model reads customer data from `cleaned\_customers.csv` and masks email addresses before storing them in the mart.



\## 3. Impact Analysis



| Component | Potential impact |

|---|---|

| Source data | Required customer fields must remain available. |

| dim\_customer | SQL transformation and masking logic may need changes. |

| Data quality | Customer counts and email masking must be revalidated. |

| dbt documentation | Column descriptions and metadata may need updates. |

| Downstream models | Dependent queries may break if the column is renamed. |

| Reports | Dashboards consuming the column may require updates. |



\## 4. Risks

1\. Renaming the column may break dependent queries.

2\. Incorrect masking may expose sensitive information.

3\. Missing source fields may cause model failures.

4\. Outdated documentation may misrepresent the model.



\## 5. Validation Plan

1\. Run the updated dbt model.

2\. Execute dbt data tests.

3\. Verify customer record counts.

4\. Confirm raw emails are not exposed.

5\. Regenerate dbt documentation.

6\. Inspect the lineage graph.



\## 6. Conclusion

Impact analysis helps identify the consequences of changes before deployment. Changes to `dim\_customer` require checking source data, transformation logic, data quality, documentation and downstream consumers.



The current dbt lineage graph does not show downstream models depending on `dim\_customer`. External reports or applications should be checked separately.

