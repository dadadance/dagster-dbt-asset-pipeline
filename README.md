# Dagster + dbt Asset Pipeline Demo

[![CI](https://github.com/dadadance/dagster-dbt-asset-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/dadadance/dagster-dbt-asset-pipeline/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A production-quality demo showing how **Dagster** and **dbt** work together as a unified asset pipeline. Uses **DuckDB** as the backend — zero infrastructure required.

> **Companion article:** [Dagster vs Airflow: And Why dbt Belongs with Dagster](https://levanalibegashvili.com/blog/dagster-vs-airflow-why-dbt-belongs-with-dagster)

## Architecture

```
seed_data/*.json
       │
       ▼
  ┌─────────────┐    ┌──────────────┐    ┌─────────────┐
  │ raw_events  │───▶│cleaned_events│───▶│ stg_events  │
  │  (Python)   │    │   (Python)   │    │   (dbt)     │
  └─────────────┘    └──────────────┘    └──────┬──────┘
                                                │
  ┌─────────────┐                        ┌──────▼──────┐    ┌──────────────┐
  │raw_customers│───────────────────────▶│ fct_orders  │───▶│event_metrics │
  │  (dbt seed) │    ┌──────────────┐    │   (dbt)     │    │   (Python)   │
  └─────────────┘───▶│dim_customers │    └─────────────┘    └──────────────┘
                     │   (dbt)      │───────────────────────▶┌──────────────┐
                     └──────────────┘                        │ ml_features  │
                                                             │   (Python)   │
                                                             └──────────────┘
```

**Key features:**
- Python assets and dbt models in a **unified lineage graph**
- **Daily partitions** on ingestion assets with backfill support
- **DuckDB** backend — runs on your laptop, no database server needed
- dbt sources point to Dagster-managed tables
- Downstream Python assets depend on dbt mart models

## Quick Start

```bash
# Install dependencies
uv sync

# Start Dagster dev server
uv run dagster dev

# Run tests
uv run pytest -v
```

## Project Structure

```
dagster_project/
├── assets/
│   ├── ingestion.py      # raw_events (partitioned, reads seed JSON)
│   ├── cleaning.py       # cleaned_events (validation, dedup)
│   ├── dbt_assets.py     # @dbt_assets wrapping dbt project
│   └── downstream.py     # event_metrics, ml_features
├── resources/
│   └── database.py       # DuckDB IO manager config
└── definitions.py        # Dagster Definitions wiring

dbt_project/
├── models/
│   ├── staging/          # stg_events, stg_customers
│   └── marts/            # fct_orders, dim_customers
└── seeds/                # raw_customers.csv
```

## License

MIT
