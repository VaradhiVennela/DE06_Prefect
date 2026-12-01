
    

    create  table
      "customer_analytics"."main"."dim_store__dbt_tmp"
  
    
    as (
      SELECT DISTINCT
    store_id
FROM read_csv_auto(
    'D:/customer_orders_quality/output/cleaned_sales.csv',
    header = true
)
WHERE store_id IS NOT NULL
    );
    
  