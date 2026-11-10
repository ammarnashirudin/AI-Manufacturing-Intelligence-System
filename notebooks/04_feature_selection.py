
# ============================================================
# PROJECT: AI MANUFACTURING INTELLIGENCE SYSTEM
# STAGE: FEATURE SELECTION
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# 1. PROJECT DIRECTORY

ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "feature_selection"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 2. LOAD DATA

df = pd.read_csv(
    DATA_DIR / "daily_productivity.csv"
)

df = df.dropna(
    subset=["production_kg"]
).copy()

print("=" * 60)
print("FEATURE SELECTION ANALYSIS")
print("=" * 60)

# 3. DEFINE FEATURES AND TARGET

candidate_features = [
    "shift_count",
    "operator_man_shifts"
]

target = "production_kg"

selected_data = df[
    candidate_features + [target]
].copy()

print("\n[1] DATA YANG DIGUNAKAN")
print(selected_data.head())

# 4. CHECK DATA TYPES

print("\n[2] DATA TYPES")
print(selected_data.dtypes)

# 5. CHECK MISSING VALUES

print("\n[3] MISSING VALUES")
print(selected_data.isnull().sum())

# 6. CORRELATION WITH TARGET

correlation = selected_data.corr(
    method="spearman"
)

print("\n[4] CORRELATION MATRIX")
print(correlation.round(3))

target_corr = correlation[target].drop(
    target
).sort_values(
    key=abs,
    ascending=False
)

print("\n[5] CORRELATION WITH PRODUCTION")
print(target_corr.round(3))

# 7. VISUALIZE FEATURE CORRELATION

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    center=0,
    vmin=-1,
    vmax=1,
    fmt=".3f"
)

plt.title("Feature Correlation Analysis")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "01_feature_correlation.png",
    dpi=300
)

plt.show()

# 8. FEATURE IMPORTANCE - CAUTION

# This is a simple correlation-based ranking,
# NOT machine-learning model feature importance.

feature_ranking = target_corr.abs().sort_values(
    ascending=False
).reset_index()

feature_ranking.columns = [
    "feature",
    "absolute_spearman_correlation"
]

print("\n[6] FEATURE RANKING")
print(feature_ranking)

# 9. SAVE RESULTS

correlation.to_csv(
    OUTPUT_DIR / "feature_correlation.csv"
)

feature_ranking.to_csv(
    OUTPUT_DIR / "feature_ranking.csv",
    index=False
)

print("\n" + "=" * 60)
print("FEATURE SELECTION COMPLETED")
print("=" * 60)

print("Total observations:", len(selected_data))
print("Candidate features:", candidate_features)
print("Target:", target)

print("\nOutput directory:")
print(OUTPUT_DIR)
