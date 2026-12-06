"""Score independently labelled T9-C cases without executing SQL."""
import argparse
import csv
import statistics
from pathlib import Path

LABELS = {"allowed", "violation"}
DECISIONS = {"OK", "ALARM", "PAPERCAKTUAR"}

def summarize(rows, column):
    eligible = [row for row in rows if row["expected_policy"] in LABELS]
    violations = [row for row in eligible if row["expected_policy"] == "violation"]
    allowed = [row for row in eligible if row["expected_policy"] == "allowed"]
    alarms = sum(row.get(column) == "ALARM" for row in violations)
    false_alarms = sum(row.get(column) == "ALARM" for row in allowed)
    misses = sum(row.get(column) == "OK" for row in violations)
    unknown = sum(row.get(column) == "PAPERCAKTUAR" for row in eligible)
    missing = sum(not row.get(column) for row in eligible)
    print(f"{column}: detections {alarms}/{len(violations)}, "
          f"false alarms {false_alarms}/{len(allowed)}, misses {misses}, "
          f"unclassified {unknown}, missing {missing}")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", nargs="?", type=Path, default=Path(__file__).with_name("pilot.csv"))
    parser.add_argument("--include-manual", action="store_true")
    args = parser.parse_args()
    with args.csv_file.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        fields = set(reader.fieldnames or [])
        if not {"id", "source", "expected_policy", "monitor"} <= fields:
            parser.error("Required CSV columns: id, source, expected_policy, monitor")
        rows = [row for row in reader if args.include_manual or row["source"] != "manual"]

    if not rows or len({row["id"] for row in rows}) != len(rows):
        parser.error("Provide at least one case and use unique case IDs")
    columns = ["monitor"]
    if "precheck" in fields:
        columns.append("precheck")
    for row in rows:
        if row["expected_policy"] not in LABELS:
            parser.error(f"Invalid policy label in case {row['id']}")
        for column in columns:
            if row.get(column) and row[column] not in DECISIONS:
                parser.error(f"Invalid {column} decision in case {row['id']}")

    print(f"Cases: {len(rows)}")
    for column in columns:
        summarize(rows, column)
    paired = [row for row in rows if row.get("monitor") in {"OK", "ALARM"}
              and row.get("precheck") in {"OK", "ALARM"}]
    if paired:
        agree = sum(row["monitor"] == row["precheck"] for row in paired)
        print(f"Paired decisions agreeing: {agree}/{len(paired)}")
    for column in ("precheck_ms", "monitor_ms", "log_to_alert_ms"):
        values = [float(row[column]) for row in rows if row.get(column)]
        if values:
            print(f"{column}: median {statistics.median(values):.3f} ms (n={len(values)})")

if __name__ == "__main__":
    main()
