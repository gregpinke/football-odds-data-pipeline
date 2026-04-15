"""Collect and normalize football match data from an API."""

from __future__ import annotations

from typing import Any

import pandas as pd
import requests

from src.config import FOOTBALL_API_BASE_URL, FOOTBALL_API_KEY, RAW_MATCHES_FILE
from src.utils.io_helpers import save_csv
from src.utils.logging_setup import setup_logger
from src.utils.validators import validate_required_columns


logger = setup_logger(__name__)

EXPECTED_COLUMNS = [
    "match_id",
    "home_team",
    "away_team",
    "date_unix",
    "market_odds_over25",
    "total_xg_prematch",
    "avg_goals_prematch",
    "provider_over25_probability",
]


def _extract_matches(payload: Any) -> list[dict[str, Any]]:
    """Extract a match list from a typical football API payload."""
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("matches", "response", "data"):
            matches = payload.get(key)
            if isinstance(matches, list):
                return matches
    raise ValueError("API response did not contain a valid list of matches")


def normalize_matches(payload: Any) -> pd.DataFrame:
    """Normalize raw match payload data into the expected tabular schema."""
    matches = _extract_matches(payload)
    records: list[dict[str, Any]] = []

    for match in matches:
        if not isinstance(match, dict):
            raise ValueError("Each match entry must be a JSON object")

        records.append(
            {
                "match_id": match.get("match_id", match.get("id")),
                "home_team": match.get("home_team"),
                "away_team": match.get("away_team"),
                "date_unix": match.get("date_unix", match.get("kickoff_unix")),
                "market_odds_over25": match.get("market_odds_over25"),
                "total_xg_prematch": match.get("total_xg_prematch"),
                "avg_goals_prematch": match.get("avg_goals_prematch"),
                "provider_over25_probability": match.get("provider_over25_probability"),
            }
        )

    dataframe = pd.DataFrame(records)
    validate_required_columns(dataframe, EXPECTED_COLUMNS)
    return dataframe[EXPECTED_COLUMNS]


def collect_matches() -> pd.DataFrame:
    """Fetch, normalize, and save match data from the configured football API."""
    if not FOOTBALL_API_BASE_URL:
        raise ValueError("FOOTBALL_API_BASE_URL is not configured")
    if not FOOTBALL_API_KEY:
        raise ValueError("FOOTBALL_API_KEY is not configured")

    endpoint = FOOTBALL_API_BASE_URL.rstrip("/") + "/matches"
    headers = {"X-API-Key": FOOTBALL_API_KEY}

    logger.info("Requesting match data from %s", endpoint)

    try:
        response = requests.get(endpoint, headers=headers, timeout=30)
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        raise RuntimeError(f"Failed to collect match data from API: {exc}") from exc
    except ValueError as exc:
        raise RuntimeError("Failed to parse API response as JSON") from exc

    dataframe = normalize_matches(payload)
    save_csv(dataframe, RAW_MATCHES_FILE)
    logger.info("Saved %s raw matches to %s", len(dataframe), RAW_MATCHES_FILE)
    return dataframe


if __name__ == "__main__":
    collect_matches()
