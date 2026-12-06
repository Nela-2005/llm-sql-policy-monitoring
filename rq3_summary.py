import csv
from pathlib import Path
from statistics import median

with Path(__file__).with_name("rq3_timing.csv").open(newline="") as source:
    runs = list(csv.DictReader(source))

on = median(float(row["psql_elapsed_ms"]) for row in runs if row["configuration"] == "read")
off = median(float(row["psql_elapsed_ms"]) for row in runs if row["configuration"] == "none")
print(f"Audit on: {on:.3f} ms")
print(f"Audit off: {off:.3f} ms")
print(f"Difference: {on-off:.3f} ms")
