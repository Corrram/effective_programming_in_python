import os
import requests

API = "https://api.example.com/quote"


def fetch_price(ticker):
    """Current price of one share, from the web service."""
    key = os.getenv("QUOTE_API_KEY", "demo")
    params = {"symbol": ticker, "key": key}
    response = requests.get(API, params=params, timeout=10)
    response.raise_for_status()
    return response.json()["price"]


def position_value(ticker, quantity):
    """Market value of a position."""
    return quantity * fetch_price(ticker)
