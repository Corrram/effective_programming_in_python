"""Tests for data.py: the built-in fixture tmp_path."""

from portfolio_analytics.data import load_prices, save_prices


def test_load_prices(tmp_path):
    file = tmp_path / "prices.csv"
    file.write_text("date,close\n2026-11-02,100\n")

    assert load_prices(file) == [100.0]


# save_prices has no test yet: the coverage report shows its lines as missing.
