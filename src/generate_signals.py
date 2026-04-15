"""Generate educational betting-style signals from engineered features."""

from __future__ import annotations

import pandas as pd

from src.config import FEATURES_FILE, SIGNALS_FILE
from src.utils.io_helpers import load_csv, save_csv
from src.utils.logging_setup import setup_logger
from src.utils.validators import validate_required_columns


logger = setup_logger(__name__)

REQUIRED_COLUMNS = [
    "market_odds_over25",
    "implied_odds_from_xg",
    "implied_odds_from_avg",
    "implied_odds_from_provider",
]


def generate_signals_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Create simple comparison-based signals and a consensus label."""
    validate_required_columns(df, REQUIRED_COLUMNS)

    signals = df.copy()

    for column in REQUIRED_COLUMNS:
        signals[column] = pd.to_numeric(signals[column], errors="raise")

    signals["signal_xg"] = signals["market_odds_over25"] > signals["implied_odds_from_xg"]
    signals["signal_avg"] = signals["market_odds_over25"] > signals["implied_odds_from_avg"]
    signals["signal_provider"] = (
        signals["market_odds_over25"] > signals["implied_odds_from_provider"]
    )

    signal_columns = ["signal_xg", "signal_avg", "signal_provider"]
    signals["consensus_score"] = signals[signal_columns].sum(axis=1)
    signals["consensus_signal"] = signals["consensus_score"] >= 2

    return signals


def generate_signals() -> pd.DataFrame:
    """Load feature data, compute signals, and save the processed result."""
    logger.info("Loading feature data from %s", FEATURES_FILE)
    dataframe = load_csv(FEATURES_FILE)
    signals = generate_signals_dataframe(dataframe)
    save_csv(signals, SIGNALS_FILE)
    logger.info("Saved %s signal rows to %s", len(signals), SIGNALS_FILE)
    return signals


if __name__ == "__main__":
    generate_signals()
