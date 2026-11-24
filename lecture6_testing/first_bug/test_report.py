"""Three lines state what we expect, and the computer checks it.

Run `pytest -q` in this folder: the test fails and shows the bug in report.py.
"""

from report import simple_return


def test_simple_return():
    assert simple_return(100, 150) == 0.5
