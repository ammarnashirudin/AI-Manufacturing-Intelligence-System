
import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "productivity_intelligence"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("AI MANUFACTURING INTELLIGENCE SYSTEM")
print("STAGE 12 - PRODUCTIVITY INTELLIGENCE")
print("=" * 65)

df = pd.read_csv(DATA_DIR / "daily_productivity.csv")

df = df.dropna(
    subset=[
        "period",
        "production_kg",
        "operator_man_shifts"
    ]
).copy()

# Hitung produktivitas berdasarkan total produksi dan man-shift
summary = df.groupby("period").agg(
    total_production_kg=("production_kg", "sum"),
    total_man_shifts=("operator_man_shifts", "sum"),
    average_production_kg=("production_kg", "mean"),
    median_production_kg=("production_kg", "median"),
    std_production_kg=("production_kg", "std"),
    observation_count=("production_kg", "count")
)

summary["weighted_productivity"] = (
    summary["total_production_kg"]
    / summary["total_man_shifts"]
)

print("\n[1] PRODUCTIVITY SUMMARY")
print(summary.round(2).to_string())

before = summary.loc["before"]
after = summary.loc["after"]

productivity_change = (
    (after["weighted_productivity"]
    - before["weighted_productivity"])
    / before["weighted_productivity"]
) * 100

production_change = (
    (after["total_production_kg"]
    - before["total_production_kg"])
    / before["total_production_kg"]
) * 100

manpower_change = (
    (after["total_man_shifts"]
    - before["total_man_shifts"])
    / before["total_man_shifts"]
) * 100

print("\n[2] BEFORE VS AFTER COMPARISON")
print(f"Productivity change : {productivity_change:.2f}%")
print(f"Production change   : {production_change:.2f}%")
print(f"Man-shift change    : {manpower_change:.2f}%")

print("\n[3] PRODUCTIVITY DISTRIBUTION")

df["calculated_productivity"] = (
    df["production_kg"] / df["operator_man_shifts"]
)

distribution = df.groupby("period")[
    "calculated_productivity"
].agg(["count", "mean", "median", "std", "min", "max"])

print(distribution.round(2).to_string())

print("\n[4] SAVE OUTPUTS")

summary.to_csv(OUTPUT_DIR / "productivity_summary.csv")
distribution.to_csv(OUTPUT_DIR / "productivity_distribution.csv")

df.to_csv(OUTPUT_DIR / "productivity_intelligence_data.csv", index=False)

print("Output directory:", OUTPUT_DIR)

print("\n" + "=" * 65)
print("STAGE 12 COMPLETED")
print("=" * 65)
