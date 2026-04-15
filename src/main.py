"""Command-line entry point for the football odds data pipeline."""

from __future__ import annotations

import argparse

from src.backtest import run_backtest
from src.build_features import build_features
from src.collect_matches import collect_matches
from src.generate_signals import generate_signals
from src.summarize_results import summarize_results
from src.utils.logging_setup import setup_logger


logger = setup_logger(__name__)


def run_all() -> None:
    """Execute the full pipeline in order."""
    collect_matches()
    build_features()
    generate_signals()
    run_backtest()
    summarize_results()


def main() -> None:
    """Parse CLI arguments and dispatch pipeline commands."""
    parser = argparse.ArgumentParser(
        description="Educational football odds data pipeline."
    )
    parser.add_argument(
        "command",
        choices=["collect", "features", "signals", "backtest", "summary", "all"],
        help="Pipeline step to execute.",
    )
    args = parser.parse_args()

    command_map = {
        "collect": collect_matches,
        "features": build_features,
        "signals": generate_signals,
        "backtest": run_backtest,
        "summary": summarize_results,
        "all": run_all,
    }

    logger.info("Running command: %s", args.command)
    command_map[args.command]()


if __name__ == "__main__":
    main()
