"""Tests for the signal generation step."""

import pandas as pd

from src.generate_signals import generate_signals_dataframe


def test_generate_signals_applies_signal_and_consensus_rules() -> None:
    """Consensus should require at least two positive input signals."""
    features = pd.DataFrame(
        [
            {
                "market_odds_over25": 2.2,
                "implied_odds_from_xg": 2.0,
                "implied_odds_from_avg": 2.4,
                "implied_odds_from_provider": 2.1,
            },
            {
                "market_odds_over25": 1.8,
                "implied_odds_from_xg": 1.7,
                "implied_odds_from_avg": 1.6,
                "implied_odds_from_provider": 2.2,
            },
        ]
    )

    signals = generate_signals_dataframe(features)

    assert bool(signals.loc[0, "signal_xg"]) is True
    assert bool(signals.loc[0, "signal_avg"]) is False
    assert bool(signals.loc[0, "signal_provider"]) is True
    assert signals.loc[0, "consensus_score"] == 2
    assert bool(signals.loc[0, "consensus_signal"]) is True

    assert signals.loc[1, "consensus_score"] == 2
    assert bool(signals.loc[1, "consensus_signal"]) is True
