
# ============================================================
# PROJECT: AI MANUFACTURING INTELLIGENCE SYSTEM
# DATA: FINE ALUMINIUM SULFATE POWDER (TAWAS)
# STAGE: EXPLORATORY DATA ANALYSIS (EDA)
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

productivity_file = DATA_DIR / "daily_productivity.csv"
energy_file = DATA_DIR / "motor_energy_before.csv"


# 3. MEMBACA DATA

df = pd.read_csv(productivity_file)
energy = pd.read_csv(energy_file)

print("=" * 60)
print("AI MANUFACTURING INTELLIGENCE SYSTEM")
print("EXPLORATORY DATA ANALYSIS - TAWAS POWDER")
print("=" * 60)


# 4. MELIHAT DATA AWAL

print("\n[1] DATA PRODUKTIVITAS")
print(df.head())

print("\n[2] DATA ENERGI")
print(energy.head())


# 5. INFORMASI DATASET

print("\n[3] INFORMASI DATA PRODUKTIVITAS")
df.info()

print("\n[4] INFORMASI DATA ENERGI")
energy.info()


# 6. MEMERIKSA MISSING VALUES

print("\n[5] MISSING VALUES - PRODUKTIVITAS")
print(df.isnull().sum())

print("\n[6] MISSING VALUES - ENERGI")
print(energy.isnull().sum())


# 7. STATISTIK DESKRIPTIF

print("\n[7] STATISTIK DESKRIPTIF PRODUKTIVITAS")
print(df.describe())

print("\n[8] STATISTIK DESKRIPTIF ENERGI")
print(energy.describe())


# 8. JUMLAH DATA BEFORE DAN AFTER

print("\n[9] JUMLAH DATA PER PERIODE")
print(df["period"].value_counts())


# 9. DATA CLEANING

# Menghapus baris yang tidak memiliki nilai produksi

df = df.dropna(
    subset=["production_kg"]
).copy()

# Menghapus spasi dan menyeragamkan kategori periode

df["period"] = (
    df["period"]
    .astype(str)
    .str.strip()
    .str.lower()
)

# Mengatur urutan kategori

df["period"] = pd.Categorical(
    df["period"],
    categories=["before", "after"],
    ordered=True
)

print("\n[10] HASIL DATA CLEANING")
print("Jumlah data:", df.shape)

print("\nMissing values setelah cleaning:")
print(df.isnull().sum())


# 10. MEMERIKSA DUPLIKASI

print("\n[11] PEMERIKSAAN DUPLIKASI")

print(
    "Jumlah baris duplikat:",
    df.duplicated().sum()
)


# 11. MENGHITUNG PRODUKTIVITAS AGREGAT

summary = df.groupby(
    "period",
    observed=True
).agg(
    total_production_kg=("production_kg", "sum"),
    total_man_shifts=("operator_man_shifts", "sum"),
    total_shifts=("shift_count", "sum"),
    jumlah_observasi=("production_kg", "count")
)

summary["productivity_kg_per_man_shift"] = (
    summary["total_production_kg"] /
    summary["total_man_shifts"]
)

print("\n[12] RINGKASAN PRODUKTIVITAS")
print(summary)


# 12. MENGHITUNG PERSENTASE PERUBAHAN PRODUKTIVITAS

if {"before", "after"}.issubset(summary.index):

    before = summary.loc[
        "before",
        "productivity_kg_per_man_shift"
    ]

    after = summary.loc[
        "after",
        "productivity_kg_per_man_shift"
    ]

    improvement = ((after - before) / before) * 100

    print("\n[13] PERUBAHAN PRODUKTIVITAS")
    print(f"Before: {before:,.2f} kg/man-shift")
    print(f"After : {after:,.2f} kg/man-shift")
    print(f"Perubahan: {improvement:.2f}%")


# 13. PENGATURAN VISUALISASI

sns.set_theme(style="whitegrid")

def save_plot(filename):
    """
    Menyimpan grafik ke folder outputs/eda.
    """
    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / filename,
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close()


# 14. GRAFIK 1 - PRODUKTIVITAS BEFORE VS AFTER

plt.figure(figsize=(8, 5))

sns.barplot(
    x=summary.index.astype(str),
    y=summary["productivity_kg_per_man_shift"]
)

plt.title(
    "Productivity Before vs After",
    fontsize=14
)

plt.xlabel("Production Period")
plt.ylabel("Productivity (kg/man-shift)")

save_plot("01_productivity_comparison.png")


# 15. GRAFIK 2 - DISTRIBUSI PRODUKSI

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="period",
    y="production_kg"
)

plt.title(
    "Daily Production Distribution",
    fontsize=14
)

plt.xlabel("Production Period")
plt.ylabel("Production (kg)")

save_plot("02_production_distribution.png")


# 16. GRAFIK 3 - PRODUKSI VS TENAGA KERJA

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="operator_man_shifts",
    y="production_kg",
    hue="period",
    s=100
)

plt.title(
    "Production vs Manpower",
    fontsize=14
)

plt.xlabel("Operator Man-shifts")
plt.ylabel("Production (kg)")

save_plot("03_production_vs_manpower.png")


# 17. ANALISIS DATA ENERGI

print("\n[14] ANALISIS DATA ENERGI")
print(energy.describe())

print("\nData kondisi motor:")
print(energy[[
    "condition",
    "current_A",
    "voltage_V",
    "production_kg_per_hour_source",
    "energy_kwh_per_shift_source",
    "electricity_cost_per_shift_IDR_source"
]])


# 18. GRAFIK 4 - BIAYA LISTRIK PER KONDISI MOTOR

plt.figure(figsize=(10, 5))

sns.barplot(
    data=energy,
    x="condition",
    y="electricity_cost_per_shift_IDR_source"
)

plt.xticks(rotation=20, ha="right")

plt.title(
    "Electricity Cost by Motor Condition",
    fontsize=14
)

plt.xlabel("Motor Condition")
plt.ylabel("Electricity Cost (IDR/shift)")

save_plot("04_electricity_cost.png")


# 19. GRAFIK 5 - KONSUMSI ENERGI PER KONDISI MOTOR

plt.figure(figsize=(10, 5))

sns.barplot(
    data=energy,
    x="condition",
    y="energy_kwh_per_shift_source"
)

plt.xticks(rotation=20, ha="right")

plt.title(
    "Energy Consumption by Motor Condition",
    fontsize=14
)

plt.xlabel("Motor Condition")
plt.ylabel("Energy Consumption (kWh/shift)")

save_plot("05_energy_consumption.png")


# 20. MENYIMPAN HASIL RINGKASAN

summary.to_csv(
    OUTPUT_DIR / "productivity_summary.csv"
)

df.to_csv(
    OUTPUT_DIR / "cleaned_productivity.csv",
    index=False
)


# 21. RINGKASAN AKHIR EDA

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nTotal data produktivitas:", len(df))
print("Total data energi:", len(energy))

print("\nLokasi hasil analisis:")
print(OUTPUT_DIR)

print("\nFile grafik:")
print("1. 01_productivity_comparison.png")
print("2. 02_production_distribution.png")
print("3. 03_production_vs_manpower.png")
print("4. 04_electricity_cost.png")
print("5. 05_energy_consumption.png")

print("\nFile data:")
print("1. productivity_summary.csv")
print("2. cleaned_productivity.csv")

print("\nNEXT STEP: CORRELATION ANALYSIS & OUTLIER DETECTION")
