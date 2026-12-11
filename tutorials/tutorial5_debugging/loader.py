import csv


def load_participants(csv_path: str) -> list[dict[str, str | None]]:
    """
    Load participant information from CSV.

    Columns:
        - participant_id
        - name
        - group
        - age
    """
    records: list[dict[str, str | None]] = []

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(
                {
                    "participant_id": row.get("participant_id") or None,
                    "name": row.get("name") or None,
                    "group": row.get("group") or None,
                    "age": row.get("age") or None,
                }
            )

    return records


def load_measurements(csv_path: str) -> list[dict[str, str | None]]:
    """
    Load measurement data from CSV.

    Columns:
        - participant_id
        - session
        - score
    """
    records: list[dict[str, str | None]] = []

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(
                {
                    "participant_id": row.get("participant_id") or None,
                    "session": row.get("session") or None,
                    "score": row.get("score") or None,
                }
            )

    return records
