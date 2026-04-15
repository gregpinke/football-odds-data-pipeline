"""Tests for the feature engineering step."""

import pandas as pd

from src.build_features import build_features_dataframe


def test_build_features_creates_probability_and_implied_odds_columns() -> None:
    """The feature step should add both probability and implied-odds outputs."""
    raw_matches = pd.DataFrame(
        [
            {
                "match_id": 1,
                "market_odds_over25": 2.1,
                "total_xg_prematch": 2.8,
                "avg_goals_prematch": 2.4,
                "provider_over25_probability": 0.52,
            }
        ]
    )

    features = build_features_dataframe(raw_matches)

    expected_columns = {
        "over_probability_from_xg",
        "over_probability_from_avg",
        "implied_odds_from_xg",
        "implied_odds_from_avg",
        "implied_odds_from_provider",
    }

    assert expected_columns.issubset(features.columns)
    assert 0 < features.loc[0, "over_probability_from_xg"] < 1
    assert 0 < features.loc[0, "over_probability_from_avg"] < 1
    assert features.loc[0, "implied_odds_from_xg"] > 1
    assert features.loc[0, "implied_odds_from_avg"] > 1
    assert features.loc[0, "implied_odds_from_provider"] == 1 / 0.52
