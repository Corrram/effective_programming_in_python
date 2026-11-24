"""Fixture scopes: one database for the whole file, a fresh account per test.

    pytest demos/test_account_scopes.py --setup-show -q
"""

import pytest


@pytest.fixture(scope="module")
def database():
    print("  open database")
    yield "db"
    print("  close database")


# a fixture can use other fixtures
@pytest.fixture
def account(database):
    yield {"cash": 10_000}


def test_buy(account):
    account["cash"] -= 2_500
    assert account["cash"] == 7_500


def test_sell(account):
    # a fresh account: test_buy's purchase is not visible here
    account["cash"] += 1_000
    assert account["cash"] == 11_000


def test_value(account):
    assert account["cash"] == 10_000
