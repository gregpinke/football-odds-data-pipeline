"""Tests for probability utility functions."""

import math

import pytest

from src.utils.probability import poisson_over_probability, probability_to_implied_odds


def test_poisson_over_probability_returns_reasonable_value() -> None:
    """The Poisson helper should return the probability of 3 or more goals."""
    probability = poisson_over_probability(threshold=2, expected_goals=2.5)
    assert math.isclose(probability, 0.4561868841166706, rel_tol=1e-9)


def test_poisson_over_probability_rejects_negative_expected_goals() -> None:
    """Negative expected goals should raise a helpful validation error."""
    with pytest.raises(ValueError, match="expected_goals"):
        poisson_over_probability(threshold=2, expected_goals=-0.1)


def test_probability_to_implied_odds_converts_probability() -> None:
    """An even 50 percent probability should map to 2.0 odds."""
    assert probability_to_implied_odds(0.5) == 2.0


@pytest.mark.parametrize("probability", [0, -0.1, 1.1])
def test_probability_to_implied_odds_rejects_invalid_values(probability: float) -> None:
    """Invalid probabilities should raise a helpful validation error."""
    with pytest.raises(ValueError, match="probability"):
        probability_to_implied_odds(probability)
