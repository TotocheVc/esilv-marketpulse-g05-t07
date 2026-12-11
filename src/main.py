from pathlib import Path
import json

try:
    from src.analytics import (
        align_series,
        calculate_base_100,
        calculate_period_return,
        calculate_relative_performance,
    )
    from src.providers.bloomberg_provider import fetch_bloomberg_prices
except ImportError:
    from analytics import (
        align_series,
        calculate_base_100,
        calculate_period_return,
        calculate_relative_performance,
    )
    from providers.bloomberg_provider import fetch_bloomberg_prices

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "sample"

LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
LOOKBACK_PARAM = "1mo"
INTERVAL_PARAM = "1d"
PROVIDER_LABEL = "Yahoo Finance via yfinance"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def build_market_snapshot(provider_mode="APPROVED_SAMPLE"):
    """Build the shared MarketPulse snapshot consumed by CLI and dashboard."""
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices = fetch_bloomberg_prices(instrument["ticker"], mode=provider_mode)
    benchmark_prices = fetch_bloomberg_prices(benchmark["ticker"], mode=provider_mode)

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

    provider_label = (
        "Bloomberg stage - APPROVED_SAMPLE"
        if provider_mode == "APPROVED_SAMPLE"
        else "Bloomberg - LIVE"
    )

    return {
        "provider": provider_label,
        "access_mode": provider_mode,
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {
            "ticker": instrument["ticker"],
            "name": instrument["name"],
            "currency": instrument.get("currency", "USD"),
        },
        "benchmark": {
            "ticker": benchmark["ticker"],
            "name": benchmark["name"],
        },
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": relative_performance,
        "instrument_base_100": instrument_base_100,
        "benchmark_base_100": benchmark_base_100,
    }


def print_market_snapshot(snapshot):
    """Print the MarketPulse snapshot to the terminal."""
    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]

    print("=== MarketPulse ===")
    print()
    print("Provider")
    print(snapshot["provider"])
    print()
    print("Access mode")
    print(snapshot["access_mode"])
    print()
    print("Market configuration")
    print(f"Instrument : {inst['ticker']} - {inst['name']}")
    print(f"Benchmark  : {bm['ticker']} - {bm['name']}")
    print(f"Period     : {snapshot['lookback']}")
    print(f"Interval   : {snapshot['interval']}")
    print()
    print("Comparison")
    print(f"Common observations : {len(snapshot['instrument_base_100'])}")
    print(f"{inst['ticker']} return : {snapshot['instrument_return']:+.2f}%")
    print(f"{bm['ticker']} return : {snapshot['benchmark_return']:+.2f}%")
    print(
        f"Relative performance : {snapshot['relative_performance']:+.2f} percentage points"
    )
    print(
        f"Base 100 ({inst['ticker']}): "
        f"{snapshot['instrument_base_100'][0]['base_100']:.2f} -> "
        f"{snapshot['instrument_base_100'][-1]['base_100']:.2f}"
    )
    print(
        f"Base 100 ({bm['ticker']}): "
        f"{snapshot['benchmark_base_100'][0]['base_100']:.2f} -> "
        f"{snapshot['benchmark_base_100'][-1]['base_100']:.2f}"
    )


def main():
    snapshot = build_market_snapshot()
    print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()
