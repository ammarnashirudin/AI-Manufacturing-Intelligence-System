
# ============================================================
# PROJECT: AI MANUFACTURING INTELLIGENCE SYSTEM
# STAGE: CORRELATION ANALYSIS & OUTLIER DETECTION
# ============================================================

# 1. IMPORT LIBRARY

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path


# 2. MENENTUKAN LOKASI PROJECT

ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "eda"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 3. MEMBACA DATA

df = pd.read_csv(
    OUTPUT_DIR / "cleaned_productivity.csv"
)

print("=" * 60)
print("CORRELATION ANALYSIS & OUTLIER DETECTION")
print("=" * 60)


# 4. MEMILIH VARIABEL NUMERIK

features = [
    "production_kg",
    "shift_count",
    "operator_man_shifts",
    "productivity_kg_per_man_shift"
]

data_corr = df[features].copy()

print("\n[1] DATA YANG DIGUNAKAN")
print(data_corr.head())


# 5. ANALISIS KORELASI SPEARMAN

correlation = data_corr.corr(
    method="spearman"
)

print("\n[2] SPEARMAN CORRELATION")
print(correlation.round(3))


# 6. VISUALISASI HEATMAP

plt.figure(figsize=(9, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)

plt.title("Spearman Correlation - Production Variables")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "06_correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# 7. OUTLIER DETECTION MENGGUNAKAN IQR

def detect_outliers(group, column):

    Q1 = group[column].quantile(0.25)
    Q3 = group[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    result = group.copy()

    result["lower_bound"] = lower_bound
    result["upper_bound"] = upper_bound

    result["is_outlier"] = (
        (result[column] < lower_bound) |
        (result[column] > upper_bound)
    )

    return result


# 8. DETEKSI OUTLIER PRODUKSI PER PERIODE

outlier_results = []

for period, group in df.groupby("period", observed=True):

    result = detect_outliers(
        group,
        "production_kg"
    )

    outlier_results.append(result)

outlier_df = pd.concat(
    outlier_results,
    ignore_index=True
)

print("\n[3] HASIL DETEKSI OUTLIER PRODUKSI")

print(
    outlier_df[
        [
            "period",
            "date_label",
            "production_kg",
            "lower_bound",
            "upper_bound",
            "is_outlier"
        ]
    ].to_string(index=False)
)


# 9. JUMLAH OUTLIER

print("\n[4] JUMLAH OUTLIER")

print(
    outlier_df.groupby("period", observed=True)[
        "is_outlier"
    ].sum()
)


# 10. VISUALISASI OUTLIER

plt.figure(figsize=(9, 6))

sns.boxplot(
    data=df,
    x="period",
    y="production_kg"
)

plt.title("Outlier Detection - Production")

plt.xlabel("Production Period")
plt.ylabel("Production (kg)")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "07_outlier_boxplot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# 11. MENYIMPAN HASIL ANALISIS

correlation.to_csv(
    OUTPUT_DIR / "correlation_matrix.csv"
)

outlier_df.to_csv(
    OUTPUT_DIR / "outlier_analysis.csv",
    index=False
)


# 12. RINGKASAN

print("\n" + "=" * 60)
print("CORRELATION & OUTLIER ANALYSIS COMPLETED")
print("=" * 60)

print("\nFile hasil:")
print("- 06_correlation_heatmap.png")
print("- 07_outlier_boxplot.png")
print("- correlation_matrix.csv")
print("- outlier_analysis.csv")

print("\nLokasi:", OUTPUT_DIR)

# KORELASI VARIABEL OPERASIONAL

operational_features = [
    "production_kg",
    "shift_count",
    "operator_man_shifts"
]

operational_corr = df[operational_features].corr(
    method="spearman"
)

print("\nKORELASI VARIABEL OPERASIONAL")
print(operational_corr.round(3))

plt.figure(figsize=(8, 6))

sns.heatmap(
    operational_corr,
    annot=True,
    cmap="coolwarm",
    center=0,
    vmin=-1,
    vmax=1,
    fmt=".3f"
)

plt.title("Operational Variables Correlation")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "08_operational_correlation.png",
    dpi=300
)

plt.show()