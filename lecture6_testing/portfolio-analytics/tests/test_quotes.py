"""Tests for quotes.py: test doubles with monkeypatch and mocker.

No test in this file touches the internet.
"""

from portfolio_analytics import quotes


def test_position_value(monkeypatch):
    monkeypatch.setattr(quotes, "fetch_price", lambda ticker: 200.0)

    assert quotes.position_value("AAPL", 3) == 600.0


def test_fetch_price_sends_the_api_key(monkeypatch, mocker):
    monkeypatch.setenv("QUOTE_API_KEY", "secret")
    mock_get = mocker.patch("portfolio_analytics.quotes.requests.get")

    quotes.fetch_price("AAPL")

    assert mock_get.call_args.kwargs["params"]["key"] == "secret"


def test_fetch_price_asks_the_service(mocker):
    # Arrange: replace requests.get by a mock and script its answer
    mock_get = mocker.patch("portfolio_analytics.quotes.requests.get")
    mock_get.return_value.json.return_value = {"price": 200.0}

    # Act
    price = quotes.fetch_price("AAPL")

    # Assert: the result, and how the service was called
    assert price == 200.0
    mock_get.assert_called_once_with(
        quotes.API, params={"symbol": "AAPL", "key": "demo"}, timeout=10
    )
