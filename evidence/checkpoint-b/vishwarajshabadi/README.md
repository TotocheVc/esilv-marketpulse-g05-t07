# Checkpoint B

## Student

- Name: Vishwaraj Shabadi
- GitHub: @vishwarajshabadi

## Contribution

- Branch: `8-td07-normaliser-et-comparer-aapl-à-sp500`, `feature/yahoo-provider`
- Main commits:
  - a5a9297
  - 6947af7
- Pull Request: #9, #<TD08_PR_NUMBER>
- Reviewed Pull Request: #<TEAMMATE_PR_NUMBER>

## Work completed

Implemented TD07 normalization, date alignment, period return, base-100, and relative performance in `src/analytics.py`, and added the TD08 Yahoo Finance provider (`src/providers/yahoo_provider.py`) mapping `AAPL -> AAPL` and `SP500 -> ^GSPC` over a 1-month daily window while keeping `src/analytics.py` unchanged.

## Main difficulty

Keeping canonical tickers (`SP500`) separated from Yahoo symbols (`^GSPC`) at the provider boundary and aligning observations on common trading dates.

## Evidence

- 01_pull_request.png
- 02_code_review.png
- 03_yahoo_market_data.png
- 04_instrument_benchmark.png
