"""Tests for metrics.py: assertions, approx, raises, a fixture and parametrize."""

import pytest

from portfolio_analytics.metrics import period_returns, simple_return


# One test function, a table of cases: each row is a test of its own.
@pytest.mark.parametrize(
    "start, end, expected",
    [
        pytest.param(100, 150, 0.5, id="gain"),
        pytest.param(100, 50, -0.5, id="loss"),
        pytest.param(80, 80, 0.0, id="unchanged"),
        pytest.param(100, 110, 0.1, id="ten-percent"),
    ],
)
def test_simple_return(start, end, expected):
    # approx, not ==: 110 / 100 - 1 gives 0.10000000000000009
    assert simple_return(start, end) == pytest.approx(expected)


# Invalid input: several values, one expectation.
@pytest.mark.parametrize("start", [0, -1, -100.5])
def test_start_price_must_be_positive(start):
    with pytest.raises(ValueError, match="must be positive"):
        simple_return(start, 110)


def test_period_returns_of_three_prices():
    prices = [100, 110, 99]                          # arrange

    result = period_returns(prices)                  # act

    assert result == pytest.approx([0.1, -0.1])      # assert


# The fixture `prices` comes from conftest.py.
def test_one_return_less_than_prices(prices):
    assert len(period_returns(prices)) == 3


def test_no_return_below_minus_one(prices):
    assert min(period_returns(prices)) > -1
