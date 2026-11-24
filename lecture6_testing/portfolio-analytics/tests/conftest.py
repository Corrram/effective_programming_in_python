"""Shared fixtures: available in every test file of this folder, without import."""

import pytest


@pytest.fixture
def prices():
    return [100, 110, 99, 108.9]


@pytest.fixture(autouse=True)
def test_mode(monkeypatch):
    monkeypatch.setenv("PORTFOLIO_TEST_MODE", "1")
