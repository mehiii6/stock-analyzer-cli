import pytest

from src.analyzer import (
    analyze_prices,
    calculate_returns,
    load_prices,
)


def test_load_prices():
    prices = load_prices("data/stock.csv")
    assert len(prices) == 5


def test_average():
    results = analyze_prices([150, 155, 153, 158, 160])
    assert results["average"] == pytest.approx(155.2)


def test_minimum():
    results = analyze_prices([150, 155, 153])
    assert results["minimum"] == 150


def test_maximum():
    results = analyze_prices([150, 155, 153])
    assert results["maximum"] == 155


def test_total_return():
    results = analyze_prices([100, 120])
    assert results["total_return"] == pytest.approx(20)


def test_daily_returns():
    returns = calculate_returns([100, 110, 99])
    assert returns == pytest.approx([10, -10])


def test_invalid_prices(tmp_path):
    file = tmp_path / "invalid.csv"
    file.write_text("Date,Close\n2026-11-20,-10\n")

    with pytest.raises(ValueError):
        load_prices(str(file))
