import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)


def make_rows(closes_by_date):
    """Build minimal price rows from a {date: close} dictionary."""
    return [{"date": date, "close": close} for date, close in closes_by_date.items()]


@pytest.fixture
def aapl_rows():
    return make_rows({"2026-09-01": 250.0, "2026-09-02": 255.0, "2026-09-03": 266.2})


def test_align_series_keeps_only_common_dates(aapl_rows):
    benchmark_rows = make_rows({"2026-09-02": 6650.0, "2026-09-03": 6742.0, "2026-09-04": 6750.0})

    instrument, benchmark = align_series(aapl_rows, benchmark_rows)

    assert [row["date"] for row in instrument] == ["2026-09-02", "2026-09-03"]
    assert [row["date"] for row in benchmark] == ["2026-09-02", "2026-09-03"]


def test_period_return_matches_hand_calculation(aapl_rows):
    # 266.2 / 250 - 1 = 0.0648
    assert calculate_period_return(aapl_rows) == pytest.approx(6.48)


def test_period_return_is_zero_with_a_single_price():
    assert calculate_period_return(make_rows({"2026-09-01": 250.0})) == 0.0


@pytest.mark.parametrize("calculate", [calculate_period_return, calculate_base_100])
def test_zero_first_close_raises_a_clear_error(calculate):
    rows = make_rows({"2026-09-01": 0.0, "2026-09-02": 110.0})

    with pytest.raises(ValueError, match="First close must be positive"):
        calculate(rows)


@pytest.mark.parametrize(
    ("last_close", "expected"),
    [(110.0, 110.0), (80.0, 80.0), (100.0, 100.0)],
)
def test_base_100_follows_the_price(last_close, expected):
    rows = make_rows({"2026-09-01": 100.0, "2026-09-02": last_close})

    assert calculate_base_100(rows)[-1]["base_100"] == pytest.approx(expected)


def test_base_100_starts_at_100(aapl_rows):
    assert calculate_base_100(aapl_rows)[0]["base_100"] == pytest.approx(100.0)


def test_base_100_is_empty_without_prices():
    assert calculate_base_100([]) == []


def test_relative_performance_is_instrument_minus_benchmark():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_daily_returns_compare_each_day_with_the_previous_one():
    rows = make_rows({"2026-09-01": 100.0, "2026-09-02": 110.0, "2026-09-03": 99.0})

    returns = calculate_daily_returns(rows)

    assert [row["date"] for row in returns] == ["2026-09-02", "2026-09-03"]
    assert [row["daily_return"] for row in returns] == pytest.approx([10.0, -10.0])


def test_daily_returns_are_empty_with_a_single_price():
    assert calculate_daily_returns(make_rows({"2026-09-01": 100.0})) == []
