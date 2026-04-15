"""Run a flat-stake educational backtest on consensus signals."""

from __future__ import annotations

import pandas as pd

from src.config import BACKTEST_RESULTS_FILE, SIGNALS_FILE
from src.utils.io_helpers import load_csv, save_csv
from src.utils.logging_setup import setup_logger
from src.utils.validators import validate_required_columns


logger = setup_logger(__name__)

REQUIRED_COLUMNS = ["consensus_signal", "actual_goals", "market_odds_over25"]


def backtest_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Apply a flat-stake backtest to rows with a consensus signal."""
    validate_required_columns(df, REQUIRED_COLUMNS)

    results = df.copy()
    results["actual_goals"] = pd.to_numeric(results["actual_goals"], errors="raise")
    results["market_odds_over25"] = pd.to_numeric(results["market_odds_over25"], errors="raise")
    results["consensus_signal"] = results["consensus_signal"].astype(bool)

    bets = results.loc[results["consensus_signal"]].copy()
    bets["stake"] = 1.0

    won_mask = bets["actual_goals"] > 2.5
    bets["gross_return"] = 0.0
    bets.loc[won_mask, "gross_return"] = bets.loc[won_mask, "market_odds_over25"]
    bets["profit"] = bets["gross_return"] - bets["stake"]
    bets["cumulative_profit"] = bets["profit"].cumsum()

    return bets


def run_backtest() -> pd.DataFrame:
    """Load signals, run the backtest, and save the results."""
    logger.info("Loading signal data from %s", SIGNALS_FILE)
    dataframe = load_csv(SIGNALS_FILE)
    results = backtest_dataframe(dataframe)
    save_csv(results, BACKTEST_RESULTS_FILE)
    logger.info("Saved %s backtest rows to %s", len(results), BACKTEST_RESULTS_FILE)
    return results


if __name__ == "__main__":
    run_backtest()
