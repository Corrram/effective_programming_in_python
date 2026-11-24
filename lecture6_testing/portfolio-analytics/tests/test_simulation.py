"""Eight slow tests: try `pytest tests/test_simulation.py` with and without `-n 4`."""

import time

import pytest


@pytest.mark.slow
@pytest.mark.parametrize("seed", range(8))
def test_simulation(seed):
    time.sleep(1)   # stands for a simulation
