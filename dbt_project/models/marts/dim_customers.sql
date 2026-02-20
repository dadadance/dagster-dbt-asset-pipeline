with customers as (
    select * from {{ ref('stg_customers') }}
),

orders as (
    select * from {{ ref('fct_orders') }}
),

customer_metrics as (
    select
        customer_id,
        count(*) as total_orders,
        sum(total_amount) as total_spent,
        avg(total_amount) as avg_order_value,
        min(order_date) as first_order_date,
        max(order_date) as last_order_date
    from orders
    group by customer_id
),

final as (
    select
        c.customer_id,
        c.name,
        c.email,
        c.region,
        c.signup_date,
        current_date - c.signup_date as days_since_signup,
        coalesce(m.total_orders, 0) as total_orders,
        coalesce(m.total_spent, 0) as total_spent,
        coalesce(m.avg_order_value, 0) as avg_order_value,
        m.first_order_date,
        m.last_order_date
    from customers c
    left join customer_metrics m
        on c.customer_id = m.customer_id
)

select * from final
