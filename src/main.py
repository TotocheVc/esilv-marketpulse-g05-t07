from pathlib import Path
import json

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.yahoo_provider import YAHOO_SYMBOLS, fetch_yahoo_prices

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "sample"

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
LOOKBACK_PARAM = "1mo"
INTERVAL_PARAM = "1d"
PROVIDER_LABEL = "Yahoo Finance via yfinance"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def get_first_close(prices):
    row = prices[0]
    return float(row["close"])


def get_last_close(prices):
    row = prices[-1]
    return float(row["close"])


def print_price_summary(label, prices, currency=""):
    unit = f" {currency}" if currency else ""
    print(f"{label}")
    print(f"First close: {get_first_close(prices):.2f}{unit}")
    print(f"Last close: {get_last_close(prices):.2f}{unit}")


def main():
    instruments = load_instruments()

    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_ticker = instrument["ticker"]
    benchmark_ticker = benchmark["ticker"]

    instrument_prices = fetch_yahoo_prices(
        symbol=YAHOO_SYMBOLS[instrument_ticker],
        canonical_ticker=instrument_ticker,
        period=LOOKBACK_PARAM,
        interval=INTERVAL_PARAM,
    )
    benchmark_prices = fetch_yahoo_prices(
        symbol=YAHOO_SYMBOLS[benchmark_ticker],
        canonical_ticker=benchmark_ticker,
        period=LOOKBACK_PARAM,
        interval=INTERVAL_PARAM,
    )
    aligned_instrument, aligned_benchmark = align_series(
        instrument_prices, benchmark_prices
    )

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)
    relative_performance = calculate_relative_performance(
        instrument_return, benchmark_return
    )
    instrument_base_100 = calculate_base_100(aligned_instrument)
    benchmark_base_100 = calculate_base_100(aligned_benchmark)

    instrument_latest = aligned_instrument[-1]
    benchmark_latest = aligned_benchmark[-1]

    print("=== MarketPulse ===")
    print()
    print("Provider")
    print(PROVIDER_LABEL)
    print()
    print("Instrument")
    print(f"{instrument_ticker} - {instrument['name']}")
    print(f"Last price: {instrument_latest['close']:.2f} {instrument['currency']}")
    print()
    print("Benchmark")
    print(f"{benchmark_ticker} - {benchmark['name']}")
    print(f"Last level: {benchmark_latest['close']:.2f}")
    print()
    print(f"Period: {LOOKBACK_LABEL}")
    print(f"Interval: {INTERVAL_LABEL}")
    print()
    print("Observations")
    print(f"{instrument_ticker}: {len(instrument_prices)}")
    print(f"{benchmark_ticker}: {len(benchmark_prices)}")
    print()
    print_price_summary("Instrument", aligned_instrument, instrument["currency"])
    print()
    print_price_summary("Benchmark", aligned_benchmark)
    print()
    print("Comparison")
    print(f"Common observations: {len(aligned_instrument)}")
    print(f"{instrument_ticker} return: {instrument_return:+.2f}%")
    print(f"{benchmark_ticker} return: {benchmark_return:+.2f}%")
    print(f"Relative performance: {relative_performance:+.2f} pp")
    print(
        f"Base 100 ({instrument_ticker}): "
        f"{instrument_base_100[0]['base_100']:.2f} -> {instrument_base_100[-1]['base_100']:.2f}"
    )
    print(
        f"Base 100 ({benchmark_ticker}): "
        f"{benchmark_base_100[0]['base_100']:.2f} -> {benchmark_base_100[-1]['base_100']:.2f}"
    )


if __name__ == "__main__":
    main()
