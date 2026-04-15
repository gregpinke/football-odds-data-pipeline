# Methodology

This project demonstrates a simple football analytics pipeline focused on data ingestion, feature engineering, market comparison, and educational backtesting. It is designed as a portfolio example for data engineering and analytics workflows rather than a claim of betting profitability.

## API Ingestion

The pipeline starts by reading a football API base URL and API key from environment variables. The collection step requests match data, checks for HTTP and payload errors, and normalizes the response into a flat tabular dataset. The saved raw dataset includes identifiers, teams, kickoff time, market odds, and a few pre-match model inputs.

## Feature Engineering

The features step converts pre-match expected-goals style inputs into over-2.5-goals probabilities. Two educational inputs are used:

- `total_xg_prematch`
- `avg_goals_prematch`

Both are treated as the expected total goals value for a Poisson model.

## Poisson Probability Example

For a Poisson distribution with expected goals `lambda`, the probability of over 2.5 goals is:

`P(goals > 2) = 1 - [P(0) + P(1) + P(2)]`

If `lambda = 2.8`, then the model estimates the chance of at least 3 goals by subtracting the cumulative probability of 0, 1, or 2 goals from 1.

## Implied Odds Comparison

Probabilities can be converted to implied decimal odds with:

`implied_odds = 1 / probability`

The project compares model-derived implied odds against market odds for the over-2.5 market. When market odds are longer than implied odds, the row is marked as an educational signal because the market appears to offer a higher payout than the model suggests.

## Educational Signal Generation

Three simple signals are generated:

- from expected goals
- from average goals
- from a provider probability

A consensus signal is produced when at least two of the three signals are true. This is intentionally simple and is meant to show how downstream rules can be built from engineered features.

## Limitations

These models are highly simplified and omit many important factors such as team strength, injuries, league effects, bookmaker margin, sample bias, and market movement. Poisson assumptions may also be unrealistic for real match dynamics. For that reason, the repository should be viewed as an educational analytics pipeline and not as evidence of a profitable betting strategy.
