
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  SELECT *
FROM "customer_analytics"."main"."sales_summary"
WHERE returned_transactions < 0
   OR returned_transactions > total_transactions
  
  
      
    ) dbt_internal_test