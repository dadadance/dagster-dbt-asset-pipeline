with source as (
    select * from {{ ref('raw_customers') }}
),

staged as (
    select
        customer_id,
        name,
        email,
        region,
        cast(signup_date as date) as signup_date
    from source
)

select * from staged
