"""Summarize educational backtest results by month."""

from __future__ import annotations

import pandas as pd

from src.config import BACKTEST_RESULTS_FILE, MONTHLY_SUMMARY_FILE
from src.utils.io_helpers import load_csv, save_csv
from src.utils.logging_setup import setup_logger
from src.utils.validators import validate_required_columns


logger = setup_logger(__name__)

REQUIRED_COLUMNS = ["date_unix", "profit", "gross_return", "stake"]


def summarize_results_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate backtest results by calendar month."""
    validate_required_columns(df, REQUIRED_COLUMNS)

    summary_source = df.copy()
    summary_source["date_unix"] = pd.to_numeric(summary_source["date_unix"], errors="raise")
    summary_source["profit"] = pd.to_numeric(summary_source["profit"], errors="raise")
    summary_source["gross_return"] = pd.to_numeric(summary_source["gross_return"], errors="raise")
    summary_source["stake"] = pd.to_numeric(summary_source["stake"], errors="raise")

    summary_source["month"] = pd.to_datetime(summary_source["date_unix"], unit="s").dt.to_period(
        "M"
    ).astype(str)
    summary_source["is_win"] = summary_source["gross_return"] > 0

    summary = (
        summary_source.groupby("month", as_index=False)
        .agg(
            total_bets=("month", "size"),
            wins=("is_win", "sum"),
            total_profit=("profit", "sum"),
        )
        .sort_values("month")
    )

    summary["losses"] = summary["total_bets"] - summary["wins"]
    summary["hit_rate"] = summary["wins"] / summary["total_bets"]

    return summary[["month", "total_bets", "wins", "losses", "hit_rate", "total_profit"]]


def summarize_results() -> pd.DataFrame:
    """Load backtest results, aggregate monthly metrics, and save the summary."""
    logger.info("Loading backtest results from %s", BACKTEST_RESULTS_FILE)
    dataframe = load_csv(BACKTEST_RESULTS_FILE)
    summary = summarize_results_dataframe(dataframe)
    save_csv(summary, MONTHLY_SUMMARY_FILE)
    logger.info("Saved %s monthly summary rows to %s", len(summary), MONTHLY_SUMMARY_FILE)
    return summary


if __name__ == "__main__":
    summarize_results()
