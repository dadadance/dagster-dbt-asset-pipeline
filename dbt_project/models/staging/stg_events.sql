with source as (
    select * from {{ source('dagster', 'cleaned_events') }}
),

staged as (
    select
        event_id,
        customer_id,
        event_type,
        coalesce(amount, 0) as amount,
        timestamp as event_timestamp,
        session_id
    from source
)

select * from staged
