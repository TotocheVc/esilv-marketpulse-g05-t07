from pathlib import Path
import json

BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

DEFAULT_SAMPLE_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "data"
    / "sample"
    / "bloomberg_reference_sample.json"
)


def load_bloomberg_reference_sample(path=None):
    """Load the approved Bloomberg fallback JSON fixture."""
    target_path = Path(path) if path else DEFAULT_SAMPLE_PATH
    with open(target_path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    """Return the series matching the given Bloomberg identifier."""
    for series in payload.get("series", []):
        if series.get("provider_identifier") == provider_identifier:
            return series
    raise ValueError(f"Bloomberg reference series not found for {provider_identifier}")


def normalize_bloomberg_history(series, canonical_ticker=None):
    """Normalize an approved sample series into canonical MarketPulse rows."""
    ticker = canonical_ticker or series["canonical_ticker"]
    rows = []
    for obs in series["observations"]:
        rows.append(
            {
                "date": obs["observation_date"],
                "ticker": ticker,
                "open": float(obs["open_value"]),
                "high": float(obs["high_value"]),
                "low": float(obs["low_value"]),
                "close": float(obs["close_value"]),
                "volume": int(obs["volume_value"]),
            }
        )
    return rows


def fetch_raw_bloomberg_history(identifier, start_date=None, end_date=None):
    """Placeholder hook for classroom LIVE Bloomberg terminal access."""
    raise NotImplementedError(
        "LIVE Bloomberg access is only available in the authorized classroom environment."
    )


def fetch_bloomberg_prices(ticker, mode="APPROVED_SAMPLE", sample_path=None):
    """Fetch canonical price rows for a ticker from the Bloomberg provider stage."""
    if ticker not in BLOOMBERG_IDENTIFIERS:
        raise KeyError(f"Unknown canonical ticker for Bloomberg provider: {ticker}")

    provider_id = BLOOMBERG_IDENTIFIERS[ticker]

    if mode == "APPROVED_SAMPLE":
        payload = load_bloomberg_reference_sample(sample_path)
        series = find_reference_series(payload, provider_id)
        return normalize_bloomberg_history(series, canonical_ticker=ticker)

    if mode == "LIVE":
        fetch_raw_bloomberg_history(provider_id)

    raise ValueError(f"Unsupported Bloomberg access mode: {mode}")
