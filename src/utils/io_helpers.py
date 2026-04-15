"""Helpers for filesystem and CSV operations."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def ensure_directory(path: str | Path) -> Path:
    """Create a directory if it does not already exist."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV file with a clear error if the file is missing."""
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    return pd.read_csv(csv_path)


def save_csv(df: pd.DataFrame, path: str | Path) -> Path:
    """Persist a DataFrame to CSV, creating parent directories as needed."""
    csv_path = Path(path)
    ensure_directory(csv_path.parent)
    df.to_csv(csv_path, index=False)
    return csv_path
