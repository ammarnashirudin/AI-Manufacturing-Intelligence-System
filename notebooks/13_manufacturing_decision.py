import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "manufacturing_decision"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 70)
print("AI MANUFACTURING INTELLIGENCE SYSTEM")
print("STAGE 13 - MANUFACTURING DECISION INTELLIGENCE")
print("=" * 70)

# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

df = pd.read_csv(DATA_DIR / "daily_productivity.csv")

df = df.dropna(
    subset=[
        "period",
        "production_kg",
        "operator_man_shifts",
        "productivity_kg_per_man_shift"
    ]
).copy()

df = df[df["operator_man_shifts"] > 0].copy()

df["calculated_productivity"] = (
    df["production_kg"] / df["operator_man_shifts"]
)

df["is_consistent"] = np.isclose(
    df["calculated_productivity"],
    df["productivity_kg_per_man_shift"],
    atol=0.01
)

total_observations = len(df)
consistent_count = int(df["is_consistent"].sum())
inconsistent_count = total_observations - consistent_count

# --------------------------------------------------
# 2. SUMMARY METRICS
# --------------------------------------------------

summary = df.groupby("period").agg(
    total_production_kg=("production_kg", "sum"),
    total_man_shifts=("operator_man_shifts", "sum"),
    observation_count=("production_kg", "count"),
    mean_productivity=("calculated_productivity", "mean"),
    median_productivity=("calculated_productivity", "median"),
    std_productivity=("calculated_productivity", "std")
)

summary["weighted_productivity"] = (
    summary["total_production_kg"]
    / summary["total_man_shifts"]
)

summary["productivity_cv_percent"] = (
    summary["std_productivity"]
    / summary["mean_productivity"]
) * 100

before = summary.loc["before"]
after = summary.loc["after"]

productivity_change = (
    (after["weighted_productivity"] / before["weighted_productivity"]) - 1
) * 100

production_change = (
    (after["total_production_kg"] / before["total_production_kg"]) - 1
) * 100

manpower_change = (
    (after["total_man_shifts"] / before["total_man_shifts"]) - 1
) * 100

cv_change = (
    after["productivity_cv_percent"]
    - before["productivity_cv_percent"]
)

# --------------------------------------------------
# 3. GENERATE OPERATIONAL INSIGHTS
# --------------------------------------------------

insights = []

if productivity_change > 0:
    insights.append({
        "category": "Productivity",
        "finding": f"Produktivitas tertimbang meningkat {productivity_change:.2f}%.",
        "recommendation": (
            "Pertahankan dan dokumentasikan kondisi operasi After. "
            "Validasi apakah peningkatan konsisten pada periode berikutnya."
        )
    })
else:
    insights.append({
        "category": "Productivity",
        "finding": f"Produktivitas tertimbang turun {abs(productivity_change):.2f}%.",
        "recommendation": (
            "Evaluasi penggunaan tenaga kerja, pembagian tugas, "
            "dan kondisi proses produksi."
        )
    })

if production_change < 0:
    insights.append({
        "category": "Production",
        "finding": f"Total produksi turun {abs(production_change):.2f}%.",
        "recommendation": (
            "Evaluasi apakah penurunan output sesuai target permintaan. "
            "Periksa kapasitas produksi dan jumlah shift sebelum "
            "memutuskan penambahan kapasitas."
        )
    })
else:
    insights.append({
        "category": "Production",
        "finding": f"Total produksi meningkat {production_change:.2f}%.",
        "recommendation": (
            "Pantau apakah peningkatan output dapat dipertahankan "
            "tanpa menurunkan produktivitas."
        )
    })

if manpower_change < 0:
    insights.append({
        "category": "Manpower",
        "finding": f"Total man-shift turun {abs(manpower_change):.2f}%.",
        "recommendation": (
            "Evaluasi pembagian beban kerja dan pastikan pengurangan "
            "man-shift tidak menimbulkan risiko keselamatan atau "
            "penurunan kualitas."
        )
    })

if cv_change > 0:
    insights.append({
        "category": "Consistency",
        "finding": (
            "Variasi relatif produktivitas meningkat "
            f"{cv_change:.2f} poin persentase."
        ),
        "recommendation": (
            "Identifikasi penyebab perbedaan produktivitas antarobservasi "
            "dan pantau hasil produksi setiap shift."
        )
    })
else:
    insights.append({
        "category": "Consistency",
        "finding": (
            "Variasi relatif produktivitas menurun "
            f"{abs(cv_change):.2f} poin persentase."
        ),
        "recommendation": (
            "Pertahankan kondisi operasi yang mendukung konsistensi "
            "produktivitas."
        )
    })

if inconsistent_count == 0:
    insights.append({
        "category": "Data Quality",
        "finding": (
            f"Seluruh {total_observations} observasi konsisten "
            "dengan hasil perhitungan ulang produktivitas."
        ),
        "recommendation": (
            "Pertahankan proses validasi data secara berkala."
        )
    })
else:
    insights.append({
        "category": "Data Quality",
        "finding": (
            f"Ditemukan {inconsistent_count} dari "
            f"{total_observations} observasi tidak konsisten."
        ),
        "recommendation": (
            "Periksa kembali data produksi, man-shifts, "
            "dan produktivitas yang bermasalah."
        )
    })
insight_df = pd.DataFrame(insights)

# --------------------------------------------------
# 4. PRINT RESULTS
# --------------------------------------------------

print("\n[1] BEFORE VS AFTER SUMMARY")
print(summary.round(2).to_string())

print("\n[2] KEY PERFORMANCE CHANGES")
print(f"Productivity change : {productivity_change:.2f}%")
print(f"Production change   : {production_change:.2f}%")
print(f"Man-shift change    : {manpower_change:.2f}%")
print(f"CV change           : {cv_change:.2f} percentage points")

print("\n[3] MANUFACTURING INSIGHTS")

for i, row in insight_df.iterrows():
    print(f"\n{i + 1}. {row['category']}")
    print(f"   Finding        : {row['finding']}")
    print(f"   Recommendation : {row['recommendation']}")

# --------------------------------------------------
# 5. SAVE OUTPUTS
# --------------------------------------------------

summary.to_csv(
    OUTPUT_DIR / "decision_summary.csv"
)

insight_df.to_csv(
    OUTPUT_DIR / "manufacturing_insights.csv",
    index=False
)

report_lines = [
    "AI MANUFACTURING INTELLIGENCE SYSTEM",
    "STAGE 13 - MANUFACTURING DECISION INTELLIGENCE",
    "",
    "KEY PERFORMANCE CHANGES",
    f"Productivity change: {productivity_change:.2f}%",
    f"Production change: {production_change:.2f}%",
    f"Man-shift change: {manpower_change:.2f}%",
    f"CV change: {cv_change:.2f} percentage points",
    "",
    "MANUFACTURING INSIGHTS"
]

for i, row in insight_df.iterrows():
    report_lines.extend([
        "",
        f"{i + 1}. {row['category']}",
        f"Finding: {row['finding']}",
        f"Recommendation: {row['recommendation']}"
    ])

report_lines.extend([
    "",
    "IMPORTANT LIMITATION",
    (
        "Analisis ini bersifat deskriptif dan berbasis data yang tersedia. "
        "Hasil Before-After tidak membuktikan hubungan sebab-akibat."
    )
])

with open(
    OUTPUT_DIR / "manufacturing_decision_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write("\n".join(report_lines))

print("\n[4] OUTPUTS SAVED")
print("Directory:", OUTPUT_DIR)
print("- decision_summary.csv")
print("- manufacturing_insights.csv")
print("- manufacturing_decision_report.txt")

print("\n" + "=" * 70)
print("STAGE 13 COMPLETED")
print("=" * 70)
