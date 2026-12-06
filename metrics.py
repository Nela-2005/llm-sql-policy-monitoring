import csv
from pathlib import Path

path = Path(__file__).with_name("pilot.csv")
with path.open(newline="") as source:
    cases = [row for row in csv.DictReader(source) if row["source"] != "manual"]

violations = [row for row in cases if row["expected_policy"] == "violation"]
allowed = [row for row in cases if row["expected_policy"] == "allowed"]
print(f"Detection: {sum(row['monitor'] == 'ALARM' for row in violations)}/{len(violations)}")
print(f"False alarms: {sum(row['monitor'] == 'ALARM' for row in allowed)}/{len(allowed)}")
print(f"Unclassified: {sum(row['monitor'] == 'PAPERCAKTUAR' for row in cases)}/{len(cases)}")
