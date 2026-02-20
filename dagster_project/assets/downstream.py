"""Downstream Python assets that depend on dbt mart models."""

import duckdb
import pandas as pd
from dagster import asset


@asset(
    deps=["fct_orders"],
    group_name="analytics",
    description="Aggregate event metrics computed from dbt fct_orders model.",
)
def event_metrics() -> pd.DataFrame:
    """Compute aggregate metrics from the fct_orders mart."""
    con = duckdb.connect("warehouse.duckdb", read_only=True)
    df = con.execute("""
        SELECT
            order_date,
            COUNT(*) AS total_orders,
            SUM(total_amount) AS revenue,
            COUNT(DISTINCT customer_id) AS unique_customers,
            AVG(total_amount) AS avg_order_value
        FROM fct_orders
        GROUP BY order_date
        ORDER BY order_date
    """).fetchdf()
    con.close()
    return df


@asset(
    deps=["dim_customers"],
    group_name="analytics",
    description="ML feature set derived from dbt dim_customers model.",
)
def ml_features() -> pd.DataFrame:
    """Build ML features from the dim_customers mart."""
    con = duckdb.connect("warehouse.duckdb", read_only=True)
    df = con.execute("""
        SELECT
            customer_id,
            name,
            region,
            days_since_signup,
            total_orders,
            total_spent,
            CASE
                WHEN total_orders >= 5 AND total_spent >= 500 THEN 'high_value'
                WHEN total_orders >= 2 THEN 'active'
                ELSE 'new'
            END AS customer_segment
        FROM dim_customers
    """).fetchdf()
    con.close()
    return df
