
import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "data_validation"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("AI MANUFACTURING INTELLIGENCE SYSTEM")
print("STAGE 11 - DATA CONSISTENCY VALIDATION")
print("=" * 65)

df = pd.read_csv(DATA_DIR / "daily_productivity.csv")

# Hanya gunakan baris dengan data produksi valid
df = df.dropna(
    subset=[
        "production_kg",
        "operator_man_shifts",
        "productivity_kg_per_man_shift"
    ]
).copy()

# Hitung ulang produktivitas
df["calculated_productivity"] = (
    df["production_kg"] / df["operator_man_shifts"]
)

# Hitung selisih dengan data sumber
df["productivity_difference"] = (
    df["calculated_productivity"]
    - df["productivity_kg_per_man_shift"]
)

# Toleransi untuk perbedaan pembulatan
df["is_consistent"] = np.isclose(
    df["calculated_productivity"],
    df["productivity_kg_per_man_shift"],
    atol=0.01
)

print("\n[1] VALIDASI PRODUKTIVITAS")
print("Total observasi:", len(df))
print("Data konsisten:", df["is_consistent"].sum())
print("Data tidak konsisten:", (~df["is_consistent"]).sum())

print("\n[2] CONTOH PERHITUNGAN")
columns = [
    "period",
    "production_kg",
    "operator_man_shifts",
    "productivity_kg_per_man_shift",
    "calculated_productivity",
    "is_consistent"
]

print(df[columns].head(10).to_string(index=False))

print("\n[3] DATA YANG TIDAK KONSISTEN")

inconsistent = df[~df["is_consistent"]]

if inconsistent.empty:
    print("Tidak ditemukan perbedaan perhitungan.")
else:
    print(inconsistent[columns].to_string(index=False))

# Simpan hasil validasi
df.to_csv(
    OUTPUT_DIR / "productivity_consistency.csv",
    index=False
)

print("\n" + "=" * 65)
print("VALIDATION COMPLETED")
print("Output:", OUTPUT_DIR)
print("=" * 65)
