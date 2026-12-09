from pathlib import Path
import csv
import json

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
    normalize_prices,
)

DATA_DIR = Path("data/sample")

# These starter values mirror config/settings.yml.
# settings.yml is a human-readable configuration contract in the CORE.
# Parsing YAML is optional and is not required by the 18-hour lab sequence.
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def get_first_close(prices):
    row = prices[0]
    return float(row["close"])

def get_last_close(prices):
    row = prices[-1]
    return float(row["close"])


def print_price_summary(label, prices, currency=""):
    unit = f" {currency}" if currency else ""
    print(f"{label}")
    print(f"First close: {get_first_close(prices)}{unit}")
    print(f"Last close: {get_last_close(prices)}{unit}")


def main():
    instruments = load_instruments()
    prices = load_prices()

    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices = normalize_prices(filter_prices(prices, instrument["ticker"]))
    benchmark_prices = normalize_prices(filter_prices(prices, benchmark["ticker"]))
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
    print("Instrument")
    print(f"{instrument['ticker']} - {instrument['name']}")
    print(f"Last price: {instrument_latest['close']} {instrument['currency']}")
    print()
    print("Benchmark")
    print(f"{benchmark['ticker']} - {benchmark['name']}")
    print(f"Last level: {benchmark_latest['close']}")
    print()
    print(f"Period: {LOOKBACK_LABEL}")
    print(f"Interval: {INTERVAL_LABEL}")
    print()
    print("Observations")
    print(f"{instrument['ticker']}: {len(instrument_prices)}")
    print(f"{benchmark['ticker']}: {len(benchmark_prices)}")
    print()
    print_price_summary("Instrument", instrument_prices, instrument["currency"])
    print()
    print_price_summary("Benchmark", aligned_benchmark)
    print()
    print("Comparison")
    print(f"Common observations: {len(aligned_instrument)}")
    print(f"{instrument['ticker']} return: {instrument_return:+.2f}%")
    print(f"{benchmark['ticker']} return: {benchmark_return:+.2f}%")
    print(f"Relative performance: {relative_performance:+.2f} pp")
    print(
        f"Base 100 ({instrument['ticker']}): "
        f"{instrument_base_100[0]['base_100']:.2f} -> {instrument_base_100[-1]['base_100']:.2f}"
    )
    print(
        f"Base 100 ({benchmark['ticker']}): "
        f"{benchmark_base_100[0]['base_100']:.2f} -> {benchmark_base_100[-1]['base_100']:.2f}"
    )


if __name__ == "__main__":
    main()
