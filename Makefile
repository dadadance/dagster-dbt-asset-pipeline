.PHONY: setup dev test dbt-parse clean

setup:
	uv sync

dev:
	uv run dagster dev

test:
	uv run pytest -v

dbt-parse:
	cd dbt_project && uv run dbt parse

clean:
	rm -f warehouse.duckdb
	rm -rf dbt_project/target dbt_project/dbt_packages dbt_project/logs
