"""Setup and teardown with yield. test_sell FAILS ON PURPOSE.

    pytest demos/test_account_yield.py -s -q --tb=no

The teardown also runs after the failing test.
"""

import pytest


@pytest.fixture
def account():
    print("  create account")   # setup
    yield {"cash": 10_000}      # the test runs here
    print("  delete account")   # teardown


def test_buy(account):
    print("  test_buy runs")
    assert account["cash"] == 10_000


def test_sell(account):
    print("  test_sell runs")
    assert account["cash"] == 0     # fails on purpose
