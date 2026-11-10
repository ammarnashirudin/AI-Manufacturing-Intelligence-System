import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "dashboard"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("AI MANUFACTURING INTELLIGENCE SYSTEM")
print("STAGE 14 - DASHBOARD & VISUALIZATION")
print("=" * 65)

# 1. LOAD DATA
df = pd.read_csv(DATA_DIR / "daily_productivity.csv")

df = df.dropna(
    subset=["period", "production_kg", "operator_man_shifts"]
).copy()

df["productivity"] = (
    df["production_kg"] / df["operator_man_shifts"]
)

# 2. SUMMARY
summary = df.groupby("period").agg(
    total_production=("production_kg", "sum"),
    total_man_shifts=("operator_man_shifts", "sum")
)

summary["weighted_productivity"] = (
    summary["total_production"]
    / summary["total_man_shifts"]
)

periods = ["before", "after"]

summary = summary.reindex(periods)

# 3. PRODUCTIVITY COMPARISON
plt.figure(figsize=(8, 5))

plt.bar(
    ["Before", "After"],
    summary["weighted_productivity"]
)

plt.title("Weighted Labor Productivity")
plt.ylabel("Production (kg/man-shift)")
plt.xlabel("Production Period")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "01_weighted_productivity.png",
    dpi=300
)
plt.close()

# 4. TOTAL PRODUCTION
plt.figure(figsize=(8, 5))

plt.bar(
    ["Before", "After"],
    summary["total_production"]
)

plt.title("Total Production Comparison")
plt.ylabel("Total Production (kg)")
plt.xlabel("Production Period")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "02_total_production.png",
    dpi=300
)
plt.close()

# 5. MAN-SHIFT COMPARISON
plt.figure(figsize=(8, 5))

plt.bar(
    ["Before", "After"],
    summary["total_man_shifts"]
)

plt.title("Total Labor Input Comparison")
plt.ylabel("Total Man-Shift")
plt.xlabel("Production Period")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "03_man_shift_comparison.png",
    dpi=300
)
plt.close()

# 6. PRODUCTIVITY DISTRIBUTION
plt.figure(figsize=(8, 5))

data_before = df.loc[
    df["period"] == "before", "productivity"
]

data_after = df.loc[
    df["period"] == "after", "productivity"
]

plt.boxplot(
    [data_before, data_after],
    tick_labels=["Before", "After"]
)

plt.title("Daily Productivity Distribution")
plt.ylabel("Productivity (kg/man-shift)")
plt.xlabel("Production Period")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "04_productivity_distribution.png",
    dpi=300
)
plt.close()

# 7. SAVE SUMMARY
summary.to_csv(
    OUTPUT_DIR / "dashboard_summary.csv"
)

print("\n[1] DASHBOARD SUMMARY")
print(summary.round(2).to_string())

print("\n[2] GENERATED VISUALIZATIONS")
print("01_weighted_productivity.png")
print("02_total_production.png")
print("03_man_shift_comparison.png")
print("04_productivity_distribution.png")

print("\n[3] OUTPUT DIRECTORY")
print(OUTPUT_DIR)

print("\n" + "=" * 65)
print("STAGE 14 COMPLETED")
print("=" * 65)