
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.model_selection import RepeatedKFold, cross_validate
from sklearn.linear_model import LinearRegression
from sklearn.dummy import DummyRegressor

# ==========================================
# 1. PATH DAN DATA
# ==========================================

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "outputs" / "model_validation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_DIR / "daily_productivity.csv")

df = df.dropna(
    subset=[
        "production_kg",
        "shift_count",
        "operator_man_shifts"
    ]
).copy()

features = ["shift_count", "operator_man_shifts"]
target = "production_kg"

X = df[features]
y = df[target]

print("=" * 65)
print("MODEL VALIDATION - REPEATED 5-FOLD CROSS VALIDATION")
print("=" * 65)

print("\nTotal observations:", len(df))
print("Features:", features)
print("Target:", target)

# ==========================================
# 2. CROSS VALIDATION
# ==========================================

cv = RepeatedKFold(
    n_splits=5,
    n_repeats=10,
    random_state=42
)

print("\nJumlah fold per pengulangan: 5")
print("Jumlah pengulangan: 10")
print("Total evaluasi:", 5 * 10)

# ==========================================
# 3. DEFINISI MODEL
# ==========================================

models = {
    "Linear Regression": LinearRegression(),
    "Dummy Regressor": DummyRegressor(strategy="mean")
}

scoring = {
    "MAE": "neg_mean_absolute_error",
    "RMSE": "neg_root_mean_squared_error",
    "R2": "r2"
}

# ==========================================
# 4. EVALUASI MODEL
# ==========================================

all_results = []

for model_name, model in models.items():

    print(f"\nEvaluating: {model_name}")

    scores = cross_validate(
        model,
        X,
        y,
        cv=cv,
        scoring=scoring,
        n_jobs=-1
    )

    for i in range(len(scores["test_MAE"])):

        all_results.append({
            "model": model_name,
            "fold": i + 1,
            "MAE": -scores["test_MAE"][i],
            "RMSE": -scores["test_RMSE"][i],
            "R2": scores["test_R2"][i]
        })

# ==========================================
# 5. HASIL SETIAP FOLD
# ==========================================

results = pd.DataFrame(all_results)

print("\n[1] HASIL VALIDASI SETIAP FOLD")
print(results.head(10).round(3).to_string(index=False))

# ==========================================
# 6. RINGKASAN PERFORMA
# ==========================================

summary = (
    results.groupby("model")[["MAE", "RMSE", "R2"]]
    .agg(["mean", "std"])
)

print("\n[2] RINGKASAN CROSS VALIDATION")
print(summary.round(3).to_string())

# ==========================================
# 7. PERBANDINGAN MAE
# ==========================================

mae_comparison = (
    results.groupby("model")["MAE"]
    .agg(["mean", "std"])
    .sort_values("mean")
)

print("\n[3] PERBANDINGAN MAE")
print(mae_comparison.round(3).to_string())

# ==========================================
# 8. VISUALISASI MAE
# ==========================================

plt.figure(figsize=(9, 6))

results.boxplot(
    column="MAE",
    by="model",
    grid=False
)

plt.title("MAE Comparison - Repeated 5-Fold CV")
plt.suptitle("")
plt.xlabel("Model")
plt.ylabel("MAE (kg)")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "01_cv_mae_comparison.png",
    dpi=300
)

plt.close()

# ==========================================
# 9. SIMPAN HASIL
# ==========================================

results.to_csv(
    OUTPUT_DIR / "cross_validation_results.csv",
    index=False
)

summary.to_csv(
    OUTPUT_DIR / "cross_validation_summary.csv"
)

print("\n" + "=" * 65)
print("MODEL VALIDATION COMPLETED")
print("=" * 65)

print("\nOutput directory:")
print(OUTPUT_DIR)

