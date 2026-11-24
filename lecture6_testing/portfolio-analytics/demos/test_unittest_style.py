"""The first two tests, written with unittest from the standard library.

pytest also runs unittest tests: pytest demos/test_unittest_style.py -v
"""

import unittest

from portfolio_analytics.metrics import simple_return


class TestSimpleReturn(unittest.TestCase):
    def test_gain(self):
        self.assertEqual(simple_return(100, 150), 0.5)

    def test_loss(self):
        self.assertEqual(simple_return(100, 50), -0.5)
