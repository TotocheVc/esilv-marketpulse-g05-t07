import json
from pathlib import Path

import pytest

from providers.bloomberg_provider import fetch_bloomberg_prices, find_reference_series

SAMPLE_DIR = Path(__file__).resolve().parent.parent / "data" / "sample"


def test_sample_rows_match_the_expected_reference():
    with open(SAMPLE_DIR / "bloomberg_reference_expected.json", encoding="utf-8") as file:
        expected = json.load(file)["rows"]

    assert fetch_bloomberg_prices("AAPL") + fetch_bloomberg_prices("SP500") == expected


def test_unknown_ticker_raises_key_error():
    with pytest.raises(KeyError):
        fetch_bloomberg_prices("MSFT")


def test_missing_series_raises_value_error():
    with pytest.raises(ValueError, match="SPX Index"):
        find_reference_series({"series": []}, "SPX Index")


def test_live_mode_is_not_available():
    with pytest.raises(NotImplementedError):
        fetch_bloomberg_prices("AAPL", mode="LIVE")
