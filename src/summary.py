"""Small reproducibility check with fictional counts."""
import csv
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
totals = Counter()
with (root / "examples/counts.csv").open(newline="") as stream:
    for row in csv.DictReader(stream):
        totals[row["group"]] += int(row["count"])

target = root / "outputs/summary.csv"
target.parent.mkdir(exist_ok=True)
with target.open("w", newline="") as stream:
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["group", "total"])
    writer.writerows(sorted(totals.items()))
if target.read_bytes() != (root / "examples/expected.csv").read_bytes():
    raise SystemExit("Synthetic check failed. Compare the output with examples/expected.csv.")
print("Synthetic check passed.")
