"""Probability and odds conversion utilities."""

from __future__ import annotations

import math

try:
    from scipy.stats import poisson
except ModuleNotFoundError:  # pragma: no cover - fallback for minimal environments
    poisson = None


def poisson_over_probability(threshold: int, expected_goals: float) -> float:
    """Return the probability of goals being strictly greater than ``threshold``."""
    if threshold < 0:
        raise ValueError("threshold must be a non-negative integer")
    if expected_goals < 0:
        raise ValueError("expected_goals must be non-negative")

    if poisson is not None:
        cumulative_probability = poisson.cdf(threshold, expected_goals)
    else:
        cumulative_probability = sum(
            math.exp(-expected_goals) * (expected_goals**goals) / math.factorial(goals)
            for goals in range(threshold + 1)
        )
    return float(1.0 - cumulative_probability)


def probability_to_implied_odds(probability: float) -> float:
    """Convert a probability into decimal implied odds."""
    if probability <= 0 or probability > 1:
        raise ValueError("probability must be greater than 0 and less than or equal to 1")
    return float(1.0 / probability)
