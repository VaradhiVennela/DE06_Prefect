SELECT *
FROM "customer_analytics"."main"."sales_summary"
WHERE returned_transactions < 0
   OR returned_transactions > total_transactions