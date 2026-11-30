
    

    create  table
      "customer_analytics"."main"."sales_summary__dbt_tmp"
  
    
    as (
      SELECT
    store_id,
    product_id,
    COUNT(*) AS total_transactions,
    SUM(quantity) AS total_quantity,
    ROUND(AVG(discount), 4) AS average_discount,
    SUM(returned) AS returned_transactions

FROM read_csv_auto(
    'D:/customer_orders_quality/output/cleaned_sales.csv',
    header = true
)

GROUP BY
    store_id,
    product_id
    );
    
  