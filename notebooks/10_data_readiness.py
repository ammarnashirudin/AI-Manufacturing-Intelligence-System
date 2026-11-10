
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"

print("=" * 65)
print("AI MANUFACTURING INTELLIGENCE SYSTEM")
print("STAGE 10 - DATA READINESS AUDIT")
print("=" * 65)

csv_files = list(DATA_DIR.glob("*.csv"))

if not csv_files:
    print("Tidak ada file CSV di folder data/processed")
    raise SystemExit

for file in csv_files:
    print("\n" + "=" * 65)
    print(f"FILE: {file.name}")
    print("=" * 65)

    df = pd.read_csv(file)

    print(f"\nJumlah baris     : {len(df)}")
    print(f"Jumlah kolom     : {len(df.columns)}")

    print("\n[1] DAFTAR KOLOM DAN TIPE DATA")
    for col in df.columns:
        print(
            f"{col:45} | "
            f"{str(df[col].dtype):10} | "
            f"Missing: {df[col].isna().sum():3} | "
            f"Unique: {df[col].nunique()}"
        )

    print("\n[2] RINGKASAN DATA NUMERIK")
    numeric = df.select_dtypes(include="number")

    if not numeric.empty:
        print(numeric.describe().round(2).to_string())
    else:
        print("Tidak ada kolom numerik.")

    print("\n[3] CONTOH 5 BARIS DATA")
    print(df.head().to_string(index=False))

print("\n" + "=" * 65)
print("DATA READINESS AUDIT COMPLETED")
print("=" * 65)
