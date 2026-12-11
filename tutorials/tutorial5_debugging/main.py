from loader import load_measurements, load_participants
from preprocessing import clean_measurements, clean_participants
from stats import (
    aggregate_by_group,
    compute_improvements,
    index_measurements_by_participant,
)
from summary import generate_report


def main():
    participants_raw = load_participants("data/participants.csv")
    measurements_raw = load_measurements("data/measurements.csv")

    participants = clean_participants(participants_raw)
    measurements = clean_measurements(measurements_raw)

    index = index_measurements_by_participant(measurements)
    improvements = compute_improvements(participants, index)
    group_stats = aggregate_by_group(improvements)

    report = generate_report(improvements, group_stats)
    print(report)


if __name__ == "__main__":
    main()
