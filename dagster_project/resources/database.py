"""DuckDB resource configuration for Dagster."""

from dagster_duckdb_pandas import DuckDBPandasIOManager

duckdb_resource = DuckDBPandasIOManager(database="warehouse.duckdb")
