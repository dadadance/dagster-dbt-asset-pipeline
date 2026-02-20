with events as (
    select * from {{ ref('stg_events') }}
    where event_type = 'purchase'
),

customers as (
    select * from {{ ref('stg_customers') }}
),

orders as (
    select
        e.event_id,
        e.customer_id,
        c.name as customer_name,
        c.region,
        e.amount as total_amount,
        e.event_timestamp as order_timestamp,
        cast(e.event_timestamp as date) as order_date,
        e.session_id
    from events e
    left join customers c
        on e.customer_id = c.customer_id
)

select * from orders
