"""Build probability and implied-odds features from raw match data."""

from __future__ import annotations

import pandas as pd

from src.config import FEATURES_FILE, RAW_MATCHES_FILE
from src.utils.io_helpers import load_csv, save_csv
from src.utils.logging_setup import setup_logger
from src.utils.probability import poisson_over_probability, probability_to_implied_odds
from src.utils.validators import validate_required_columns


logger = setup_logger(__name__)

REQUIRED_COLUMNS = [
    "match_id",
    "market_odds_over25",
    "total_xg_prematch",
    "avg_goals_prematch",
    "provider_over25_probability",
]


def build_features_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Create model probabilities and implied odds from the raw match dataset."""
    validate_required_columns(df, REQUIRED_COLUMNS)

    features = df.copy()

    # Convert input columns to numeric before applying the probability functions.
    for column in REQUIRED_COLUMNS[1:]:
        features[column] = pd.to_numeric(features[column], errors="raise")

    features["over_probability_from_xg"] = features["total_xg_prematch"].apply(
        lambda value: poisson_over_probability(threshold=2, expected_goals=float(value))
    )
    features["over_probability_from_avg"] = features["avg_goals_prematch"].apply(
        lambda value: poisson_over_probability(threshold=2, expected_goals=float(value))
    )

    features["implied_odds_from_xg"] = features["over_probability_from_xg"].apply(
        probability_to_implied_odds
    )
    features["implied_odds_from_avg"] = features["over_probability_from_avg"].apply(
        probability_to_implied_odds
    )
    features["implied_odds_from_provider"] = features["provider_over25_probability"].apply(
        probability_to_implied_odds
    )

    return features


def build_features() -> pd.DataFrame:
    """Load raw matches, compute features, and save the processed dataset."""
    logger.info("Loading raw match data from %s", RAW_MATCHES_FILE)
    dataframe = load_csv(RAW_MATCHES_FILE)
    features = build_features_dataframe(dataframe)
    save_csv(features, FEATURES_FILE)
    logger.info("Saved %s feature rows to %s", len(features), FEATURES_FILE)
    return features


if __name__ == "__main__":
    build_features()
