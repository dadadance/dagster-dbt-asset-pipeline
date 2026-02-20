"""Cleaning assets: validate and deduplicate raw events."""

import pandas as pd
from dagster import AssetExecutionContext, asset

from dagster_project.assets.ingestion import PARTITIONS_DEF


@asset(
    partitions_def=PARTITIONS_DEF,
    deps=["raw_events"],
    group_name="ingestion",
    description="Cleaned and deduplicated event data, ready for dbt staging.",
)
def cleaned_events(context: AssetExecutionContext, raw_events: pd.DataFrame) -> pd.DataFrame:
    """Clean and validate raw events: drop nulls, dedup, validate types."""
    if raw_events.empty:
        context.log.info("No events to clean")
        return raw_events

    initial_count = len(raw_events)

    # Drop rows with null event_id or customer_id
    df = raw_events.dropna(subset=["event_id", "customer_id"])

    # Deduplicate on event_id
    df = df.drop_duplicates(subset=["event_id"], keep="first")

    # Validate amount is non-negative where present
    if "amount" in df.columns:
        df = df[df["amount"].fillna(0) >= 0]

    # Ensure customer_id is integer
    df["customer_id"] = df["customer_id"].astype(int)

    final_count = len(df)
    dropped = initial_count - final_count
    context.log.info(
        f"Cleaned events: {initial_count} -> {final_count} ({dropped} dropped)"
    )
    return df
