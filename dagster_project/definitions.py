"""Dagster Definitions: wires all assets, resources, and dbt together."""

from pathlib import Path

from dagster import Definitions
from dagster_dbt import DbtCliResource

from dagster_project.assets import (
    cleaned_events,
    dbt_project_assets,
    event_metrics,
    ml_features,
    raw_events,
)
from dagster_project.resources.database import duckdb_resource

DBT_PROJECT_DIR = Path(__file__).resolve().parent.parent / "dbt_project"

defs = Definitions(
    assets=[
        raw_events,
        cleaned_events,
        dbt_project_assets,
        event_metrics,
        ml_features,
    ],
    resources={
        "io_manager": duckdb_resource,
        "dbt": DbtCliResource(project_dir=str(DBT_PROJECT_DIR)),
    },
)
