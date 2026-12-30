def normalize_price_row(row):
    """Convert numeric fields of a canonical price row from strings to numbers."""
    return {
        "date": row["date"],
        "ticker": row["ticker"],
        "open": float(row["open"]),
        "high": float(row["high"]),
        "low": float(row["low"]),
        "close": float(row["close"]),
        "volume": int(float(row["volume"])),
    }


def normalize_prices(rows):
    """Normalize a list of canonical price rows."""
    return [normalize_price_row(row) for row in rows]


def index_by_date(rows):
    """Index price observations by date."""
    return {row["date"]: row for row in rows}


def align_series(instrument_rows, benchmark_rows):
    """Return instrument and benchmark rows aligned on common sorted dates."""
    instrument_by_date = index_by_date(instrument_rows)
    benchmark_by_date = index_by_date(benchmark_rows)
    common_dates = sorted(set(instrument_by_date) & set(benchmark_by_date))
    aligned_instrument = [instrument_by_date[date] for date in common_dates]
    aligned_benchmark = [benchmark_by_date[date] for date in common_dates]
    return aligned_instrument, aligned_benchmark


def get_first_close(rows):
    """Return the first close, which must be positive because we divide by it."""
    first_close = float(rows[0]["close"])
    if first_close <= 0:
        raise ValueError(f"First close must be positive, got {first_close}")
    return first_close


def calculate_period_return(rows):
    """Calculate total percentage return between the first and last close."""
    if len(rows) < 2:
        return 0.0
    first_close = get_first_close(rows)
    last_close = float(rows[-1]["close"])
    return (last_close / first_close - 1.0) * 100.0


def calculate_relative_performance(instrument_return, benchmark_return):
    """Calculate relative performance in percentage points (instrument - benchmark)."""
    return instrument_return - benchmark_return


def calculate_base_100(rows):
    """Rebase a price series to 100 at its first observation."""
    if not rows:
        return []
    first_close = get_first_close(rows)
    return [
        {"date": row["date"], "base_100": (float(row["close"]) / first_close) * 100.0}
        for row in rows
    ]


def calculate_daily_returns(rows):
    """Calculate the percentage change of the close from one row to the next."""
    return [
        {
            "date": current["date"],
            "daily_return": (float(current["close"]) / float(previous["close"]) - 1.0) * 100.0,
        }
        for previous, current in zip(rows, rows[1:], strict=False)
    ]
