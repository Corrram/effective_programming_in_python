"""Reading and writing price files."""

import csv


def load_prices(path):
    """Load prices from a CSV file.

    :param path: Path to CSV file.
    :return: List of prices.
    """
    with open(path, newline="") as file:
        return [float(row["close"]) for row in csv.DictReader(file)]


def save_prices(path, prices):
    """Write prices to a CSV file."""
    with open(path, "w") as file:
        file.write("close\n")
        file.writelines(f"{price}\n" for price in prices)
