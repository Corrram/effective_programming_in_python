"""Marks: labels on tests (slow, skip, skipif, xfail)."""

import sys

import pytest

from portfolio_analytics.metrics import sharpe_ratio


@pytest.mark.slow
def test_sharpe_ratio_of_two_million_returns():
    returns = [0.01, -0.01] * 1_000_000
    assert sharpe_ratio(returns) == pytest.approx(0.0)


@pytest.mark.skip(reason="drawdown is not implemented yet")
def test_max_drawdown():
    ...


@pytest.mark.skipif(sys.platform == "win32", reason="needs a Unix shell")
def test_export_script():
    ...


@pytest.mark.xfail(reason="one return has no volatility, see issue 12")
def test_sharpe_ratio_of_one_return():
    assert sharpe_ratio([0.1]) == 0.0
