"""Four tests that FAIL ON PURPOSE: practise reading failure reports.

    pytest demos/test_failures.py

For each failure, start at the lines marked with E. Then repair the test
(or decide that the code is wrong) and rerun only what failed: pytest --lf
"""

import pytest

from portfolio_analytics import quotes
from portfolio_analytics.metrics import period_returns, simple_return


def test_simple_return_ten_percent():
    # The function is correct, the test is too strict: use pytest.approx.
    assert simple_return(100, 110) == 0.1


def test_period_returns_wrong_expectation():
    # The expected list is wrong: the report names the element that is off.
    assert period_returns([100, 110, 99]) == pytest.approx([0.1, -0.2])


def test_negative_end_price_is_rejected():
    # DID NOT RAISE: simple_return accepts a negative end price. Intended?
    with pytest.raises(ValueError):
        simple_return(100, -5)


def test_fetch_price_wrong_parameter_name(mocker):
    # The test expects "ticker", the code sends "symbol":
    # the report shows the expected and the actual call.
    mock_get = mocker.patch("portfolio_analytics.quotes.requests.get")
    mock_get.return_value.json.return_value = {"price": 200.0}

    quotes.fetch_price("AAPL")

    mock_get.assert_called_once_with(
        quotes.API, params={"ticker": "AAPL", "key": "demo"}, timeout=10
    )
