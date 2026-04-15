"""Central project configuration."""

from __future__ import annotations

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ModuleNotFoundError:  # pragma: no cover - fallback for minimal environments
    def load_dotenv() -> bool:
        """Fallback no-op when python-dotenv is not installed yet."""
        return False


load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
RESULTS_DATA_DIR = DATA_DIR / "results"

RAW_MATCHES_FILE = RAW_DATA_DIR / "matches.csv"
FEATURES_FILE = PROCESSED_DATA_DIR / "features.csv"
SIGNALS_FILE = PROCESSED_DATA_DIR / "signals.csv"
BACKTEST_RESULTS_FILE = RESULTS_DATA_DIR / "backtest_results.csv"
MONTHLY_SUMMARY_FILE = RESULTS_DATA_DIR / "monthly_summary.csv"

FOOTBALL_API_KEY = os.getenv("FOOTBALL_API_KEY", "").strip()
FOOTBALL_API_BASE_URL = os.getenv("FOOTBALL_API_BASE_URL", "").strip()
DEFAULT_TIMEZONE = os.getenv("DEFAULT_TIMEZONE", "Europe/Rome").strip() or "Europe/Rome"
