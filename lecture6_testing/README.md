# Lecture 6: Testing with pytest

The example code of the lecture, ready to run. All numbers and reports on the
slides come from this project.

## Setup

In a terminal in this folder, with your virtual environment active (Lecture 5):

```
pip install pytest pytest-cov pytest-xdist pytest-mock requests
```

The project needs pytest 9 or newer (check with `pytest --version`).

## 1. A bug that raises no exception: `first_bug/`

```
cd first_bug
python report.py      # runs fine, and prints a wrong return
pytest -q             # the test fails and shows the bug
```

Repair `report.py` until the test passes.

## 2. The example project: `portfolio-analytics/`

```
portfolio-analytics/
    pyproject.toml              settings for pytest
    src/portfolio_analytics/    the package: metrics.py, data.py, quotes.py
    tests/                      all tests (they pass)
    demos/                      extra examples, some fail on purpose
```

Run everything from the folder `portfolio-analytics`:

```
cd portfolio-analytics
pytest
```

Expected: 24 passed, 1 skipped, 1 xfailed, in about 10 seconds
(on Windows 23 passed and 2 skipped: one test needs a Unix shell).

### Commands from the slides

| What | Command |
| --- | --- |
| One file | `pytest tests/test_metrics.py` |
| One test, one line per case | `pytest tests/test_metrics.py::test_simple_return -v` |
| By name | `pytest -k simple_return -q` |
| Everything but the slow tests | `pytest -m "not slow"` |
| Only the slow tests | `pytest -m slow -q` |
| Explain skipped and xfailed tests | `pytest -m "not slow" -ra` |
| The five slowest tests | `pytest --durations=5` |
| Coverage | `pytest -m "not slow" --cov=portfolio_analytics --cov-report=term-missing` |
| Coverage as HTML (open `htmlcov/index.html`) | `pytest -m "not slow" --cov=portfolio_analytics --cov-report=html` |
| Eight slow tests, one after the other | `pytest tests/test_simulation.py` |
| The same in parallel | `pytest tests/test_simulation.py -n 4` |

### Where to find what

| File | Topic |
| --- | --- |
| `tests/test_metrics.py` | `assert`, `pytest.approx`, `pytest.raises`, `parametrize` |
| `tests/conftest.py` | shared fixtures, `autouse` |
| `tests/test_data.py` | the built-in fixture `tmp_path` |
| `tests/test_marks.py` | `slow`, `skip`, `skipif`, `xfail` |
| `tests/test_quotes.py` | `monkeypatch` and `mocker` |
| `tests/test_simulation.py` | slow tests for `pytest-xdist` |

### Demos

The folder `demos/` is not part of the normal test run. Run its files one by one:

| What | Command |
| --- | --- |
| Four failure reports to read (all fail on purpose) | `pytest demos/test_failures.py` |
| Setup and teardown with `yield` (one test fails on purpose) | `pytest demos/test_account_yield.py -s -q --tb=no` |
| Fixture scopes | `pytest demos/test_account_scopes.py --setup-show -q` |
| The same tests with `unittest` | `pytest demos/test_unittest_style.py -v` |

### Things to try

1. The coverage report lists lines of `data.py` as missing: write a test for
   `save_prices` in `tests/test_data.py` (use `tmp_path`) until the file reaches 100 %.
2. Repair the four tests in `demos/test_failures.py`, then rerun only the failed
   ones with `pytest demos/test_failures.py --lf`.
3. Break `simple_return` in `metrics.py` (remove the `- 1`) and run `pytest -x`:
   which tests notice?
4. Add a row to the table of cases in `test_simple_return`.
