
    

    create  table
      "customer_analytics"."main"."dim_product__dbt_tmp"
  
    
    as (
      SELECT DISTINCT
    product_id
FROM read_csv_auto(
    'D:/customer_orders_quality/output/cleaned_sales.csv',
    header = true
)
WHERE product_id IS NOT NULL
    );
    
  