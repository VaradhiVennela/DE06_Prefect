
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select total_transactions
from "customer_analytics"."main"."sales_summary"
where total_transactions is null



  
  
      
    ) dbt_internal_test