"""Ingestion assets: read raw event data from seed JSON files."""

import json
from pathlib import Path

import pandas as pd
from dagster import (
    AssetExecutionContext,
    DailyPartitionsDefinition,
    asset,
)

PARTITIONS_DEF = DailyPartitionsDefinition(start_date="2026-01-15")

SEED_DATA_DIR = Path(__file__).resolve().parent.parent.parent / "seed_data"


@asset(
    partitions_def=PARTITIONS_DEF,
    group_name="ingestion",
    description="Raw event data ingested from seed JSON files, partitioned by day.",
)
def raw_events(context: AssetExecutionContext) -> pd.DataFrame:
    """Read raw events for a given partition date from seed_data/."""
    partition_key = context.partition_key
    file_path = SEED_DATA_DIR / f"events_{partition_key}.json"

    if not file_path.exists():
        context.log.warning(f"No data file for partition {partition_key}: {file_path}")
        return pd.DataFrame(
            columns=[
                "event_id",
                "customer_id",
                "event_type",
                "amount",
                "timestamp",
                "session_id",
            ]
        )

    with open(file_path) as f:
        events = json.load(f)

    df = pd.DataFrame(events)
    context.log.info(f"Ingested {len(df)} events for partition {partition_key}")
    return df
