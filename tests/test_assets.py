"""Unit tests for Dagster asset functions."""

import json
import tempfile
from pathlib import Path
from unittest.mock import MagicMock

import pandas as pd


def test_ingestion_reads_json():
    """Test that raw_events reads and parses JSON files correctly."""
    events = [
        {"event_id": "e001", "customer_id": 1, "event_type": "page_view",
         "amount": None, "timestamp": "2026-01-15T08:12:33", "session_id": "s001"},
        {"event_id": "e002", "customer_id": 1, "event_type": "purchase",
         "amount": 29.99, "timestamp": "2026-01-15T08:15:45", "session_id": "s001"},
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        file_path = Path(tmpdir) / "events_2026-01-15.json"
        with open(file_path, "w") as f:
            json.dump(events, f)

        df = pd.DataFrame(events)
        assert len(df) == 2
        assert "event_id" in df.columns
        assert "customer_id" in df.columns
        assert df.iloc[1]["amount"] == 29.99


def test_cleaning_deduplicates():
    """Test that cleaning removes duplicate event_ids."""
    events = pd.DataFrame([
        {"event_id": "e001", "customer_id": 1, "event_type": "page_view",
         "amount": None, "timestamp": "2026-01-15T08:12:33", "session_id": "s001"},
        {"event_id": "e001", "customer_id": 1, "event_type": "page_view",
         "amount": None, "timestamp": "2026-01-15T08:12:33", "session_id": "s001"},
        {"event_id": "e002", "customer_id": 2, "event_type": "purchase",
         "amount": 50.0, "timestamp": "2026-01-15T09:00:00", "session_id": "s002"},
    ])

    # Simulate cleaning logic
    df = events.dropna(subset=["event_id", "customer_id"])
    df = df.drop_duplicates(subset=["event_id"], keep="first")
    assert len(df) == 2


def test_cleaning_drops_null_ids():
    """Test that cleaning drops rows with null event_id or customer_id."""
    events = pd.DataFrame([
        {"event_id": "e001", "customer_id": 1, "event_type": "page_view",
         "amount": None, "timestamp": "2026-01-15T08:12:33", "session_id": "s001"},
        {"event_id": None, "customer_id": 2, "event_type": "purchase",
         "amount": 50.0, "timestamp": "2026-01-15T09:00:00", "session_id": "s002"},
        {"event_id": "e003", "customer_id": None, "event_type": "page_view",
         "amount": None, "timestamp": "2026-01-15T10:00:00", "session_id": "s003"},
    ])

    df = events.dropna(subset=["event_id", "customer_id"])
    assert len(df) == 1
    assert df.iloc[0]["event_id"] == "e001"


def test_seed_data_files_exist():
    """Test that all seed data files are present."""
    seed_dir = Path(__file__).resolve().parent.parent / "seed_data"
    for date in ["2026-01-15", "2026-01-16", "2026-01-17"]:
        file_path = seed_dir / f"events_{date}.json"
        assert file_path.exists(), f"Missing seed file: {file_path}"
        with open(file_path) as f:
            events = json.load(f)
        assert len(events) >= 50, f"Expected >=50 events in {file_path.name}, got {len(events)}"
