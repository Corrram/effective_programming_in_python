import itertools
from statistics import mean, stdev


def simple_return(start, end):
    """Return of an investment: 0.5 means +50 %."""
    if start <= 0:
        raise ValueError("start price must be positive")
    return end / start - 1


def period_returns(prices):
    """Returns from each price to the next one."""
    return [simple_return(a, b) for a, b in itertools.pairwise(prices)]


def sharpe_ratio(returns, risk_free=0.0):
    """Mean excess return per unit of volatility."""
    excess = [r - risk_free for r in returns]
    return mean(excess) / stdev(excess)
