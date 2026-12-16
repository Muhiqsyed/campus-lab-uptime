"""Report recorded downtime for fictional campus equipment."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path

FIELDS = ["equipment", "fault", "minutes"]


def summarize(path):
    counts = Counter()
    downtime = defaultdict(int)
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("Expected CSV header: " + ",".join(FIELDS))
        for row in reader:
            line = reader.line_num
            if None in row or any(row[key] is None for key in FIELDS):
                raise ValueError(f"Line {line}: expected exactly three columns")
            equipment = row["equipment"].strip()
            fault = row["fault"].strip().lower()
            minutes = row["minutes"].strip()
            if not equipment or not fault or not minutes.isascii() or not minutes.isdecimal():
                raise ValueError(f"Line {line}: equipment, fault and whole minutes required")
            duration = int(minutes)
            if not 0 < duration <= 525600:
                raise ValueError(f"Line {line}: minutes must be 1-525600")
            downtime[equipment] += duration
            counts[equipment, fault] += 1
    return sorted(downtime.items(), key=lambda row: (-row[1], row[0])), sorted(
        ((equipment, fault, count) for (equipment, fault), count in counts.items() if count > 1),
        key=lambda row: (-row[2], row[0], row[1]),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Synthetic maintenance CSV")
    args = parser.parse_args()
    try:
        downtime, repeats = summarize(args.csv_file)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Error: {error}\n")
    print("Recorded downtime")
    for equipment, minutes in downtime:
        print(f"{equipment}: {minutes} minutes")
    if not downtime:
        print("No incidents recorded.")
    print("\nRepeated faults on the same equipment")
    for equipment, fault, count in repeats:
        print(f"{equipment} / {fault}: {count} incidents")
    if not repeats:
        print("None.")


if __name__ == "__main__":
    main()
