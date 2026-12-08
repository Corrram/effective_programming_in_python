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

# tests/test_quotes.py: added at the end

def test_portfolio_value(monkeypatch):
    fake_prices = {"AAPL": 200.0, "MSFT": 400.0}
    monkeypatch.setattr(quotes, "fetch_price",
                        lambda ticker: fake_prices[ticker])

    value = quotes.portfolio_value({"AAPL": 3, "MSFT": 2})

    assert value == 1400.0      # 3 * 200 + 2 * 400


def test_empty_portfolio_is_worth_nothing(mocker):
    mock_fetch = mocker.patch("portfolio_analytics.quotes.fetch_price")

    assert quotes.portfolio_value({}) == 0
    mock_fetch.assert_not_called()


def test_portfolio_value_asks_once_per_ticker(mocker):
    mock_fetch = mocker.patch(
        "portfolio_analytics.quotes.fetch_price", return_value=200.0
    )

    quotes.portfolio_value({"AAPL": 3, "MSFT": 2})

    assert mock_fetch.call_count == 2
    mock_fetch.assert_any_call("AAPL")
    mock_fetch.assert_any_call("MSFT")
