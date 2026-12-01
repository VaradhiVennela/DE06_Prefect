
    

    create  table
      "customer_analytics"."main"."dim_customer__dbt_tmp"
  
    
    as (
      SELECT
    customer_id,
    age,
    gender,
    city,

    CASE
        WHEN email IS NULL OR TRIM(email) = ''
            THEN NULL
        WHEN STRPOS(email, '@') > 1
            THEN CONCAT('***@', SPLIT_PART(email, '@', 2))
        ELSE '***'
    END AS email_masked

FROM read_csv_auto(
    'D:/customer_orders_quality/output/cleaned_customers.csv',
    header = true
)
s
    );
    
  