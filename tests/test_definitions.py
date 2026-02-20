"""Smoke tests for Dagster Definitions loading."""


def test_definitions_module_imports():
    """Verify the dagster_project package imports without error."""
    import dagster_project  # noqa: F401


def test_seed_csv_has_correct_columns():
    """Verify the raw_customers seed CSV has expected columns."""
    import csv
    from pathlib import Path

    csv_path = Path(__file__).resolve().parent.parent / "dbt_project" / "seeds" / "raw_customers.csv"
    assert csv_path.exists(), "raw_customers.csv missing"

    with open(csv_path) as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    assert len(rows) == 20, f"Expected 20 customers, got {len(rows)}"
    expected_cols = {"customer_id", "name", "email", "region", "signup_date"}
    assert expected_cols <= set(rows[0].keys())
